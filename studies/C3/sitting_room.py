"""The same plates and the same other life, only arranged differently: one by one, or in sittings? (docs/C3_sitting_room_v1.md; written before the first Bob.) PRACTICE BOBS ONLY, brains 66,000,348 to 359, never counted.
Goes, houses and gaps of keep_room.py, today's Bob, nothing in him changed. 100 breads and 100 gaps of 720 steps in every arm: n gaps, then a
sitting of n breads, and so on; so every arm ends with a plate. Then for all alike 20 gaps more (longer than his store reaches back), the questions to a still copy, and 20 goes close together. Each arm is a life of its own.
  python sitting_room.py one N I | run WORKERS | count"""
import json, os, sys, time
os.environ.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")
sys.path[:0] = ["D:/cradle/studies/C3"]
from concurrent.futures import ProcessPoolExecutor, as_completed
import keep_room as K
import plate_room as P
import numpy as np

SITTINGS, BOBS, OUT = (1, 5, 10, 20), range(48, 60), P.OUT / "sitting"


def live(n, i, breads=100, wait=20):
    t0, x = time.time(), K.Life(i)
    while x.had < breads:
        k = min(n, breads - x.had)
        for _ in range(k):
            x.gap()
        want = x.had + k
        while x.had < want:
            x.go("lesson")
    lessons = x.steps
    for _ in range(wait):
        x.gap()
    x.ask("after the wait")
    for _ in range(20):
        x.go("after")
    return dict(n=n, i=i, goes=x.log, asked=x.asked, lessons=lessons, steps=x.steps, sec=round(time.time() - t0, 1))


def job(x):
    r = live(*x)
    OUT.mkdir(parents=True, exist_ok=True)
    json.dump(r, open(OUT / f"{x[0]}_{x[1]}.json", "w"))
    return x, r["sec"], r["steps"]


if __name__ == "__main__":
    if sys.argv[1] == "one":
        r = live(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 100)
        print("sitting", r["n"], "goes", len(r["goes"]), "lesson steps", r["lessons"], "all", r["steps"], "after:", np.mean([1 <= g[2] <= 10 for g in r["goes"] if g[0] == "after"]).round(2), r["sec"], "sec")
    if sys.argv[1] == "run":
        todo = [(n, i) for i in BOBS for n in SITTINGS if not (OUT / f"{n}_{i}.json").exists()]
        with ProcessPoolExecutor(int(sys.argv[2])) as ex:
            for f in as_completed([ex.submit(job, x) for x in todo]):
                print(time.strftime("%H:%M"), *f.result(), flush=True)
        print("ALL DONE", flush=True)
    if sys.argv[1] == "count":
        R = {(n, i): json.load(open(OUT / f"{n}_{i}.json")) for n in SITTINGS for i in BOBS}
        q = lambda r, k: float(np.mean([1 <= g[2] <= 10 for g in [g for g in r["goes"] if g[0] == "after"][:k]]))  # noqa: E731
        T = {n: np.array([q(R[n, i], 20) for i in BOBS]) for n in SITTINGS}
        for n in SITTINGS:
            print(f"sittings of {n:2d}: {T[n].mean():.2f} |", *(f"{v:.2f}" for v in T[n]), f"| first 5: {np.mean([q(R[n, i], 5) for i in BOBS]):.2f} | still copy {np.mean([R[n, i]['asked'][0]['takes'] for i in BOBS]):.2f} | steps {np.mean([R[n, i]['steps'] for i in BOBS]):.0f}")
        new = np.mean([np.mean([1 <= g[2] <= 10 for g in R[n, i]["goes"][:20]]) for n in (20,) for i in BOBS])
        print(f"first 20 goes of a life (sittings of 20): {new:.2f}")
        for k, n in ((1, 20), (2, 10), (3, 5)):
            print(f"S{k}", "YES" if K.line(f"sittings of {n} - one by one", T[n] - T[1]) else "NO")
