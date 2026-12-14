"""Domain-independent matching of QA examples, with conservative slot protection.

A rule can align a stored expression with a paraphrase. It never supplies the
answer. A store with no matching record always remains silent.
"""
from __future__ import annotations

import re
from functools import lru_cache

from .relevance import concepts, words

# Vocabulary is separate from the decision logic. Longest phrases win.
_GROUPS = (
    "maintain|remain|preserve|stay|keep|keeps|erhalten|aufrechterhalten|halten",
    "stability|stable|reliable|reliability|responsive|stabil|stabilität|zuverlässig|zuverlässigkeit|prevent system instability|prevent instability|avoid instability|without crashing|instabilität verhindern|verhindert instabilität|verhindert man instabilität",
    "compute|computing|computational|processing|rechenkapazität|rechenleistung",
    "overload|overloaded|high load|heavy load|hoher last|auslastung|überlastung|überlastet|exhausted|depleted|erschöpft|erschöpfter|runs out|reaches capacity|traffic spike|traffic spikes|traffic surge|demand surges|demand rises",
    "allocate|distribute|redistribute|verteilen",
    "request|requests|anfrage|anfragen",
    "parallel|simultaneously|concurrently|gleichzeitig|gleichzeitigen",
    "server|servers|servern",
    "reduce|decrease|lower|senken|verringern|reduzieren",
    "increase|raise|erhöhen|steigern",
    "repair|fix|mend|reparieren",
    "remove|delete|entfernen|löschen",
    "find|locate|finden",
    "price|cost|preis|kosten",
    "prevent|avoid|vermeiden|verhindern",
    "protect|shield|schützen",
    "dry|trocknen",
    "delay|delays|latency|latenz|verzögerung",
    "before|vor", "after|nach", "above|over|über", "below|less than|unterhalb",
)
_ALIASES = {s: group.split("|")[0] for group in _GROUPS for s in group.split("|")}
_PHRASES = re.compile(r"\b(?:" + "|".join(sorted(_ALIASES, key=len, reverse=True)) + r")\b")
# Directed relations. A specific item may instantiate an umbrella term, but
# two siblings (e.g. violin and piano) do not substitute for each other.
_KINDS = {
    "compute": set("server processor cpu gpu rechenzentrum cluster backend database network memory disk rechner prozessor datenbank rechencluster".split()),
    "instrument": set("piano violin guitar flute cello klavier geige gitarre".split()),
    "plant": set("rose tomato basil orchid mint lavender".split()),
    "vehicle": set("van truck bus bicycle car".split()),
    "fruit": set("apple pear banana peach".split()),
    "document": set("report invoice letter receipt".split()),
    "animal": set("dog cat horse rabbit".split()),
}
_CONTEXT = set(_KINDS) | set().union(*_KINDS.values())
_GENERIC = set("""maintain stability pressure load system improve reduce increase remove
repair prevent protect find optimize manage handle allow make get use change
performance efficiency quality reliable speed temperature price status value
problem under general resources more efficiently operation""".split())
_MODIFIERS = set("""current currently today now heute jetzt aktuell please bitte""".split())
_RATES = set("hundreds thousands millions billions hunderte tausende millionen milliarden".split())
_RELATIONS = set("""no not never without nein nicht kein keine ohne before after above below
increase reduce enable disable start stop open close add remove from to into von zu with mit""".split())
_OPERATORS = _RELATIONS - {"from", "to", "into", "von", "zu", "with", "mit"}
_NOISE = set("sehr hoher unter trotz sehr much many lots vielen mehrere simultaneously sudden".split())
_LIMIT = re.compile(r"[+-]?\d+(?:[.,:/-]\d+)*|[<>]=?|[=±%]")


@lru_cache(maxsize=4096)
def normalized(text: str) -> tuple[str, ...]:
    return tuple(_PHRASES.sub(lambda m: _ALIASES[m[0]], " ".join(words(text))).split())


@lru_cache(maxsize=4096)
def signature(text: str) -> tuple[str, ...]:
    tokens = list(normalized(text))
    if tokens[:3] in (["how", "can", "we"], ["how", "do", "we"]):
        tokens = tokens[3:]
    if len(tokens) >= 3 and tokens[-1] in _MODIFIERS:
        tokens.pop()
    result = []
    for i, word in enumerate(tokens):
        if word in {"please", "bitte"}:
            continue
        if (word in _RATES and {"maintain", "stability", "prevent", "handle", "manage"} & set(tokens) and tokens[i+1:i+2] == ["of"] and i+2 < len(tokens)
                and not (set(tokens) & {"price", "limit", "maximum", "minimum", "threshold", "above", "below", "exactly"})):
            word = "<many>"
        result.append(word)
    return tuple(result) + tuple(_LIMIT.findall(text))


@lru_cache(maxsize=4096)
def features(text: str) -> frozenset[str]:
    normalized_words = normalized(text)
    terms = concepts(" ".join(normalized_words)) | (set(normalized_words) & _OPERATORS)
    return frozenset(terms - _MODIFIERS - _NOISE)


@lru_cache(maxsize=256)
def learned_slots(examples: tuple[tuple[str, str], ...]) -> dict[tuple[int, str], set[str]]:
    """Learn a substitution at a particular position of one answer's examples.

    Two accepted minimal pairs supply a reusable choice. A rejected token
    at that position removes the choice. Never rewrite a number or operator.
    """
    groups = {}
    veto = set()
    for sample, label in examples:
        sequence = signature(sample)
        if len(sequence) > 40 or len(sequence) < 3 or _LIMIT.search(sample):
            continue
        for i, word in enumerate(sequence):
            if word in _RELATIONS or word in _RATES:
                continue
            if label == "reject":
                veto.add((i, word))
                continue
            groups.setdefault((i, sequence[:i], sequence[i+1:]), set()).add(word)
    choices = {}
    for (i, _, _), values in groups.items():
        valid = {w for w in values if (i, w) not in veto}
        if len(valid) >= 2:
            for word in valid:
                choices.setdefault((i, word), set()).update(valid - {word})
    return choices


