"""Property arithmetic over fully bound entities and explicit classes."""
from __future__ import annotations

import re
from dataclasses import dataclass
from fractions import Fraction

from .facts import key, number, decision, subject
from .quantities import UNITS, convert, render
from .structured import TYPES, forms, scalar

BASE = {"length":"m", "mass":"g", "power":"W", "time":"s", "energy":"J", "volume":"l",
        "frequency":"Hz", "area":"m²", "data":"B", "pressure":"Pa", "voltage":"V", "current":"A"}


class Missing(ValueError):
    """No unique, complete set of observations."""


@dataclass
class Column:
    label: str
    unit: str
    data: dict[str, Fraction]
    facts: list


def members(graph, noun):
    noun = key(noun)
    types = [f for f in graph.rows if key(f.relation) in TYPES]
    classes = {key(f.value) for f in types if noun in forms(key(f.value))}
    if len(classes) != 1:
        raise Missing("ambiguous" if classes else "missing_class")
    evidence = [f for f in types if key(f.value) in classes]
    return {key(f.name): f.name for f in evidence}, evidence


def column(graph, names, prop, target=None):
    rows, data = [], {}
    for name in sorted(names):
        facts = [f for f in graph.by_entity[name] if key(f.relation) == prop]
        if not facts:
            raise Missing("incomplete_group")
        if not graph.unique(facts)["accepted"]:
            raise Missing("ambiguous")
        fact = facts[0]
        value = number(fact.value)
        if fact.kind != "number" or not value or value[2]:
            raise Missing("uncertain_quantity")
        n, unit, _ = value
        if target is None:
            target = BASE[UNITS[unit][0]] if unit in UNITS else unit
        normalized = convert(n, unit, target)
        if normalized is None:
            raise Missing("incompatible_units")
        rows.append(fact)
        data[name] = normalized
    return Column(rows[0].relation, target, data, rows)


def bind(graph, phrase, group):
    if group:
        m = re.fullmatch(r"alle(?: (\w+))? (\w+)", phrase)
        names, evidence = members(graph, m[2] if m else phrase)
        if m and m[1] and scalar(m[1]) != len(names):
            raise Missing("count_mismatch")
        return names, evidence
    name = phrase if phrase in graph.by_entity else subject(phrase)
    if name not in graph.by_entity:
        raise Missing("unknown_entity")
    return {name: graph.by_entity[name][0].name}, []


def resolve_property(graph, names, phrase):
    props = {key(f.relation) for n in names for f in graph.by_entity[n]}
    if phrase in props:
        return phrase
    matches = {p for p in props if p in forms(phrase) or phrase in forms(p)}
    if len(matches) != 1:
        raise Missing("unknown_relation" if not matches else "ambiguous")
    return matches.pop()


def per(graph, phrase, numerator, denominator, op):
    names, evidence = bind(graph, phrase, op != "value")
    x = column(graph, names, resolve_property(graph, names, numerator))
    y = column(graph, names, resolve_property(graph, names, denominator))
    if x.label == y.label:
        raise Missing("invalid_operation")
    if 0 in y.data.values():
        return decision("division_by_zero", evidence + x.facts + y.facts)
    vals = {n:x.data[n] / y.data[n] for n in x.data}
    unit = (x.unit or x.label) + "/" + (y.unit or denominator.capitalize())
    label = lambda n: f"{names[n]} ({render(vals[n])} {unit})"
    unique = set(vals.values())
    match op:
        case "value":
            answer = f"{render(next(iter(unique)))} {unit}"
        case "common":
            if len(names) < 2:
                raise Missing("insufficient_evidence")
            if len(unique) == 1:
                answer = f"Alle {len(names)} haben {render(next(iter(unique)))} {unit}."
            else:
                answer = "Kein einheitlicher Wert. " + ", ".join(map(label, vals))
        case "min" | "max":
            best = (min if op == "min" else max)(unique)
            answer = ", ".join(label(n) for n, value in vals.items() if value == best)
        case _:
            raise Missing("invalid_operation")
    calc = [f"{names[n]}: {render(x.data[n])} / {render(y.data[n])} = {render(vals[n])}" for n in vals]
    result = decision("per_" + op, evidence + x.facts + y.facts, answer, "; ".join(calc))
    result.update(unit=unit, values={names[n]:render(v) for n,v in vals.items()})
    return result


