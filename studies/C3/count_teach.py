"""Counts the second look as the plan says (docs/C3_parents_who_teach_v1.md). python studies/C3/count_teach.py [towns so far are used]"""
import json, sys
from pathlib import Path
import numpy as np

OUT, TOWNS, YEAR = Path(__file__).parent / "out_teach", range(125, 137), 7200
KINDS = ("bob-today", "bob-seen", "bob-ghost", "bob-placed", "bob-taught", "dice-today", "dice-taught")
AGES = (3, 5, 8, 10, 12, 14)


def ci(d):
    d = np.asarray(d, float)
    k = np.random.default_rng(0).integers(len(d), size=(20000, len(d)))
    return "{:+.3f} [{:+.3f}, {:+.3f}]".format(d.mean(), *np.percentile(d[k].mean(1), [2.5, 97.5]))


def one(kind, t):
    y, x = json.load(open(OUT / f"{kind}_{t}.json")), np.load(OUT / f"{kind}_{t}.npz")
    rows, st, got = y["rows"], x["state"], x["got"].astype(int)
    r = {f"exam {a}": np.mean([v is not None for v in rows[a - 1]["exam"]]) for a in AGES}
    r |= {f"home exam {a}": np.mean([v is not None for v in rows[a - 1]["exam home"]]) for a in AGES}
    r["EXAM 12+14"] = (r["exam 12"] + r["exam 14"]) / 2
    s = lambda k, a, b: sum(q.get(k, 0) for q in rows[a:b]) / (b - a)  # noqa: E731
    r["falls a year 12-14"], r["falls a year 8-12"], r["falls a year 3-8"] = s("collapsed", 12, 14), s("collapsed", 8, 12), s("collapsed", 3, 8)
    took, led = np.r_[False, np.diff(got) > 0], np.convolve((st & 4) > 0, np.ones(31))[:len(st)] > 0
    age = np.arange(len(st)) / YEAR
    for a, b in ((3, 8), (8, 12), (12, 14)):
        m = (age >= a) & (age < b)
        r[f"plates a year {a}-{b}"], r[f"of them not led {a}-{b}"] = took[m].sum() / (b - a), (took & ~led)[m].sum() / (b - a)
    m = age >= 12
    r["at home 12-14"], r["hunger 12-14"] = float((x["place"][m] == 1).mean()), float(x["hunger"][m].astype(float).mean())
    r["led to the table a year 3-12"], r["food at home"] = s("led_table", 3, 12), float((x["home_food"] > 0).mean())
    return r


if __name__ == "__main__":
    towns = [t for t in TOWNS if all((OUT / f"{k}_{t}.json").exists() for k in KINDS)]
    A = {k: [one(k, t) for t in towns] for k in KINDS}
    print(len(towns), "towns:", towns)
    print(f"{'':30s}" + "".join(f"{k:>13s}" for k in KINDS))
    for q in A["bob-today"][0]:
        print(f"{q:30s}" + "".join(f"{np.mean([r[q] for r in A[k]]):13.3f}" for k in KINDS))
    d = lambda a, b, q: ci([x[q] - y[q] for x, y in zip(A[a], A[b])])  # noqa: E731
    E, F = "EXAM 12+14", "falls a year 12-14"
    print("A taught - today", d("bob-taught", "bob-today", E), "| taught - dice", d("bob-taught", "dice-taught", E))
    print("B seen - today  ", d("bob-seen", "bob-today", E), "| seen - dice", d("bob-seen", "dice-today", E), "| seen - ghost", d("bob-seen", "bob-ghost", E))
    print("C falls 12-14: taught - today", d("bob-taught", "bob-today", F), "| taught - dice in the taught town", d("bob-taught", "dice-taught", F))
    print("D taught - placed", d("bob-taught", "bob-placed", E), "| (told) placed - today", d("bob-placed", "bob-today", E))