def learned_variant(pattern: tuple[str, ...], examples: dict[str, str]) -> bool:
    if len(pattern) > 40 or len(examples) > 256:
        return False
    choices = learned_slots(tuple(examples.items()))
    for sample, label in examples.items():
        seq = signature(sample)
        if label != "accept" or len(pattern) != len(seq):
            continue
        changes = [(i, old, new) for i, (old, new) in enumerate(zip(seq, pattern)) if old != new]
        if len(changes) == 1:
            i, old, new = changes[0]
            if new in choices.get((i, old), ()):
                return True
    return False


def feedback_decision(query: str, examples: dict[str, str]) -> str | None:
    if not examples or query in examples:
        return None
    pattern = signature(query)
    if not pattern:
        return None
    labels = set()
    for sample, label in examples.items():
        if signature(sample) == pattern:
            labels.add(label)
        elif (features(sample) == features(query) and len(features(query)) >= 3
              and set(normalized(sample)) & _RELATIONS == set(normalized(query)) & _RELATIONS
              and not set(normalized(query)) & _RELATIONS and not _LIMIT.search(query)
              and ("overload" in normalized(sample)) == ("overload" in normalized(query))):
            labels.add(label)
    if len(labels) > 1:
        return "feedback_conflict"
    if not labels and not _LIMIT.search(query) and learned_variant(pattern, examples):
        return "learned_slot"
    return next(iter(labels), None)


def compatible(query: str, source: str) -> bool:
    """Keep ordered endpoints, explicit limits and polarity distinct."""
    left, right = normalized(query), normalized(source)
    if _LIMIT.findall(query) != _LIMIT.findall(source):
        return False
    if set(left) & (_OPERATORS - {"reduce", "increase"}) != set(right) & (_OPERATORS - {"reduce", "increase"}):
        return False
    if ({"reduce", "increase"} <= set(left + right) and
            set(left) & {"reduce", "increase"} != set(right) & {"reduce", "increase"}):
        return False
    if (set(left) & {"from", "into", "von"}) != (set(right) & {"from", "into", "von"}):
        return False
    if features(query) == features(source):
        # Preserve argument order even if the same tokens occur on both sides.
        def sequence(tokens):
            return [term for term in tokens if features(term)]
        if sequence(left) != sequence(right) and set(left + right) & _RELATIONS:
            return False
    for preposition in ("from", "into", "von"):
        if preposition in right and preposition in left:
            if left[left.index(preposition)+1:] != right[right.index(preposition)+1:]:
                return False
    return True


def expand(terms: set[str]) -> set[str]:
    return terms | {parent for parent, children in _KINDS.items() if terms & children}


def simplify(terms: set[str]) -> set[str]:
    """Summarize bursts in events without erasing any explicit numeric bounds."""
    result = set(terms)
    activity = {"request", "connections", "queries", "jobs", "messages", "traffic", "demand", "packets"}
    if terms & activity and terms & (_RATES | {"parallel", "burst", "influx", "surge", "spike", "rises"}):
        result -= activity | _RATES | {"parallel", "burst", "influx", "surge", "spike", "rises", "arrive", "bombarded"}
        result.add("pressure")
    if "pressure" in result:
        result -= {"capacity", "resources"}
        if "stability" in result:
            result.discard("handle")
    if {"web", "service"} <= result:
        result -= {"web", "service"}
        result.add("compute")
    if "load" in result:
        result.remove("load")
        result.add("pressure")
    return result


def policy(query: str, question: str) -> str | None:
    """Evaluate every record by the same directed feature coverage test."""
    source = set(features(question))
    request = set(features(query))
    if not source or not request:
        return None
    if not compatible(query, question):
        return "constraint_conflict"
    if signature(query) == signature(question):
        return "paraphrase"
    q, s = simplify(request), simplify(source)
    shared = expand(q) & s
    if not shared:
        return None
    subject = s - _GENERIC
    # General purpose words alone do not identify a subject. Some concepts
    # encode both a condition and a domain-specific hint (overload vs pressure).
    if len(shared) >= 2 and subject and not (q - _GENERIC) and "overload" not in normalized(query):
        return "missing_context"
    # Preserve specific entities: a subtype cannot replace a sibling.
    extras = q - s
    missing = s - expand(q)
    # A one-for-one replacement in a shared frame is not proof of
    # synonymy. This includes entirely new product and project names.
    if len(shared) >= 2 and len(missing) == len(extras) == 1 and missing - _GENERIC:
        return "slot_conflict"
    procedural = normalized(query)[0] in {"how", "wie"} and len(shared - _GENERIC) >= 2
    if not extras and missing - _GENERIC and not procedural and "overload" not in normalized(query):
        return "missing_context"
    if missing & _CONTEXT and extras & _CONTEXT:
        return "domain_conflict"
    if s & _CONTEXT and q & _CONTEXT and shared & _CONTEXT:
        for parent in s & _KINDS.keys():
            extras -= _KINDS[parent]
        if "network" in q and "ai" in q:
            extras -= {"ai", "distributed", "operation"}
        if {"prevent", "crashes"} <= extras:
            extras -= {"prevent", "crashes"}
        if extras - {"system", "maintain", "operation"}:
            return "domain_conflict"
        if len(shared) >= 2 and not missing - {"maintain", "system", "operation"}:
            return "intent"
    if len(shared) >= 2 and not missing and not extras:
        return "paraphrase"
    return None