def energy(graph, phrase, duration, symbol, group):
    names, evidence = bind(graph, phrase, group)
    hours = convert(duration, symbol, "h")
    if hours is None or duration < 0:
        raise Missing("invalid_duration")
    candidates = {key(f.relation) for n in names for f in graph.by_entity[n]
                  if (v := number(f.value)) and UNITS.get(v[1], ("",))[0] == "power"}
    if len(candidates) != 1:
        raise Missing("missing_context" if candidates else "unknown_relation")
    power = column(graph, names, candidates.pop(), "kW")
    total = sum(power.data.values())
    answer = f"{render(total * hours)} kWh"
    return decision("energy", evidence + power.facts, answer + " bei konstanter angegebener Leistung.",
                    f"{render(total)} kW × {render(hours)} h = {answer}")


def derive(graph, q):
    """Only intercept composition patterns. A missing operand cannot fall back to a partial match."""
    try:
        if m := re.fullmatch(r"wie viel energie (benötigt|benötigen|verbraucht|verbrauchen) (.+?)"
                             r"(?: zusammen)? (?:in|für) ([\w.,+-]+) (stunden?|h|minuten?|min|sekunden?|s|tag(?:e|en)?)", q):
            duration = scalar("eine" if m[3] == "einer" else m[3])
            if duration is None:
                raise Missing("invalid_duration")
            return energy(graph, m[2], duration, m[4] if m[4] in {"h","min","s"} else m[4].capitalize(), m[2].startswith("alle "))
        if q.startswith("wie viel energie ") and " in " in q:
            return decision("invalid_duration")
        if " pro " not in q:
            return None
        if m := re.fullmatch(r"wie viel(?:e)? (.+?) (?:hat|benötigt) (.+?) pro (.+)", q):
            return per(graph, m[2], m[1], m[3], "value")
        if m := re.fullmatch(r"wie viel (.+?) verbraucht (.+?) pro (.+)", q):
            return per(graph, m[2], m[1]+"verbrauch", m[3], "value")
        if m := re.fullmatch(r"welch(?:er|es|e) (.+?) verbraucht am (wenigsten|meisten) (.+?) pro (.+)", q):
            return per(graph, m[1], m[3]+"verbrauch", m[4], "min" if m[2]=="wenigsten" else "max")
        if m := re.fullmatch(r"welch(?:er|es|e) (.+?) hat (?:die|den|das) (geringste|kleinste|niedrigste|höchste|grösste)n? (.+?) pro (.+)", q):
            return per(graph, m[1], m[3], m[4], "max" if m[2] in {"höchste","grösste"} else "min")
        if m := re.fullmatch(r"welche gemeinsamkeit haben (.+?) hinsichtlich (?:ihres|ihrer|des|der) (.+?) pro (.+)", q):
            return per(graph, m[1], m[2], m[3], "common")
        if m := re.fullmatch(r"(.+?) pro (.+?) (?:von|bei|für) (.+)", q):
            return per(graph, m[3], m[1], m[2], "value")
        if m := re.fullmatch(r"(minimum|maximum|gemeinsamkeit) (.+?) pro (.+?) aller (.+)", q):
            return per(graph, m[4], m[2], m[3], {"minimum":"min","maximum":"max","gemeinsamkeit":"common"}[m[1]])
    except Missing as exc:
        return decision(str(exc))
    return None


def calculate(graph, entity, left, operator, right):
    """Explicit binary arithmetic, never interpret user expressions as code."""
    names, _ = bind(graph, key(entity), False)
    x = column(graph, names, key(left))
    y = column(graph, names, key(right))
    a, b = next(iter(x.data.values())), next(iter(y.data.values()))
    match operator:
        case "+" | "-":
            if x.unit != y.unit:
                raise Missing("incompatible_units")
            value = a+b if operator == "+" else a-b
            unit = x.unit
        case "*":
            value = a*b
            unit = "·".join(u for u in (x.unit,y.unit) if u)
            if {x.unit,y.unit} == {"W","s"}:
                unit = "J"
        case "/":
            if not b:
                raise Missing("division_by_zero")
            value = a/b
            unit = "" if x.unit == y.unit else (x.unit or "1") + "/" + (y.unit or y.label)
        case _:
            raise Missing("Erlaubte Operatoren sind + - * /")
    answer = f"{render(value)} {unit}".strip()
    return decision("derive", x.facts + y.facts, answer, f"{render(a)} {x.unit} {operator} {render(b)} {y.unit} = {answer}")
