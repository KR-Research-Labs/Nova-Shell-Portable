"""Reproduce the noise sweep reported in ForschungsberichtR9R12.md."""
import sys
from pathlib import Path
from collections import Counter
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from nova.power_groups import discover


def trial(seed, sigma, count):
    rng = np.random.default_rng(seed)
    size = 36 // count
    x = np.tile(np.geomspace(1, 10, size), count)
    y = np.concatenate([c * x[:size]**p for c, p in
                        [(0.65, 0.28), (1.6, 0.62), (4.1, 0.93)][:count]])
    y *= np.exp(rng.normal(0, sigma, len(x)))
    group = discover(x, y, list(range(len(x))))
    if group is None:
        return "absent"
    found = {frozenset(c["members"]) for c in group["components"]}
    truth = {frozenset(range(i, i + size)) for i in range(0, len(x), size)}
    return "exact" if found == truth else "other"


if __name__ == "__main__":
    print("sigma,exact,other,absent,false_split")
    for sigma in (0, .006, .01, .015, .02, .03, .05, .1):
        outcomes = Counter(trial(seed, sigma, 3) for seed in range(200))
        splits = sum(trial(seed, sigma, 1) != "absent" for seed in range(200))
        print(sigma, outcomes["exact"], outcomes["other"], outcomes["absent"], splits, sep=",")
