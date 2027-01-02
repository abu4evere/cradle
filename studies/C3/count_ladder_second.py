"""The second count of the rungs, another way: from the list of goes alone, with another bootstrap. Written before the first counted Bob (docs/C3_room_to_town_v1.md)."""
import json

import numpy as np

D, K = "D:/cradle/studies/C3/out_plate/ladder/", ("room", "full", "anywhere", "life", "all")
T = {}
for k in K:
    for q, most in (("table", 10), ("far", 100)):
        v = []
        for bob in range(84, 96):
            goes = [g for g in json.load(open(f"{D}{k}_{bob}.json"))["goes"] if g[0] == q]
            assert len(goes) == 12
            v.append(sum(0 < g[3] <= most for g in goes) / 12)
        T[k, q] = np.array(v)
    print(f"{k:9s} table {T[k, 'table'].mean():.3f} far {T[k, 'far'].mean():.3f}")
r = np.random.default_rng(11)
for q in ("table", "far"):
    for k in K[1:]:
        d = T["room", q] - T[k, q]
        m = np.sort([r.choice(d, 12).mean() for _ in range(20000)])
        print(f"{q}: room - {k} {d.mean():+.3f} [{m[500]:+.3f}, {m[19499]:+.3f}]")
