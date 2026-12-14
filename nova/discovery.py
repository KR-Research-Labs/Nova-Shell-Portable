"""Small-sample discovery and prospective checks. No executable expressions in storage."""
from __future__ import annotations

import json
import sqlite3
from collections import Counter
from contextlib import closing
from fractions import Fraction
from itertools import combinations
from math import sqrt

from .derived import Missing, members, column
from .facts import key
from .quantities import render


def describe(xs, ys):
    """Report sample statistics separately from exact equalities."""
    n = len(xs)
    sx, sy = sum(xs), sum(ys)
    dx = [n*x - sx for x in xs]
    dy = [n*y - sy for y in ys]
    cross = sum(a*b for a,b in zip(dx,dy))
    scale = sum(v*v for v in dx)*sum(v*v for v in dy)
    r = (1 if cross >= 0 else -1)*sqrt(float(cross*cross/scale)) if scale else None
    order = "undetermined"
    if len(set(xs)) == n:
        values = [y for _,y in sorted(zip(xs,ys))]
        if len(set(values)) == 1:
            order = "constant"
        elif values == sorted(values):
            order = "nondecreasing"
        elif values == sorted(values, reverse=True):
            order = "nonincreasing"
        else:
            order = "mixed"
    return dict(pearson_r=r, order=order)


def predict(model, x, y):
    """Check a frozen exact equation against one observation."""
    match model["operation"]:
        case "ratio":
            return None if x == 0 else y/x
        case "product":
            return y*x
        case "difference":
            return y-x
        case "sum":
            return y+x
        case "linear":
            return y-Fraction(model["slope"])*x
        case _:
            raise ValueError("Unbekannte Hypothesenform")


def fit(names, x, y):
    xs, ys = list(x.data.values()), list(y.data.values())
    if len(set(xs)) < 2 or len(set(ys)) < 2:
        return [], None
    stats = dict(x=x.label, y=y.label, n=len(xs), **describe(xs,ys))
    if all(xs):
        stats["ratio_order_by_x"] = describe(xs, [b/a for a,b in zip(xs,ys)])["order"]
    models = []
    operators = [("ratio","/"), ("product","*")]
    if x.unit == y.unit:
        operators.extend([("difference","-"), ("sum","+")])
    for op, symbol in operators:
        model = dict(operation=op, x=x.label, y=y.label, x_unit=x.unit, y_unit=y.unit)
        values = {n:predict(model, x.data[n], y.data[n]) for n in x.data}
        if None in values.values():
            continue
        value, support = Counter(values.values()).most_common(1)[0]
        if support < 3 or support*2 <= len(names):
            continue
        exceptions = {names[n]:render(v) for n,v in values.items() if v != value}
        if len({x.data[n] for n,v in values.items() if v == value}) < 3:
            continue
        unit = (y.unit or y.label) + symbol + (x.unit or x.label) if op in {"ratio","product"} else x.unit
        model.update(expression=f"{y.label} {symbol} {x.label}", value=render(value), unit=unit,
                     support=support, exceptions=exceptions, status="counterexamples" if exceptions else "candidate")
        models.append(model)
    if len(set(xs)) >= 3 and not any(m["status"]=="candidate" for m in models):
        j = next(i for i,v in enumerate(xs) if v != xs[0])
        slope = (ys[j]-ys[0])/(xs[j]-xs[0])
        offset = ys[0] - slope*xs[0]
        if all(yv == slope*xv + offset for xv,yv in zip(xs,ys)):
            models.append(dict(operation="linear", x=x.label, y=y.label, x_unit=x.unit, y_unit=y.unit,
                               expression=f"{y.label} = {render(slope)} * {x.label} + {render(offset)}",
                               slope=render(slope), value=render(offset), unit=y.unit, support=len(xs),
                               exceptions={}, status="candidate"))
    return models, stats


def generate(graph, noun):
    names, _ = members(graph, noun)
    if len(names) < 3:
        raise Missing("Mindestens drei verschiedene Objekte erforderlich")
    properties = {key(f.relation) for n in names for f in graph.by_entity[n] if f.kind == "number"}
    columns, skipped = [], {}
    for prop in sorted(properties):
        try:
            columns.append(column(graph,names,prop))
        except Missing as exc:
            skipped[prop] = str(exc)
    columns.sort(key=lambda c:(bool(c.unit), key(c.label)))
    candidates, associations = [], []
    for x,y in combinations(columns,2):
        found, stats = fit(names,x,y)
        candidates.extend(found)
        if stats:
            associations.append(stats)
    return dict(group=noun, observations=len(names), entities=sorted(names.values()), skipped=skipped,
                models=candidates, associations=associations, independent_validation=False,
                measurements={c.label:dict(unit=c.unit, values={names[n]:render(v) for n,v in c.data.items()}) for c in columns})


