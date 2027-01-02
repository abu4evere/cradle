"""Is the lesson there right after a bread, and gone after the life of the town? (docs/C3_right_after_a_bread_v1.md; written before the first counted Bob.) PRACTICE BOBS ONLY, the wider brain, brains 66,000,399 to 410.
Each Bob lives on two rungs of ladder.py, `room` and `life`, up to 100 breads (or 130,000 steps), exactly as there. Then he himself lives on, trying and learning, for 16 rounds:
  1. 720 steps of his rung's other life   2. "later": one go, hungry, beside the table   3. "more": such goes until he has eaten one bread in this round, at most 12   4. "now": one go at once
  python after_bread.py one RUNG I BREADS ROUNDS | run WORKERS | count"""
import json
import sys
import time

sys.path[:0] = ["D:/cradle/studies/C3"]
from concurrent.futures import ProcessPoolExecutor, as_completed

import ladder as R  # sets the threads and the paths
import keep_room as K
import numpy as np
import plate_room as P

RUNGS, BOBS, OUT, MORE = ("room", "life"), range(99, 111), P.OUT / "after_bread", 12


def live(rung, i, breads=100, rounds=16):
    t0, x = time.time(), R.Rung(rung, i)
    while x.had < breads and x.steps < R.MOST:
        if x.go():
            x.gap()
    steps, had, marks = x.steps, x.had, []
    for _ in range(rounds):
        x.gap()
        ate, n = x.go("later"), 0
        while not ate and n < MORE:
            ate, n = x.go("more"), n + 1
        x.go("now")
        marks.append([int(ate), n])
    return dict(rung=rung, i=i, goes=x.log, marks=marks, breads=had, steps=steps, sec=round(time.time() - t0, 1))


def share(r, test):
    """Of his goes of this kind, how many had the plate within 10 steps."""
    return float(np.mean([1 <= g[3] <= 10 for g in r["goes"] if g[0] == test]))


def job(a):
    r = live(*a)
    OUT.mkdir(parents=True, exist_ok=True)
    json.dump(r, open(OUT / f"{a[0]}_{a[1]}.json", "w"), default=int)
    return a, r["sec"], r["breads"]


if __name__ == "__main__":
    if sys.argv[1] == "one":
        r = live(sys.argv[2], *map(int, sys.argv[3:6]))
        print(r["rung"], "sec", r["sec"], "steps", r["steps"], "breads", r["breads"], "| later", share(r, "later"), "now", share(r, "now"), "| ate, goes more", r["marks"])
    if sys.argv[1] == "run":
        todo = [(a, i) for i in BOBS for a in RUNGS if not (OUT / f"{a}_{i}.json").exists()]
        with ProcessPoolExecutor(int(sys.argv[2])) as ex:
            for f in as_completed([ex.submit(job, x) for x in todo]):
                print(time.strftime("%H:%M"), *f.result(), flush=True)
        print("ALL DONE", flush=True)
    if sys.argv[1] == "count":
        D = {(a, i): json.load(open(OUT / f"{a}_{i}.json")) for a in RUNGS for i in BOBS}
        S = {(a, q): np.array([share(D[a, i], q) for i in BOBS]) for a in RUNGS for q in ("later", "now")}
        for a in RUNGS:
            m = [k for i in BOBS for k in D[a, i]["marks"]]
            print(f"{a:5s} later {S[a, 'later'].mean():.2f} |", *(f"{v:.2f}" for v in S[a, "later"]), f"| now {S[a, 'now'].mean():.2f} |", *(f"{v:.2f}" for v in S[a, "now"]),
                  f"| rounds with a bread {np.mean([k[0] for k in m]):.2f} | goes more {np.mean([k[1] for k in m]):.1f} | breads before", min(D[a, i]["breads"] for i in BOBS))
        lost = {a: S[a, "now"] - S[a, "later"] for a in RUNGS}
        for n, v in (("E1 life: now - later", lost["life"]), ("E2 (now - later) in life - the same in room", lost["life"] - lost["room"]), ("E3 now: room - life", S["room", "now"] - S["life", "now"])):
            K.line(n, v)
        print("beside:")
        K.line("room: now - later", lost["room"])
        K.line("later: room - life", S["room", "later"] - S["life", "later"])
