"""A small typed fact index derived from QA rows. No network or generated facts."""
from __future__ import annotations

import re
import unicodedata
from collections import defaultdict
from dataclasses import dataclass
from decimal import Decimal
from functools import lru_cache


def clean(text: str) -> str:
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", text).strip().rstrip("?!."))


def key(text: str) -> str:
    return re.sub(r"(?<=[^\W\d_])[‐‑–-](?=[^\W\d_])", " ", clean(text).casefold())


def has(text: str, phrase: str) -> bool:
    return bool(phrase and re.search(r"(?<!\w)" + re.escape(phrase) + r"(?!\w)", text))


# Verb families identify relations, never individual people, dates or works.
# event -> (temporal property, location property, agent property, expressions)
EVENTS = {
    "print": ("Druckjahr", "Druckort", "Drucker", r"druck|druckte|gedruckt(?:e|en|er|es)?|print(?:ed|ing)?"),
    "found": ("Gründungsjahr", "Gründungsort", "Gründer", r"gründete|gegründet|gründung|founded"),
    "open": ("Eröffnungsjahr", "Eröffnungsort", "Eröffner", r"eröffnete|eröffnet|eröffnung|opened"),
    "birth": ("Geburtsjahr", "Geburtsort", "", r"geboren|geburt|born"),
    "discover": ("Entdeckungsjahr", "Entdeckungsort", "Entdecker", r"entdeckt|entdeckte|entdeckung|discovered"),
    "compose": ("Kompositionsjahr", "Kompositionsort", "Komponist", r"komponiert|komponierte|komposition|composed"),
    "build": ("Baujahr", "Bauort", "Erbauer", r"bau|baute|gebaut|errichtet|erbaut|built"),
    "publish": ("Erscheinungsjahr", "Erscheinungsort", "Autor", r"veröffentlichung|erscheinen|erschien|veröffentlicht|veröffentlichte|published"),
    "start": ("Startjahr", "Startort", "Leiter", r"start|startete|gestartet|begann|started|launched"),
}
YEAR = {key(v[0]) for v in EVENTS.values()} | {"jahr", "year"}
PLACE = {key(v[1]) for v in EVENTS.values()} | {"stadt", "ort", "standort", "hauptstadt", "city", "location"}
PERSON = {key(v[2]) for v in EVENTS.values() if v[2]} | {"zusammensteller", "dirigent", "person", "inventor", "author"}
_ARTICLE = re.compile(r"^(?:(?:der|die|das|dem|den|des|the) )+", re.I)


def subject(text: str) -> str:
    return _ARTICLE.sub("", clean(text)).strip()


def number(value: str):
    m = re.fullmatch(r"(?:(um|etwa|circa|ca\.?|about|around|approx\.?)\s+)?([+-]?\d{1,15}(?:[.,]\d{1,8})?)\s*([^\d\s]*)", value.strip(), re.I)
    if not m:
        return None
    return Decimal(m[2].replace(",", ".")), m[3], bool(m[1])


@dataclass(frozen=True)
class Fact:
    name: str
    relation: str
    value: str
    question: str
    category: str

    @property
    def kind(self):
        r = key(self.relation)
        if r in YEAR or r.endswith("jahr"):
            return "year"
        if r in PLACE or r.endswith(("ungsort", "standort", "wohnort", "lagerort")):
            return "place"
        if r in PERSON:
            return "person"
        return "number" if number(self.value) else "text"

    def evidence(self):
        return dict(entity=self.name, relation=self.relation, value=self.value,
                    kind=self.kind, question=self.question, category=self.category)


