"""Closed-scope fact queries. All operands must be bound before evaluation."""
from __future__ import annotations

import re
from fractions import Fraction

from .facts import EVENTS, clean, decision, key, number, subject
from .quantities import convert, render

WORDS = dict(zip("null eins zwei drei vier fünf sechs sieben acht neun zehn elf zwölf dreizehn vierzehn fünfzehn sechzehn siebzehn achtzehn neunzehn zwanzig".split(), range(21)))
WORDS.update(dict(ein=1, eine=1, einen=1, doppelt=2, dreimal=3, halb=Fraction(1, 2)))
for tens, suffix in enumerate(("zwanzig", "dreissig", "vierzig", "fünfzig", "sechzig", "siebzig", "achtzig", "neunzig"), 2):
    WORDS[suffix] = tens * 10
    for ones, prefix in enumerate("ein zwei drei vier fünf sechs sieben acht neun".split(), 1):
        WORDS[prefix + "und" + suffix] = tens * 10 + ones
SIZE = {
    "gross": {"grösse", "durchmesser", "höhe", "länge", "breite", "tiefe", "fläche", "volumen"},
    "lang": {"länge"}, "hoch": {"höhe"}, "breit": {"breite"},
    "schwer": {"masse", "gewicht"}, "tief": {"tiefe"}, "schnell": {"geschwindigkeit"},
}
TYPES = {"typ", "klasse", "objekttyp"}
ARTICLE = r"(?:(?:der|die|das|den|dem|des) )?"


def scalar(text):
    if text in WORDS:
        return WORDS[text]
    if re.fullmatch(r"[+-]?\d{1,15}(?:[.,]\d{1,8})?", text):
        return Fraction(text.replace(",", "."))
    return None


def forms(noun):
    # Regular German plurals, with optional umlaut. No fuzzy substring matching.
    roots = {noun}
    if m := re.search(r"(au|[aou])([^aou]*)$", noun):
        roots.add(noun[:m.start()] + m[1].translate(str.maketrans("aou", "äöü"))[:1] + m[1][1:] + m[2])
    return {root + suffix for root in roots for suffix in ("", "e", "en", "n", "s", "er")}


def check_value(graph, rows, expected):
    selected = graph.unique(rows)
    if not selected["accepted"]:
        return selected
    value = rows[0].value
    actual = number(value)
    proposed = number(expected)
    calculation = ""
    if actual:
        if proposed is None:
            return decision("invalid_value", rows)
        converted = convert(actual[0], actual[1], proposed[1])
        if converted is None:
            return decision("incompatible_units", rows)
        if actual[2] or proposed[2]:
            return decision("approximate", rows, "Nur ungefähr belegt. " + value)
        same = converted == proposed[0]
        if actual[1] != proposed[1]:
            calculation = f"{value} = {render(converted)} {proposed[1]}"
    else:
        if proposed or re.search(r"\b(oder|nicht|nur|auch)\b", key(expected)):
            return decision("unknown_relation")
        same = key(value) == key(expected)
    return decision("confirmation" if same else "contradiction", rows,
                    ("Ja. " if same else "Abweichender Eintrag. ") + (calculation or value), calculation)


