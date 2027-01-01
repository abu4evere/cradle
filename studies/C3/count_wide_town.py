"""Counts Bob with the wider brain in the town as the plan says (docs/C3_wide_in_the_town_v1.md); written before the first life. python studies/C3/count_wide_town.py"""
import json
from pathlib import Path

import numpy as np

import count_teach as C

C.OUT = Path(__file__).parent / "out_wide"
TOWNS, KINDS = range(137, 149), ("wide-taught", "bob-taught", "dice-taught", "wide-today", "bob-today")


def goes(kind, t, a, b):
    """Times he comes within 2 steps of a laid table at home, not led, and how many of them end with a plate in his hand."""
    x = np.load(C.OUT / f"{kind}_{t}.npz")
    i = slice(a * C.YEAR, b * C.YEAR)
    near = (x["place"][i] == 1) & (x["plates"][i] > 0) & (x["table"][i] <= 2) & ((x["state"][i] & 7) == 0)
    got = np.r_[np.diff(x["got"][i].astype(int)) > 0, False]
    edge = np.flatnonzero(np.diff(np.r_[0, near.astype(int), 0]))
    return [bool(got[max(s - 1, 0):e + 1].any()) for s, e in zip(edge[::2], edge[1::2])]


if __name__ == "__main__":
    A = {k: [C.one(k, t) for t in TOWNS] for k in KINDS}
    for k in KINDS:
        for r, t in zip(A[k], TOWNS):
            for a, b in ((3, 8), (8, 12), (12, 14)):
                g = goes(k, t, a, b)
                r[f"goes at a laid table a year {a}-{b}"], r[f"of them with a plate {a}-{b}"] = len(g) / (b - a), float(np.mean(g or [0]))
    print(f"{'':36s}" + "".join(f"{k:>13s}" for k in KINDS))
    for q in A["bob-today"][0]:
        print(f"{q:36s}" + "".join(f"{np.mean([r[q] for r in A[k]]):13.3f}" for k in KINDS))
    d = lambda a, b, q: C.ci([x[q] - y[q] for x, y in zip(A[a], A[b])])  # noqa: E731
    E, F, up, down = "EXAM 12+14", "falls a year 12-14", lambda s: s.split("[")[1][0] == "+" and float(s.split("[")[1].split(",")[0]) > 0, lambda s: float(s.split(",")[1].strip(" ]")) < 0
    t1 = [d("wide-taught", k, E) for k in ("bob-taught", "dice-taught")]
    t2 = [d("wide-taught", k, F) for k in ("bob-taught", "dice-taught")]
    t3 = d("wide-taught", "wide-today", E)
    print("T1 exam: wide - today's", t1[0], "| wide - dice", t1[1], "YES" if all(map(up, t1)) else "NO")
    print("T2 falls: wide - today's", t2[0], "| wide - dice", t2[1], "YES" if all(map(down, t2)) else "NO")
    print("T3 exam: wide taught - wide not taught", t3, ("YES" if up(t3) else "NO") if all(map(up, t1)) else "not asked, T1 is a no")
    print("beside: exam, wide not taught - today's not taught", d("wide-today", "bob-today", E), "| falls, wide taught - wide not taught", d("wide-taught", "wide-today", F))
    I = [(a[E] - b[E]) - (c[E] - e[E]) for a, b, c, e in zip(A["wide-taught"], A["wide-today"], A["bob-taught"], A["bob-today"])]
    print("beside: does teaching do more for the wide brain? (exam)", C.ci(I))