@lru_cache(maxsize=4096)
def fields(question: str):
    """Recognize unambiguous training forms. Other QA rows stay in R5."""
    q = clean(question)
    match = re.fullmatch(r"@fact (.+?) :: (.+)", q)
    if match:
        return match[1], match[2]
    for pattern in (
        r"welch(?:er|es|e|en) ([\w-]+) ist für (.+?) (?:überliefert|bekannt|angegeben)",
        r"(?:wie lautet|was ist|wie hoch ist) (?:der|die|das) ([\w-]+) von (.+)",
        r"welch(?:er|es|e|en) ([\w-]+) hat (.+)",
        r"what is the ([\w-]+) of (.+)",
    ):
        m = re.fullmatch(pattern, q, re.I)
        if m:
            return subject(m[2]), m[1]
    m = re.fullmatch(r"wer stellte (?:die )?texte (?:des|von) (.+?) zusammen", q, re.I)
    if m:
        return subject(m[1]), "Zusammensteller"
    m = re.fullmatch(r"wer (?:war|ist) (?:der|die) ([\w-]+) (?:der|des|von) (.+)", q, re.I)
    if m and key(m[1]) in PERSON:
        return subject(m[2]), m[1]
    m = re.fullmatch(r"(?:aus welchem (?:land|staat)|woher) (?:kommt|stammt|kam|stammte) (.+)", q, re.I)
    if m:
        return subject(m[1]), "Herkunftsland"
    for date, place, person, verbs in EVENTS.values():
        m = re.fullmatch(rf"(wann|wo|when|where|in welchem jahr) (?:{verbs}) (.+)", q, re.I)
        if m:
            return subject(m[2]), place if m[1].casefold() in {"wo", "where"} else date
        m = re.fullmatch(rf"(wer|who) (?:{verbs}) (.+)", q, re.I)
        if m and person:
            return subject(m[2]), person
        m = re.fullmatch(rf"(wann|wo|where|when|in welchem jahr|in welcher stadt) (?:wurde|ist|war|was) (.+?) (?:{verbs})", q, re.I)
        if m:
            return subject(m[2]), place if m[1].casefold() in {"wo", "where", "in welcher stadt"} else date
    return None


def show(n: Decimal) -> str:
    return format(n, "f").rstrip("0").rstrip(".") if n % 1 else str(int(n))


def decision(reason, facts=(), answer="", calculation=""):
    facts = list(facts)
    verdict = {"confirmation": "TRUE", "contradiction": "FALSE"}.get(reason)
    if not answer or reason == "approximate":
        verdict = "UNKNOWN"
    return dict(verdict=verdict, reason=reason, accepted=bool(answer), answer=answer,
                category=facts[0].category if facts else "", score=1.0 if answer else 0.0,
                question=facts[0].question if facts else "", exact=reason == "exact",
                evidence=[f.evidence() for f in facts], calculation=calculation,
                retrieval_mode="fact_graph")


def valid(fact):
    n = number(fact.value)
    if fact.kind == "year":
        return bool(n and not n[1] and n[0] == int(n[0]) and 0 < n[0] <= 9999)
    return not (fact.kind in {"person", "place"} and n and not n[1])