def aggregate(graph, noun, prop, op, count=None):
    """Class membership is explicit. Never silently omit a missing value."""
    classes = {key(f.value) for f in graph.rows if key(f.relation) in TYPES and noun in forms(key(f.value))}
    if len(classes) != 1:
        return decision("missing_class" if not classes else "ambiguous")
    members = [f for f in graph.rows if key(f.relation) in TYPES and key(f.value) in classes]
    names = sorted({key(f.name) for f in members})
    if count is not None and scalar(count) != len(names):
        return decision("count_mismatch", members)
    if op == "count":
        return decision(op, members, str(len(names)), f"count = {len(names)}")
    chosen = []
    for name in names:
        rows = [f for f in graph.by_entity[name] if key(f.relation) == prop]
        if not rows:
            return decision("incomplete_group", members + chosen)
        check = graph.unique(rows)
        if not check["accepted"]:
            return check
        chosen.append(rows[0])
    evidence = members + chosen
    values = [number(f.value) for f in chosen]
    if not all(values) or any(v[2] for v in values):
        return decision("uncertain_quantity", evidence)
    unit = values[0][1]
    nums = [convert(v[0], v[1], unit) for v in values]
    if None in nums:
        return decision("incompatible_units", evidence)
    expr = f"{op}({', '.join(map(render, nums))})"
    if op in {"min", "max"}:
        best = (min if op == "min" else max)(nums)
        winners = [f"{f.name} ({f.value})" for f, n in zip(chosen, nums) if n == best]
        return decision(op, evidence, ", ".join(winners), expr)
    if chosen[0].kind == "year":
        return decision("invalid_operation", evidence)
    result = sum(nums)
    if op == "mean":
        result /= len(nums)
    answer = f"{render(result)} {unit}".strip()
    return decision(op, evidence, answer, f"{expr} = {answer}")


def group_query(graph, q):
    if m := re.fullmatch(r"welch(?:er|e|es) (\w+) hat " + ARTICLE +
                         r"(meisten|grösste[nrs]?|höchste[nrs]?|wenigsten|kleinste[nrs]?|niedrigste[nrs]?|geringste[nrs]?) (.+)", q):
        op = "max" if m[2].startswith(("meisten", "grösste", "höchste")) else "min"
        return aggregate(graph, m[1], m[3], op)
    if m := re.fullmatch(r"wie viele (.+?) haben alle (?:(\w+) )?(\w+) (zusammen|insgesamt|im durchschnitt)", q):
        return aggregate(graph, m[3], m[1], "mean" if m[4] == "im durchschnitt" else "sum", m[2])
    if m := re.fullmatch(r"(summe|mittelwert|durchschnitt|minimum|maximum) " + ARTICLE + r"(.+?) (?:aller|von allen) (\w+)", q):
        op = {"summe":"sum", "mittelwert":"mean", "durchschnitt":"mean", "maximum":"max", "minimum":"min"}
        return aggregate(graph, m[3], m[2], op[m[1]])
    if m := re.fullmatch(r"wie viele (\w+) gibt es", q):
        return aggregate(graph, m[1], None, "count")
    if m := re.fullmatch(r"welch(?:er|e|es) (\w+) wurde (zuerst|zuletzt) (\w+)", q):
        for date, _, _, verbs in EVENTS.values():
            if re.fullmatch(verbs, m[3]):
                result = aggregate(graph, m[1], key(date), "min" if m[2] == "zuerst" else "max")
                if result["reason"] == "missing_class" and not any(key(f.relation) in TYPES for f in graph.rows):
                    return None  # R6 implicit groups
                return result
    return None