def review(graph, base):
    """A validation never refits its baseline. Missing/changed rows are explicit."""
    names, _ = members(graph, key(base["group"]))
    previous = {key(n):n for n in base["entities"]}
    prior = set(previous)
    results = []
    for model in base["models"]:
        if model["status"] != "candidate":
            continue
        changed = sorted(prior - names.keys())
        passed, failed, missing, predictions = [], {}, [], {}
        for n in sorted(names):
            try:
                x,y = [column(graph,{n:n},key(model[k]),model[k+"_unit"]).data[n] for k in ("x","y")]
            except Missing:
                missing.append(names[n])
                continue
            if n in prior:
                if any(Fraction(base["measurements"][model[k]]["values"][previous[n]]) != v
                       for k,v in [("x",x),("y",y)]):
                    changed.append(names[n])
                continue
            value = predict(model,x,y)
            if model["operation"] == "linear":
                predicted = Fraction(model["slope"])*x + Fraction(model["value"])
                predictions[names[n]] = dict(predicted=render(predicted), actual=render(y), unit=model["y_unit"])
            if value is None:
                missing.append(names[n])
            elif value != Fraction(model["value"]):
                failed[names[n]] = render(value)
            else:
                passed.append(names[n])
        status = ("falsified" if failed else "inconclusive" if missing or changed else
                  "supported_on_new_data" if passed else "no_new_data")
        results.append(dict(expression=model["expression"], expected=model["value"], unit=model["unit"],
                            status=status, passed=passed, predictions=predictions, exceptions=failed, unavailable=missing, changed=changed))
    return dict(group=base["group"], checks=results, independent_validation=False)


def run(root, graph, action, noun, baseline=None, fields=None, *, power=False):
    """Store versioned, local, append-only snapshots separately from training."""
    db = root / "discovery.sqlite3"
    with closing(sqlite3.connect(db)) as conn, conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS runs
                     (id INTEGER PRIMARY KEY, created TEXT DEFAULT CURRENT_TIMESTAMP,
                      category TEXT, action TEXT, payload TEXT)""")
        if action == "summary":
            from .research import summary
            row = conn.execute("""SELECT id,action,payload FROM runs WHERE category=?
                             AND (? IS NULL OR id=?) ORDER BY id DESC LIMIT 1""",(key(noun),baseline,baseline)).fetchone()
            if not row:
                raise Missing("Lauf nicht gefunden")
            return summary(dict(id=row[0], action=row[1], **json.loads(row[2])))
        if action == "history":
            return [dict(id=i, created=t, action=a, **json.loads(p)) for i,t,a,p in conn.execute(
                "SELECT id,created,action,payload FROM runs WHERE category=? ORDER BY id DESC",(key(noun),))]
        if action == "discover":
            report = generate(graph, noun)
            from .research import search, targeted
            report["research"] = targeted(report, fields, power=power) if fields else search(report)
            from .dimensions import annotate
            annotate(report)
        elif action == "validate":
            row = conn.execute("""SELECT id,payload FROM runs WHERE category=? AND action='discover'
                             AND (? IS NULL OR id=?) ORDER BY id DESC LIMIT 1""",(key(noun),baseline,baseline)).fetchone()
            if not row:
                raise Missing("Kein passender Ausgangslauf vorhanden")
            base = json.loads(row[1])
            report = review(graph, base)
            report["baseline"] = row[0]
            if "research" in base:
                from .research import validate, review_regimes
                current = members(graph, key(noun))[0]
                report["research_checks"] = validate(graph, base, current)
                report["regime_checks"] = review_regimes(graph, base, current)
        else:
            raise ValueError("Ungültige Operation")
        cursor = conn.execute("INSERT INTO runs(category,action,payload) VALUES(?,?,?)",
                              (key(noun),action,json.dumps(report,ensure_ascii=False,allow_nan=False)))
        created = conn.execute("SELECT created FROM runs WHERE id=?", (cursor.lastrowid,)).fetchone()[0]
        return dict(id=cursor.lastrowid, created=created, action=action, **report)
