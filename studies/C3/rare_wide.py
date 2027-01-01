"""Does a wider brain learn what comes rarely? (docs/C3_rare_wide_v1.md; written before the first Bob.) PRACTICE BOBS ONLY, brains 66,000,360 to 383, never counted in any paper.
The rare room of rare_room.py, unchanged; two Bobs: today, and wide (every layer twice as wide, nothing else: D:/mindlab/portable/studies/fair_memory/wide.py).
  python rare_wide.py one WHO I BREADS | run WORKERS | count"""
import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

sys.path[:0] = ["D:/cradle/studies/C3"]
import rare_room as Q  # noqa: E402
import keep_room as K  # noqa: E402
import numpy as np  # noqa: E402
import wide as W  # noqa: E402  sets fair.make_bob, which rare_room asks for its Bobs

assert Q.F.make_bob is W.make_bob
BOBS, ARMS, Q.OUT = range(60, 84), ("today", "wide"), Q.P.OUT / "rare_wide"
Q.WHO = {"today": "today", "wide": "wide"}

if __name__ == "__main__":
    if sys.argv[1] == "one":
        r = Q.live(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
        print(r["who"], "sec", r["sec"], "steps", r["steps"], "ms a step", round(1000 * r["sec"] / r["steps"], 1), "breads", r["goes"][-1][1], "goes", len(r["goes"]))
    if sys.argv[1] == "run":
        todo = [(a, i) for i in BOBS for a in ARMS if not (Q.OUT / f"{a}_{i}.json").exists()]
        with ProcessPoolExecutor(int(sys.argv[2])) as ex:
            for f in as_completed([ex.submit(Q.job, x) for x in todo]):
                print(time.strftime("%H:%M"), *f.result(), flush=True)
        print("ALL DONE", flush=True)
    if sys.argv[1] == "count":
        R = {(a, i): json.load(open(Q.OUT / f"{a}_{i}.json")) for a in ARMS for i in BOBS}
        share = lambda r, lo=80, hi=101: float(np.mean([1 <= g[2] <= 10 for g in r["goes"] if lo <= g[1] < hi] or [0]))  # noqa: E731
        T = {a: np.array([share(R[a, i]) for i in BOBS]) for a in ARMS}
        for a in ARMS:
            print(f"{a:6s} own goes from bread 80 on {T[a].mean():.2f} |", *(f"{v:.2f}" for v in T[a]), "| fewest breads", min(R[a, i]["goes"][-1][1] for i in BOBS))
        print("V1", "YES" if K.line("wide - today", T["wide"] - T["today"]) else "NO")
        for a in ARMS:
            print(f"{a:6s} by breads 0 to 100 in steps of 20:", *(f"{np.mean([share(R[a, i], b, b + 20) for i in BOBS]):.2f}" for b in range(0, 100, 20)))
        for a in ARMS:
            print(f"{a:6s} goes at laid tables in a life {np.mean([len(R[a, i]['goes']) for i in BOBS]):.0f}, steps spent there {np.mean([sum(g[3] for g in R[a, i]['goes']) for i in BOBS]):.0f}, all steps {np.mean([R[a, i]['steps'] for i in BOBS]):.0f}")