def ratio(graph, names, q):
    if len(names) != 2:
        return None
    masked = q
    for i, name in enumerate(names):
        masked = re.sub(r"(?<!\w)" + re.escape(name) + r"(?!\w)", f"@{i}", masked)
    if m := re.fullmatch(r"ist " + ARTICLE + r"@(\d) (\w+|\d+[.,]\d+)(?: mal)? so (\w+) wie " + ARTICLE + r"@(\d)", masked):
        a, factor, adjective, b = m.groups()
        wanted = SIZE.get(adjective, set())
        if scalar(factor) is None:
            return decision("invalid_value")
    elif m := re.fullmatch(r"hat " + ARTICLE + r"@(\d) (\w+|\d+[.,]\d+)(?: mal)? so viele (.+?) wie " + ARTICLE + r"@(\d)", masked):
        a, factor, prop, b = m.groups()
        wanted = {prop}
        if scalar(factor) is None:
            return decision("invalid_value")
    elif m := re.fullmatch(r"verhältnis " + ARTICLE + r"(.+?) (?:von|zwischen) @(\d) (?:zu|und) @(\d)", masked):
        prop, a, b = m.groups()
        wanted, factor = {prop}, None
    else:
        return None
    chosen = []
    for index in (a, b):
        rows = [f for f in graph.by_entity[names[int(index)]] if key(f.relation) in wanted]
        if len({key(f.relation) for f in rows}) > 1:
            return decision("missing_context", rows)
        check = graph.unique(rows)
        if not check["accepted"]:
            return check
        chosen.append(rows[0])
    x, y = chosen
    if key(x.relation) != key(y.relation) or x.kind == "year":
        return decision("unknown_relation", chosen)
    u, v = number(x.value), number(y.value)
    if not u or not v or u[2] or v[2]:
        return decision("uncertain_quantity", chosen)
    den = convert(v[0], v[1], u[1])
    if den is None:
        return decision("incompatible_units", chosen)
    if not den:
        return decision("division_by_zero", chosen)
    quotient = Fraction(u[0]) / den
    calc = f"{render(u[0])} / {render(den)} = {render(quotient)}"
    if factor is None:
        return decision("ratio", chosen, render(quotient), calc)
    ok = scalar(factor) == quotient
    return decision("confirmation" if ok else "contradiction", chosen,
                    ("Ja. " if ok else "Nein. ") + f"{x.relation}, Faktor {render(quotient)}.", calc)


def individual(graph, names, text):
    q = key(text)
    if len(names) != 1:
        return ratio(graph, names, q)
    name = names[0]
    pool = graph.by_entity[name]
    entity = ARTICLE + re.escape(name)

    def select(prop):
        return [f for f in pool if key(f.relation) == prop]

    if q.startswith("wie viele ") and not q.startswith("wie viele jahre "):
        m = re.fullmatch(r"wie viele (.+?) hat " + entity, q)
        return graph.unique(select(m[1])) if m else decision("unknown_entity")
    if m := re.fullmatch(r"wie (\w+) ist " + entity, q):
        if m[1] in SIZE:
            rows = [f for f in pool if key(f.relation) in SIZE[m[1]]]
            if len({key(f.relation) for f in rows}) > 1:
                return decision("missing_context", rows)
            return graph.unique(rows)
    if m := re.fullmatch(r"wie lange (?:benötigt|braucht) " + entity + r" für (?:einen|eine|ein|den|die|das) (\w+)", q):
        return graph.unique(select(m[1] + "zeit") + select(m[1] + "dauer"))
    if m := re.fullmatch(r"hat " + entity + r" (\S+) (.+)", q):
        n = scalar(m[1])
        if n is not None:
            return check_value(graph, select(m[2]), render(n))
    if m := re.fullmatch(r"besteht " + ARTICLE + r"(.+?) von " + entity + r" aus (.+)", q):
        return check_value(graph, select(m[1]), clean(text)[-len(m[2]):])
    if m := re.fullmatch(r"aus welch(?:em|er|en) \w+ besteht " + ARTICLE + r"(.+?) von " + entity, q):
        return graph.unique(select(m[1]))
    if q.startswith("besteht ") or " besteht " in q:
        return decision("unknown_entity")
    if m := re.fullmatch(r"ist " + ARTICLE + r"(.+?) von " + entity + r" (.+)", q):
        rows = select(m[1])
        if rows:
            expected = m[2]
            if not number(rows[0].value) and " " in expected and expected != key(rows[0].value):
                return decision("ambiguous_claim")
            if number(rows[0].value):
                expected = clean(text)[-len(expected):]
            return check_value(graph, rows, expected)
        return decision("unknown_relation")
    if m := re.fullmatch(r"wie (?:ist|gross ist|lang ist|lange ist|hoch ist) " + ARTICLE + r"(.+?) von " + entity, q):
        return graph.unique(select(m[1]))
    return None
