"""Does the life of the town take away a lesson that he already has? (docs/C3_town_after_the_lesson_v1.md; written before the first counted Bob.) PRACTICE BOBS ONLY, the wider brain, brains 66,000,412 to 423.
Each Bob first lives in the small room, rung `room` of ladder.py, up to 100 breads (or 130,000 steps). The same life is run twice up to there, and then:
  stay    the 720 steps after each bread go on in the empty houses, as before
  moved   the 720 steps are lived in the town, as on the rung `life`
The goes are the same for both, in the empty houses where he learned it. 60 rounds: 720 steps of his other life, one go that is counted ("test"), then goes until he has eaten one bread in this round, at most 12 ("more"). He learns all the time.
  python town_after.py one ARM I BREADS ROUNDS | run WORKERS | count"""
import json
import sys
import time

sys.path[:0] = ["D:/cradle/studies/C3"]
from concurrent.futures import ProcessPoolExecutor, as_completed

import ladder as R  # sets the threads and the paths
import keep_room as K
import numpy as np
import plate_room as P

ARMS, BOBS, OUT, MORE = ("stay", "moved"), range(112, 124), P.OUT / "town_after", 12


def live(arm, i, breads=100, rounds=60):
    t0, x = time.time(), R.Rung("room", i)
    while x.had < breads and x.steps < R.MOST:
        if x.go():
            x.gap()
    steps, had, marks, town = x.steps, x.had, [], None
    if arm == "moved":
        town = R.Rung("life", i)
        town.him = x.him  # he himself; he stays attached to his own body's part of the brain, both bodies sense and act alike
    for _ in range(rounds):
        (town or x).gap()
        ate, n = x.go("test"), 0
        while not ate and n < MORE:
            ate, n = x.go("more"), n + 1
        marks.append([int(ate), n])
    return dict(arm=arm, i=i, goes=x.log, marks=marks, breads=had, steps=steps, own_plates=town.b.me.count.get("plate", 0) - town.plates0 if town else 0, sec=round(time.time() - t0, 1))


def tests(r):
    """The counted go of every round: had he the plate within 10 steps?"""
    return np.array([1 <= g[3] <= 10 for g in r["goes"] if g[0] == "test"], float)


def job(a):
    r = live(*a)
    OUT.mkdir(parents=True, exist_ok=True)
    json.dump(r, open(OUT / f"{a[0]}_{a[1]}.json", "w"), default=int)
    return a, r["sec"], r["breads"]


if __name__ == "__main__":
    if sys.argv[1] == "one":
        r = live(sys.argv[2], *map(int, sys.argv[3:6]))
        print(r["arm"], "sec", r["sec"], "steps", r["steps"], "breads", r["breads"], "| test", tests(r).mean(), "| ate, goes more", r["marks"], "| own plates in the town", r["own_plates"], "| the last goes before", [g[1:] for g in r["goes"] if not g[0]][-3:])
    if sys.argv[1] == "run":
        todo = [(a, i) for i in BOBS for a in ARMS if not (OUT / f"{a}_{i}.json").exists()]
        with ProcessPoolExecutor(int(sys.argv[2])) as ex:
            for f in as_completed([ex.submit(job, x) for x in todo]):
                print(time.strftime("%H:%M"), *f.result(), flush=True)
        print("ALL DONE", flush=True)
    if sys.argv[1] == "count":
        D = {(a, i): json.load(open(OUT / f"{a}_{i}.json")) for a in ARMS for i in BOBS}
        for i in BOBS:  # the same life up to the change
            s, m = ([g for g in D[a, i]["goes"] if not g[0]] for a in ARMS)
            assert s == m, i
        T = {a: np.array([tests(D[a, i]) for i in BOBS]) for a in ARMS}
        for a in ARMS:
            m = np.array([D[a, i]["marks"] for i in BOBS], float)
            print(f"{a:5s} by 10 rounds", *(f"{T[a][:, k:k + 10].mean():.2f}" for k in range(0, 60, 10)), "| last 20, each Bob", *(f"{v:.2f}" for v in T[a][:, 40:].mean(1)),
                  f"| rounds with a bread {m[:, :, 0].mean():.2f} | goes more {m[:, :, 1].mean():.1f} | breads before {min(D[a, i]['breads'] for i in BOBS)} | own plates in the town {np.mean([D[a, i]['own_plates'] for i in BOBS]):.1f}")
        before = np.array([np.mean([1 <= b[3] <= 10 for a, b in zip(g, g[1:]) if a[5] and b[1] - b[5] >= 80]) for g in ([g for g in D["stay", i]["goes"] if not g[0]] for i in BOBS)])
        print(f"before the change, first go after the other life, from bread 80 on: {before.mean():.2f}")
        late, fall = {a: T[a][:, 40:].mean(1) for a in ARMS}, {a: T[a][:, :10].mean(1) - T[a][:, 40:].mean(1) for a in ARMS}
        for n, v in (("G1 last 20 rounds: stay - moved", late["stay"] - late["moved"]), ("G2 first 10 - last 20: moved - stay", fall["moved"] - fall["stay"])):
            K.line(n, v)
        print("beside:")
        K.line("first 10 rounds: stay - moved", T["stay"][:, :10].mean(1) - T["moved"][:, :10].mean(1))
