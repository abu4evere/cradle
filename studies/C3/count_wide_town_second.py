"""The second count, another way: the exam from the list of every try, the falls from the step-by-step record. Written before the first life."""
import json

import numpy as np

D = "D:/cradle/studies/C3/out_wide/"
K = ("wide-taught", "bob-taught", "dice-taught", "wide-today", "bob-today")
ex, fa = {k: [] for k in K}, {k: [] for k in K}
for k in K:
    for t in range(137, 149):
        rows = json.load(open(f"{D}{k}_{t}.json"))["rows"]
        tries = [v for r in rows if round(r["age"]) in (12, 14) for v in r["exam"]]
        assert len(tries) == 40
        ex[k].append(sum(v is not None for v in tries) / 40)
        down = (np.load(f"{D}{k}_{t}.npz")["state"][12 * 7200:14 * 7200] & 1).astype(int)
        fa[k].append((np.diff(np.r_[0, down]) > 0).sum() / 2)
    print(f"{k:12s} exam {np.mean(ex[k]):.3f} falls a year {np.mean(fa[k]):.2f}")
r = np.random.default_rng(7)
def line(name, X, a, b):  # noqa: E302
    d = np.subtract(X[a], X[b]); m = np.sort([d[r.integers(12, size=12)].mean() for _ in range(20000)])
    print(f"{name} {d.mean():+.3f} [{m[500]:+.3f}, {m[19499]:+.3f}]")
line("T1 wide - today's", ex, K[0], K[1]); line("T1 wide - dice", ex, K[0], K[2]); line("T2 wide - today's", fa, K[0], K[1]); line("T2 wide - dice", fa, K[0], K[2]); line("T3 taught - not", ex, K[0], K[3])  # noqa: E702
