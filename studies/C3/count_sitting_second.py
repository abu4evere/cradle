"""Second count of the sitting room, written before any result was opened: from the raw goes alone, no code shared with sitting_room.py.
A go is [when, had before, steps to the bread or 0 or less if none ...]; the third number is read as the plan says: a bread within 10 steps.
Intervals: Student's t over the twelve Bobs, beside them signs turned by dice (all 4,096 ways)."""
import glob, itertools, json, os
import numpy as np

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out_plate", "sitting")
L = {}
for f in glob.glob(os.path.join(D, "*.json")):
    r = json.load(open(f))
    L[r["n"], r["i"]] = r
bobs = sorted({i for _, i in L})
assert len(L) == 48 and len(bobs) == 12, (len(L), len(bobs))
share = {}
for (n, i), r in L.items():
    after = [g for g in r["goes"] if g[0] == "after"]
    lessons = [g for g in r["goes"] if g[0] == "lesson"]
    assert len(after) == 20 and after == r["goes"][-20:], (n, i, len(after))
    share[n, i] = sum(1 for g in after if g[2] is not None and 0 < g[2] < 11) / 20
    assert len(lessons) >= 100, (n, i, len(lessons))
for n in (1, 5, 10, 20):
    print(n, round(sum(share[n, i] for i in bobs) / 12, 3), [share[n, i] for i in bobs])
T = 2.20099  # Student, 11 free, 95 of 100
for name, n in (("S1", 20), ("S2", 10), ("S3", 5)):
    d = np.array([share[n, i] - share[1, i] for i in bobs])
    m, h = d.mean(), T * d.std(ddof=1) / 12 ** .5
    p = np.mean([abs(np.dot(s, d)) >= abs(d.sum()) - 1e-12 for s in itertools.product((1, -1), repeat=12)])
    print(name, f"{m:+.2f} [{m - h:+.2f}, {m + h:+.2f}] dice {p:.3f}", "YES" if m - h > 0 else "NO")