class FactGraph:
    def __init__(self, rows):
        self.by_entity = defaultdict(list)
        self.by_question = defaultdict(list)
        self.rows = []
        self.other_questions = set()
        for row in rows:
            pair = fields(row["question"])
            if not pair or not all(pair):
                self.other_questions.add(key(row["question"]))
                continue
            fact = Fact(*pair, row["answer"], row["question"], row["category"])
            if fact in self.by_entity[key(fact.name)]:
                continue
            self.rows.append(fact)
            self.by_entity[key(fact.name)].append(fact)
            self.by_question[key(fact.question)].append(fact)
        self.names = sorted(self.by_entity, key=len, reverse=True)

    def entities(self, q):
        # Mask longer names before looking up shared substrings.
        found = []
        for name in self.names:
            pattern = r"(?<!\w)" + re.escape(name) + r"(?!\w)"
            if re.search(pattern, q):
                found.append(name)
                q = re.sub(pattern, " @ ", q)
        return found

    def unique(self, selected, reason="fact"):
        if not selected:
            return decision("unknown_relation")
        if not all(map(valid, selected)):
            return decision("invalid_value", selected)
        if len({(key(f.name), key(f.relation), f.value) for f in selected}) != 1:
            return decision("ambiguous", selected)
        return decision(reason, selected, selected[0].value)

    def compare(self, names, relation, op):
        chosen = []
        for name in names:
            group = [f for f in self.by_entity.get(name, ()) if key(f.relation) == relation]
            result = self.unique(group)
            if not result["accepted"]:
                return result
            chosen.append(group[0])
        if len(chosen) < 2:
            return decision("missing_context", chosen)
        return self.calculate(chosen, op)

    @staticmethod
    def calculate(chosen, op):
        values = [number(f.value) for f in chosen]
        if not all(values) or len({n[1] for n in values}) != 1:
            return decision("incompatible_units", chosen)
        unit = "Jahre" if chosen[0].kind == "year" else values[0][1]
        approx = "etwa " if any(n[2] for n in values) else ""
        numbers = [n[0] for n in values]
        if op == "difference":
            if len(numbers) != 2:
                return decision("missing_context", chosen)
            hi, lo = max(numbers), min(numbers)
            answer = f"{approx}{show(hi-lo)} {unit}".strip()
            return decision("difference", chosen, answer, f"{show(hi)} - ({show(lo)}) = {show(hi-lo)}")
        best = (min if op == "min" else max)(numbers)
        if numbers.count(best) != 1:
            return decision("tie", chosen)
        winner = chosen[numbers.index(best)]
        return decision("comparison", chosen, f"{winner.name} ({winner.value})", f"{op}({', '.join(map(show,numbers))})")

    def before_actor(self, person, location, relations):
        date, place, agent, _ = map(key, relations)
        works = {key(f.name) for f in self.rows if key(f.relation) == agent and has(key(f.value), person)}
        if len(works) != 1:
            return decision("missing_context")
        work = next(iter(works))
        anchors = [f for f in self.by_entity[work] if key(f.relation) == agent]
        if not self.unique(anchors)["accepted"]:
            return decision("ambiguous", anchors)
        for loc in self.rows:
            if key(loc.relation) != place or not has(key(loc.value), location) or key(loc.name) == work:
                continue
            if not self.unique([f for f in self.by_entity[key(loc.name)] if key(f.relation) == place])["accepted"]:
                continue
            comparison = self.compare([key(loc.name), work], date, "min")
            if comparison["accepted"] and comparison["answer"].startswith(loc.name + " ("):
                ev = [f for name in (key(loc.name), work) for f in self.by_entity[name] if key(f.relation) == date]
                return decision("before", [*ev, loc, *anchors],
                                f"Ja, {loc.name} ({ev[0].value}, {loc.value}) vor {anchors[0].name} ({ev[-1].value}).")
        return decision("insufficient_evidence")

    def combined(self, pool, event):
        evidence = []
        for prop in event[:2]:
            group = [f for f in pool if key(f.relation) == key(prop)]
            check = self.unique(group)
            if not check["accepted"]:
                return check
            evidence.append(group[0])
        return decision("combined", evidence, ", ".join(f.value for f in evidence))

    def temporal(self, q, names):
        """Bind each operand to its own relation. Never infer from storage order."""
        if len(names) != 2:
            return None
        marked = q
        for i, name in enumerate(names):
            marked = re.sub(r"(?<!\w)" + re.escape(name) + r"(?!\w)", f"@{i}", marked)
        if marked.count("@") != 2 or any(marked.count(f"@{i}") != 1 for i in range(2)):
            return decision("unknown_entity")
        article = r"(?:(?:der|die|das|dem|den|des|the) )?"
        operand = article + r"(?:(\w+) (?:von |der |des )?)?@(\d)"
        diff = re.fullmatch(r"(?:wie viele jahre (?:liegen |lagen |sind )?|jahresdifferenz |how many years )"
                            r"(?:zwischen|between) " + operand + r" (?:und|and) " + operand, marked)
        order = re.fullmatch(r"(?:(?:wurde|war|ist|lag|fand|\w+te) )" + operand +
                             r" (vor|nach) " + operand + r"(?: (\w+))?", marked)
        if not (diff or order):
            return None

        def relation(word):
            if not word:
                return None
            if word.endswith("jahr"):
                return word
            for date, _, _, pattern in EVENTS.values():
                if re.fullmatch(pattern, word):
                    return key(date)
            return False

        if diff:
            first, a, second, b = diff.groups()
            op = "difference"
        else:
            first, a, op, second, b, suffix = order.groups()
            verb = marked.split()[0]
            if verb not in {"wurde", "war", "ist", "lag", "fand"}:
                if suffix:
                    return decision("unknown_relation")
                suffix = verb
            if suffix and first:
                return decision("unknown_relation")
            first = first or suffix
        left, right = relation(first), relation(second)
        if left is False or right is False:
            return decision("unknown_relation")
        # A shared noun in "zwischen der Gründung von X und Y" scopes both.
        if diff and left and not right:
            right = left
        chosen = []
        for index, prop in [(a, left), (b, right)]:
            candidates = [f for f in self.by_entity[names[int(index)]]
                          if f.kind == "year" and (not prop or key(f.relation) == prop)]
            if not prop and len({key(f.relation) for f in candidates}) > 1:
                return decision("missing_context", candidates)
            check = self.unique(candidates)
            if not check["accepted"]:
                return check
            chosen.append(candidates[0])
        if diff:
            return self.calculate(chosen, op)
        x, y = chosen
        xv, _, xa = number(x.value)
        yv, _, ya = number(y.value)
        detail = f"{x.name} ({x.relation} {x.value}), {y.name} ({y.relation} {y.value})"
        if xv == yv or xa or ya:
            # Approximate dates do not define reliable bounds.
            if xv == yv:
                return decision("tie", chosen)
            return decision("approximate", chosen,
                            ("Nach den ungefähren Jahresangaben ja. " if (xv < yv if op == "vor" else xv > yv)
                             else "Nach den ungefähren Jahresangaben nein. ") + detail,
                            f"{xv} {'<' if xv < yv else '>'} {yv}")
        ok = xv < yv if op == "vor" else xv > yv
        return decision("confirmation" if ok else "contradiction", chosen,
                        ("Ja. " if ok else "Nein. ") + detail,
                        f"{xv} {'<' if xv < yv else '>'} {yv}")

    def single(self, q, name, pool):
        """Map grammatical variants onto the same stored property."""
        entity = r"(?:(?:der|die|das|den) )?" + re.escape(name)
        origin = r"(?:stammt|kommt|stammte|kam)"
        ask = re.fullmatch(r"(?:aus welchem (?:land|staat)|woher) " + origin + " " + entity, q)
        claim = re.fullmatch(origin + " " + entity + r" aus (?:(?:der|den|dem) )?(.+)", q)
        if ask or claim:
            group = [f for f in pool if key(f.relation) in {"herkunftsland", "ursprungsland", "herkunftsstaat"}]
            check = self.unique(group)
            if not claim or not check["accepted"]:
                return check
            if re.search(r"\b(und|oder|auch|nur|aus)\b", claim[1]):
                return decision("unknown_relation")
            same = key(subject(group[0].value)) == claim[1]
            return decision("confirmation" if same else "contradiction", group,
                            ("Ja. " if same else "Nein. ") + group[0].value)
        for date, _, _, pattern in EVENTS.values():
            match = re.fullmatch(r"(?:" + pattern + ") " + entity +
                                 r" (?:im jahr(?:e)? )?(\d{1,4})", q)
            if match:
                group = [f for f in pool if key(f.relation) == key(date)]
                check = self.unique(group)
                if not check["accepted"]:
                    return check
                year, _, approx = number(group[0].value)
                if approx:
                    return decision("approximate", group, "Nur ungefähr belegt. " + group[0].value)
                same = year == int(match[1])
                return decision("confirmation" if same else "contradiction", group,
                                ("Ja. " if same else "Nein. ") + group[0].value)
        return None

    def resolve(self, text):
        """Return None only if the question is outside the graph's scope."""
        if not self.rows:
            return None
        q = key(text)
        if q in self.other_questions:
            return None
        direct = self.by_question.get(q)
        if direct:
            return self.unique(direct, "exact")
        names = self.entities(q)
        event = next((v for v in EVENTS.values() if re.search(r"\b(?:" + v[3] + r")\b", q)), None)
        if event:
            before = re.fullmatch(r"gab es (?:bereits |schon )?vor (.+?) \w+ (?:bücher|werke|gebäude|firmen) in (.+)", q)
            if before:
                return self.before_actor(before[1], before[2], event)
        early = re.search(r"\b(früher|zuerst|älter|earlier|first|kleiner|niedriger|geringer)\b", q)
        late = re.search(r"\b(später|zuletzt|jünger|later|last|größer|höher|mehr)\b", q)
        difference = re.search(r"\b(differenz|unterschied|abstand|difference|wie viele jahre|how many years)\b", q)
        group_query = not names
        if not names and event and re.fullmatch(r"welches (?:buch|werk|unternehmen|gebäude) wurde (?:zuerst|zuletzt) \w+", q):
            names = list(dict.fromkeys(key(f.name) for f in self.rows if key(f.relation) == key(event[0])))
        if not names:
            return None
        parsed = fields(text)
        if parsed and key(parsed[0]) not in names:
            return decision("unknown_entity")
        pool = [f for name in names for f in self.by_entity[name]]
        if re.search(r"\b(nicht|kein|nie|never|not)\b", q):
            return decision("unsupported_negation")
        if len(names) == 1:
            if not group_query:
                masked = re.sub(r"(?<!\w)" + re.escape(names[0]) + r"(?!\w)", "@", q)
                if event and not re.search(r" (?:und|and) ", masked) and re.match(r"^(wann|wo|wer|in welchem jahr|in welcher stadt|an welchem ort|where|when|who) ", q):
                    if not re.fullmatch(r"(?:wann|wo|wer|in welchem jahr|in welcher stadt|an welchem ort|where|when|who) "
                                        r"(?:(?:wurde|war|ist|was|hat|hatte) (?:der |die |das |den |the )?@ (?:" + event[3] +
                                        r")|(?:" + event[3] + r") (?:der |die |das |den |the )?@)", masked):
                        return decision("unknown_entity")
            result = self.single(q, names[0], pool)
        else:
            result = self.temporal(q, names) if not group_query else None
        if result is not None:
            return result
        explicit = {key(f.relation) for f in pool if has(q, key(f.relation))}
        if early or late or difference:
            if re.search(r"wie viele jahre|how many years", q) and not group_query:
                return decision("unknown_entity")
            if difference and not group_query:
                # A qualifier must name the stored relation, without another unit.
                qualifier = re.fullmatch(r"(?:(?:was ist|wie gross ist) (?:die |der )?)?"
                                         r"(?:differenz|unterschied|abstand|difference) "
                                         r"(?:(?:im|der|des|in|von) )?(.+?) (?:zwischen|between) .+", q)
                if not qualifier or qualifier[1] not in explicit:
                    return decision("unknown_relation")
            if not group_query:
                # Compare only fully identified entities. A known prefix of
                # an unknown name must not count as another operand.
                marked = q
                for name in names:
                    marked = re.sub(r"(?<!\w)" + re.escape(name) + r"(?!\w)", "@", marked)
                if (re.search(r"\bzwischen\b|\bbetween\b", marked) and not re.search(
                        r"(?:zwischen|between) (?:der |dem |den |the )?@ (?:und|and) (?:der |dem |die |the )?@$", marked)
                        and not re.search(r"zwischen (?:der |dem |den )?\w+ (?:von |der |des )?@ und (?:der |dem |die |des )?@$", marked)):
                    return decision("unknown_entity")
                if marked.count("@") != len(names) or not re.search(
                        r"@ (?:und|oder|or|and) (?:der |die |das |des |dem |the )?@(?:$| (?:gedruckt|gegründet|eröffnet|entstanden)$)", marked):
                    return decision("unknown_entity")
            if len(names) == 1 and not (event and "welches " in q):
                return decision("missing_context")
            if len(names) < 2:
                return decision("missing_context")
            if event:
                explicit.add(key(event[0]))
            if not explicit:
                if difference or not re.search(r"\b(früher|später|älter|jünger|zuerst|zuletzt|earlier|later|first|last)\b", q):
                    return decision("unknown_relation")
                explicit = {key(f.relation) for f in pool if f.kind == "year"}
            if len(explicit) != 1 or (early and late):
                return decision("missing_context", pool)
            return self.compare(names, next(iter(explicit)), "difference" if difference else ("min" if early else "max"))
        if len(names) != 1:
            return decision("missing_context", pool)
        name = names[0]
        if event and re.match(r"^(wann und wo|wo und wann|when and where|where and when) ", q):
            if not re.fullmatch(r"(?:wann und wo|wo und wann|when and where|where and when) (?:wurde|war|was) (?:der |die |das |the )?" +
                                re.escape(name) + r" (?:" + event[3] + r")", q):
                return decision("unknown_entity")
            return self.combined(pool, event)
        if re.match(r"^(wann|wo|wer|in welchem jahr|in welcher stadt|an welchem ort|where|when|who) ", q):
            if event and q.startswith(("wer hat ", "wer hatte ")):
                if not re.fullmatch(r"wer (?:hat|hatte) (?:der |die |das |den )?" + re.escape(name) + r" (?:" + event[3] + r")", q):
                    return decision("unknown_entity")
            if not event and not parsed and re.search(r"\b(entstand|liegt|stammt|befindet)\b", q):
                if not q.endswith(" " + name) or re.search(r"\b(von|des|der firma)\b", q):
                    return decision("unknown_entity")
        for adjective, prop in [("hoch","höhe"), ("lang","länge"), ("schwer","gewicht"), ("breit","breite")]:
            if q == f"wie {adjective} ist {name}":
                explicit.add(prop)
        if event and q.startswith("in welchem land "):
            group = [f for f in pool if key(f.relation) == key(event[1])]
            choice = self.unique(group)
            if choice["accepted"]:
                town, sep, country = group[0].value.rpartition(" in ")
                if town and sep and country:
                    return decision("location_component", group, country)
            return decision("unknown_relation")
        if re.match(r"^ist (?:die |der |das )?.+ von ", q) or (not event and re.match(r"^(ist|hat|is) ", q)):
            for prop in explicit:
                claim = re.fullmatch(r"ist (?:die |der |das )?" + re.escape(prop) + " von " + re.escape(name) + r" (.+)", q)
                if claim:
                    group = [f for f in pool if key(f.relation) == prop]
                    choice = self.unique(group)
                    if not choice["accepted"]:
                        return choice
                    value = group[0].value
                    actual, proposed = number(value), number(clean(text)[-len(claim[1]):])
                    if bool(actual) != bool(proposed):
                        return decision("incompatible_units", group)
                    if actual and proposed:
                        if actual[1] != proposed[1]:
                            return decision("incompatible_units", group)
                        same = actual[0] == proposed[0]
                        if same and actual[2]:
                            return decision("approximate", group, f"Nur ungefähr belegt. {value}.")
                    else:
                        same = key(value) == claim[1]
                    return decision("confirmation" if same else "contradiction", group,
                                    ("Ja. " if same else "Abweichender Eintrag. ") + value)
            return decision("unknown_relation")
        if any(has(q, w) for w in ("wie teuer", "wie viele", "wie viel", "how many", "how much")) and not explicit:
            return decision("unknown_relation")
        if event and re.match(r"^(wurde|war|ist|hat|was|did) ", q):
            return self.verify(q, pool, event)
        if re.match(r"^(wann |when |in welchem jahr |aus welchem jahr )", q):
            kind = "year"
        elif re.match(r"^(wo |where |in welcher stadt |an welchem ort |in welchem land )", q):
            kind = "place"
        elif re.match(r"^(wer |who )", q):
            kind = "person"
        else:
            kind = None
        if kind and event:
            prop = event[{"year":0, "place":1, "person":2}[kind]]
            if not prop:
                return decision("unknown_relation")
            explicit.add(key(prop))
        if not explicit and kind:
            if not re.search(r"\b(entstand|entstanden|stammt|liegt|befindet|located|created|made)\b", q):
                return decision("unknown_relation")
            return self.unique([f for f in pool if f.kind == kind])
        if not explicit:
            return decision("unknown_relation")
        if len(explicit) > 1:
            return decision("missing_context", pool)
        chosen = [f for f in pool if key(f.relation) in explicit and (not kind or f.kind == kind)]
        return self.unique(chosen)

    def verify(self, q, pool, event):
        date, place, agent = [key(v) for v in event[:3]]
        entity = key(pool[0].name)
        tests = []
        actor = re.fullmatch(r"hat (.+?) (?:das |die |den )?" + re.escape(entity) + r" (?:.+)", q)
        if actor:
            tests.append((agent, actor[1]))
        if not actor:
            # Account for the whole subject before extracting any date.
            prefix = r"(?:wurde|war|ist|was|did) (?:(?:der|die|das|the) )?" + re.escape(entity)
            modifier = r"(?: (?:im jahr )?\d{3,4}| (?:vor|nach|before|after) \d{3,4}| in .+)"
            if not re.fullmatch(prefix + modifier + r"{1,2} (?:" + event[3] + r")", q):
                return decision("unknown_entity")
        remaining = q.replace(entity, " ")
        if len(re.findall(r"\b\d+\b", remaining)) > 1:
            return decision("missing_context")
        bound = re.search(r"\b(vor|nach|before|after) (\d{3,4})\b", remaining)
        if bound:
            if " in " in remaining or actor:
                return decision("missing_context")
            group = [f for f in pool if key(f.relation) == date]
            check = self.unique(group)
            if not check["accepted"]:
                return check
            val, _, approx = number(group[0].value)
            if approx:
                return decision("approximate", group, "Nur ungefähr belegt. " + group[0].value)
            earlier = bound[1] in {"vor", "before"}
            ok = val < int(bound[2]) if earlier else val > int(bound[2])
            return decision("confirmation" if ok else "contradiction", group,
                            ("Ja. " if ok else "Nein. ") + group[0].value)
        year = re.search(r"\b\d{3,4}\b", remaining)
        if year:
            tests.append((date, year[0]))
        location = re.search(r"\bin (.+?)(?: (?:im jahr )?\d{3,4})? (?:" + event[3] + r")$", remaining)
        if location:
            tests.append((place, location[1]))
        if " in " in remaining and not location:
            return decision("unknown_relation")
        if not tests:
            return decision("unknown_relation")
        used, conflicts, uncertain = [], [], []
        for prop, expected in tests:
            group = [f for f in pool if key(f.relation) == prop]
            check = self.unique(group)
            if not check["accepted"]:
                return check
            f = group[0]
            used.append(f)
            if prop == date:
                value, _, approx = number(f.value)
                if value != int(expected):
                    conflicts.append(f)
                elif approx:
                    uncertain.append(f)
            elif not has(key(f.value), expected):
                conflicts.append(f)
        detail = ", ".join(f"{f.relation} {f.value}" for f in used)
        if conflicts:
            return decision("contradiction", used, f"Das stimmt mit dem gespeicherten Eintrag nicht überein. {detail}.")
        if uncertain:
            return decision("approximate", used, f"Nur ungefähr belegt. {detail}.")
        return decision("confirmation", used, "Ja. " + detail + ".")
