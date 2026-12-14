"""Offline context comparison. No network, external process or model runtime."""
from __future__ import annotations

import hashlib
import json
import math
import os
import tempfile
from functools import lru_cache
from pathlib import Path

from .relevance import concepts, words


def load_feedback(path: Path) -> dict[str, dict[str, str]]:
    if not path.exists():
        return {}
    raw = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(raw, dict) or not all(
        isinstance(value, dict) and all(v in ("accept", "reject") for v in value.values())
        for value in raw.values()
    ):
        raise ValueError(f"Invalid feedback file: {path}")
    return raw


def similar_example(query: str, example: str) -> bool:
    left, right = concepts(query), concepts(example)
    return bool(left and right and len(left & right) / len(left | right) >= 0.75)


def write_json(path: Path, value: object) -> None:
    """Replace only after the new JSON is flushed and closed (also on Windows)."""
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
        temp = Path(handle.name)
    try:
        with temp.open("w", encoding="utf-8") as stream:
            json.dump(value, stream, ensure_ascii=False, indent=2, allow_nan=False)
            stream.flush()
            os.fsync(stream.fileno())
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


@lru_cache(maxsize=1)
def _table():
    raw = Path(__file__).with_name("context.nsv").read_bytes()
    if hashlib.sha256(raw).hexdigest() != "dc969b93c4da0f8219406d3205ad48880edf43b9c9d22b55ee358af3b3f57dee":
        raise ValueError("Invalid R4 context vector table")
    count = int.from_bytes(raw[4:8], "little")
    end = 8 + count * 100
    ids = {term: idx for idx, term in enumerate(raw[end:].decode().splitlines())}
    return memoryview(raw)[8:end].cast("b"), ids


@lru_cache(maxsize=8192)
def vector(term: str) -> tuple[float, ...]:
    data, ids = _table()
    idx = ids.get(term)
    if idx is None:
        return ()
    return tuple(value / 200 for value in data[idx * 100:idx * 100 + 100])


def centroid(terms: set[str]) -> tuple[float, ...]:
    vectors = [v for word in sorted(terms) if (v := vector(word))]
    if not vectors:
        return ()
    total = tuple(map(sum, zip(*vectors)))
    norm = math.hypot(*total) or 1.0
    return tuple(value / norm for value in total)


def neighbors(rows: list[dict]) -> dict[str, list[set[str]]]:
    """Bounded posting lists. Compare contexts before linking neighboring rows."""
    graph = {}
    for row in rows:
        terms = concepts(row["question"]) | (concepts(row["category"]) - {"general"})
        context = terms | concepts(row["answer"])
        if len(context) > 48:
            continue
        for term in terms:
            bucket = graph.setdefault(term, [])
            if len(bucket) <= 16 and context not in bucket:
                bucket.append(context)
    return {term: values for term, values in graph.items() if len(values) <= 16}


def related(known: set[str], adjacent: set[str]) -> bool:
    ranks = _table()[1]
    left = centroid({w for w in known - adjacent if ranks.get(w, 0) >= 5000})
    right = centroid({w for w in adjacent - known if ranks.get(w, 0) >= 5000})
    return sum(a * b for a, b in zip(left, right)) >= 0.30


def contrast(query: str, record: dict, examples: dict[str, str], graph: dict[str, list[set[str]]]) -> tuple[bool, float, str]:
    """Score only the context left after removing shared concepts."""
    normalized = canonical(query)
    if normalized in examples:
        accepted = examples[normalized] == "accept"
        return accepted, float(accepted), "feedback"
    terms = concepts(query)
    anchors = concepts(record["question"]) | (concepts(record["category"]) - {"general"})
    known = anchors | concepts(record["answer"])
    for sample, label in examples.items():
        if label == "accept" and similar_example(query, sample):
            known.update(concepts(sample))
    residual = terms - known
    reference = known - terms
    # An explicitly rejected context should not come back with different filler words.
    for sample, label in examples.items():
        if label == "reject":
            negative = concepts(sample) - known
            if negative and len(negative & residual) / len(negative | residual) >= 0.6:
                return False, 0.0, "negative_context"
    if not residual:
        return True, 1.0, "covered"
    if len(residual) > 48:
        return False, 0.0, "context_too_long"
    if not reference or not terms:
        return False, 0.0, "unsupported"
    neighborhood = set()
    for term in sorted(terms & anchors)[:12]:
        for adjacent in graph.get(term, []):
            if known != adjacent and related(known, adjacent):
                neighborhood.update(adjacent)
    candidates = (reference | neighborhood) - terms
    # Less frequent vocabulary defines the topic. Also allow a strong link
    # to an individual concept when the centroid covers multiple subjects.
    ranks = _table()[1]
    distinctive = {w for w in candidates if ranks.get(w, 0) >= 5000}
    center = centroid(distinctive or candidates)
    local = [vector(w) for w in sorted(candidates)[:96] if ranks.get(w, 0) >= 2000]
    similarities = []
    for term in sorted(residual):
        v = vector(term)
        affinity = sum(a * b for a, b in zip(v, center))
        nearest = max((sum(a * b for a, b in zip(v, u)) for u in local), default=0.0)
        similarities.append(max(affinity, nearest - 0.13))
    average = sum(similarities) / len(similarities)
    peak = max(similarities)
    affinity = 0.55 * average + 0.45 * peak
    passed = (affinity >= 0.29 or (peak >= 0.32 and average >= 0.12)) and min(similarities) >= -0.02
    return passed, min(1.0, max(0.0, affinity)), "context" if passed else "conflict"


def canonical(text: str) -> str:
    return " ".join(words(text))


def key(row: dict) -> str:
    fields = [row[name] for name in ("question", "category", "answer")]
    return hashlib.sha256(json.dumps(fields, ensure_ascii=False).encode()).hexdigest()
