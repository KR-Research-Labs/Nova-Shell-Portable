"""Conservative bilingual candidate selection for portable QA retrieval."""
from __future__ import annotations

import re
from dataclasses import dataclass

_STOP = frozenset("""
we our during help helps lässt now today yesterday tomorrow currently heute jetzt aktuell gestern morgen zurzeit beim während bleibt bleiben high a an and are as at be by can do does for from how i in is it of on or that the
their this to under was what when where which who why will with would you should
ein eine einer einem einen der die das den dem des und oder von im zu bei auf
mit für sich wie wer was wo warum wann ist sind kann können ich wir man durch
bitte please explain tell me about my dein mir erkläre welche welcher welches
""".split())
# Small, explicit concept groups. Never change stored R2 vectors.
_GROUPS = (
    "distributed decentralized decentralised verteilt verteilte verteilten dezentral dezentralen dezentrale",
    "stability stable reliable reliability stabil stabilität zuverlässig zuverlässigkeit",
    "load loads last auslastung",
    "ai ki",
    "pressure overload overloaded overloading überlastung überlastet überlasteten lastdruck",
    "latency delays delay latenz verzögerung",
    "inference inferencing inferenz",
    "network networks netz netzwerk netzwerke",
    "workload workloads arbeitslast arbeitslasten",
    "compute computing computational rechenleistung rechenkapazität",
    "balance balancing verteilen ausgleichen",
    "system systems systeme systemen",
    "maintain preserve erhalten keep keeps halten aufrechterhalten",
)
_TERMS = {word: group.split()[0] for group in _GROUPS for word in group.split()}


def words(text: str) -> list[str]:
    return re.findall(r"[^\W_]+(?:\+\+|#)?", text.casefold())


def concepts(text: str) -> set[str]:
    terms = set()
    for word in words(text):
        if word in _STOP:
            continue
        for suffix in ("überlastung", "stabilität", "netzwerk", "latenz"):
            if word.endswith(suffix) and len(word) >= len(suffix) + 3:
                terms.add(word[:-len(suffix)])
                word = suffix
                break
        terms.add(_TERMS.get(word, word))
    return terms


@dataclass(frozen=True)
class Evidence:
    exact: bool
    support: float
    matches: int
    required: int


def evidence(query: str, question: str, category: str, answer: str) -> Evidence:
    terms = concepts(query)
    exact = bool(question.strip()) and query.strip().casefold() == question.strip().casefold()
    anchors = concepts(question) | (concepts(category) - {"general"})
    shared = terms & anchors
    extra = (terms & concepts(answer)) - shared
    # Longer prompts need corroboration. Answer-only evidence needs two terms.
    required = 1 if len(terms) <= 1 else 2 if len(terms) <= 10 else 3
    matches = len(shared) + len(extra)
    support = (len(shared) + 0.5 * len(extra)) / max(1, len(terms))
    if not shared and len(extra) < 2:
        required = max(required, 2)
    return Evidence(exact, 1.0 if exact else support, matches, required)


def content_metrics(output: str, task: str, hits: list[dict]) -> tuple[float, float, float]:
    tokens = words(output)
    diversity = len(set(tokens)) / max(1, len(tokens))
    answer_terms = concepts(output)
    task_terms = concepts(task)
    overlap = len(task_terms & answer_terms) / max(1, len(task_terms))
    alignment = 0.0
    for hit in hits:
        expected = concepts(str(hit.get("answer", "")))
        if expected:
            coverage = len(expected & answer_terms) / len(expected)
            alignment = max(alignment, coverage * float(hit.get("score", 0)))
    return overlap, diversity, min(1.0, alignment)
