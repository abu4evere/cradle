"""Is the lesson gone after the town, or only covered? (docs/C3_gone_or_covered_v1.md; written before the first counted Bob.) PRACTICE BOBS ONLY, the wider brain, brains 66,000,426 to 437.
  again   100 breads in the small room (rung `room` of ladder.py); then 30 rounds with the life of the town between, as `moved` in town_after.py; then 30 rounds back in the empty houses, as `stay`
  first   the same, only that before the town he lives 92 stretches of 720 steps in the empty houses with no goes between them: no plate, no bread from a table (the twelve Bobs of town_after.py had 92 such stretches in their 100 breads, on the average)
A round: 720 steps of his other life, one go that is counted ("town" or "back"), then goes until he has eaten one bread in this round, at most 12 ("more"). He learns all the time.
  python gone.py one ARM I BREADS ROUNDS | run WORKERS | count"""
import json
import sys
import time

sys.path[:0] = ["D:/cradle/studies/C3"]
from concurrent.futures import ProcessPoolExecutor, as_completed

import ladder as R  # sets the threads and the paths
import keep_room as K
import numpy as np
import plate_room as P

ARMS, BOBS, OUT, MORE = ("again", "first"), range(126, 138), P.OUT / "gone", 12


def live(arm, i, breads=100, rounds=30):
    t0, x, marks = time.time(), R.Rung("room", i), {"town": [], "back": []}
    if arm == "first":
        for _ in range(92 if breads == 100 else breads):
            x.gap()
    else:
        while x.had < breads and x.steps < R.MOST:
            if x.go():
                x.gap()
    steps, had = x.steps, x.had
    town = R.Rung("life", i)
    town.him = x.him  # he himself, as in town_after.py
    for name, where in (("town", town), ("back", x)):
        for _ in range(rounds):
            where.gap()
            ate, n = x.go(name), 0
            while not ate and n < MORE:
                ate, n = x.go("more"), n + 1
            marks[name].append([int(ate), n])
    return dict(arm=arm, i=i, goes=x.log, marks=marks, breads=had, steps=steps, own_plates=town.b.me.count.get("plate", 0) - town.plates0, sec=round(time.time() - t0, 1))


def tests(r, name):
    """The counted go of every round: had he the plate within 10 steps?"""
    return np.array([1 <= g[3] <= 10 for g in r["goes"] if g[0] == name], float)


def job(a):
    r = live(*a)
    OUT.mkdir(parents=True, exist_ok=True)
    json.dump(r, open(OUT / f"{a[0]}_{a[1]}.json", "w"), default=int)
    return a, r["sec"], r["breads"]


if __name__ == "__main__":
    if sys.argv[1] == "one":
        r = live(sys.argv[2], *map(int, sys.argv[3:6]))
        print(r["arm"], "sec", r["sec"], "steps before the town", r["steps"], "breads", r["breads"], "| town", tests(r, "town").mean(), "back", tests(r, "back").mean(), "| ate, goes more", r["marks"], "| own plates in the town", r["own_plates"])
    if sys.argv[1] == "run":
        todo = [(a, i) for i in BOBS for a in ARMS if not (OUT / f"{a}_{i}.json").exists()]
        with ProcessPoolExecutor(int(sys.argv[2])) as ex:
            for f in as_completed([ex.submit(job, x) for x in todo]):
                print(time.strftime("%H:%M"), *f.result(), flush=True)
        print("ALL DONE", flush=True)
    if sys.argv[1] == "count":
        D = {(a, i): json.load(open(OUT / f"{a}_{i}.json")) for a in ARMS for i in BOBS}
        T = {(a, n): np.array([tests(D[a, i], n) for i in BOBS]) for a in ARMS for n in ("town", "back")}
        for a in ARMS:
            print(f"{a:5s}", *(f"| {n} by 5 rounds " + " ".join(f"{T[a, n][:, k:k + 5].mean():.2f}" for k in range(0, 30, 5)) for n in ("town", "back")),
                  "| goes more, town and back", *(f"{np.mean([[m[1] for m in D[a, i]['marks'][n]] for i in BOBS]):.1f}" for n in ("town", "back")), f"| own plates in the town {np.mean([D[a, i]['own_plates'] for i in BOBS]):.1f} | breads before {min(D[a, i]['breads'] for i in BOBS)}")
        K.line("H1 back, rounds 1 to 10: again - first", T["again", "back"][:, :10].mean(1) - T["first", "back"][:, :10].mean(1))
        K.line("H2 again: back, rounds 1 to 5, minus the last 10 in the town", T["again", "back"][:, :5].mean(1) - T["again", "town"][:, 20:].mean(1))
        print("beside:")
        K.line("the last 10 in the town: again - first", T["again", "town"][:, 20:].mean(1) - T["first", "town"][:, 20:].mean(1))
        K.line("back, rounds 21 to 30: again - first", T["again", "back"][:, 20:].mean(1) - T["first", "back"][:, 20:].mean(1))
