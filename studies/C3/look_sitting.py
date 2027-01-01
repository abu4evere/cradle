"""A look at the lives of sitting_room.py (no new life): does he learn within a sitting, and what is left at the start of the next one? A try = a go; taken = the bread within 10 steps.
A sitting ends with the n-th bread, so its very last go always has a bread: it is left out of the "last" goes."""
import json
import numpy as np
D = "D:/cradle/studies/C3/out_plate/sitting/"
for n in (20, 10, 5):
    F, E, S = [], [], []
    for i in range(48, 60):
        g = json.load(open(f"{D}{n}_{i}.json"))["goes"]
        t, had, s = [1 <= x[2] <= 10 for x in g if x[0] == "lesson"], [x[2] >= 1 for x in g if x[0] == "lesson"], []
        cur, c = [], 0
        for a, b in zip(t, had):
            cur.append(a); c += b
            if c == n:
                s.append(cur); cur, c = [], 0
        k = n // 2
        F.append([np.mean(x[:k]) for x in s]); E.append([np.mean(x[-k - 1:-1]) for x in s]); S.append(len(s))
    F, E = np.array(F), np.array(E)
    d, b, r = (E - F).mean(1), (F[:, 1:] - E[:, :-1]).mean(1), np.random.default_rng(3)
    iv = lambda x: np.percentile(x[r.integers(12, size=(20000, 12))].mean(1), (2.5, 97.5)).round(2)  # noqa: E731
    print("   over the 12 Bobs: gain within", d.mean().round(2), iv(d), "| lost before the next", b.mean().round(2), iv(b), "| last sitting's start minus the first's", (F[:, -1] - F[:, 0]).mean().round(2), iv(F[:, -1] - F[:, 0]))
    F, E = F.mean(0), E.mean(0)
    print(f"sittings of {n}: {S[0]} sittings; first {n // 2} goes of each {F.round(2)}; last {n // 2} goes of each {E.round(2)}; gain within {np.mean(E - F):+.2f}; next start minus last end {np.mean(F[1:] - E[:-1]):+.2f}")
