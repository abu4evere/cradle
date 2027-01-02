"""Can an old Bob still learn? (docs/C3_young_or_old_v1.md; written before the first counted Bob.) PRACTICE BOBS ONLY, the wider brain, brains 66,000,438 to 449.
Before: his days, with no go at a table.
  young   none
  quiet   122 stretches of 720 steps in the empty houses
  town    92 stretches in the empty houses, then 30 in the town (as `first` in gone.py, but without goes)
Then for all the same 30 rounds: 720 steps in the empty houses, one go that is counted, then goes until he has eaten one bread, at most 12 (as "back" in gone.py). He learns all the time.
Beside: a still copy is asked before the rounds and after them (gone.asked), and the size of the numbers in his brain, and of the steps in which they change, is written down; both change nothing in his life.
  python young.py one ARM I DAYS ROUNDS | run WORKERS | count"""
import json
import sys
import time

sys.path[:0] = ["D:/cradle/studies/C3"]
from concurrent.futures import ProcessPoolExecutor, as_completed

import gone as G  # sets the threads and the paths
import ladder as R
import keep_room as K
import numpy as np
import plate_room as P

ARMS, BOBS, OUT, DAYS, LAST = ("young", "quiet", "town"), range(138, 150), P.OUT / "young", 122, 30


def brain(him):
    """For each of his parts: how large its numbers are (root of the mean square), and how large the next step of each number would be, against the speed of learning (Adam: 1 = all steps the same way, 0 = they cancel)."""
    out = {}
    body = him._bundles[him._attached_id]
    for name, o in dict(gru=him.encoder._core_opt(), model=him.model.opt, value=him.value.opt, adapter=him.encoder._adapter_opt(body.adapter), head=body.head.opt).items():
        w = np.concatenate([np.ravel(x) for x in o.modules[0].params.values()])
        m, v = (np.concatenate([np.ravel(x) for x in d.values()]) for d in (o._m, o._v))
        out[name] = dict(size=float(np.sqrt((w ** 2).mean())), step=float((np.abs(m) / (np.sqrt(v) + 1e-8)).mean()))
    return out


def live(arm, i, days=DAYS, rounds=30, ask=True):
    t0, x = time.time(), R.Rung("room", i)
    far = 0 if arm == "young" else days if arm == "quiet" else days - min(LAST, days // 2)
    for _ in range(far):
        x.gap()
    own = 0
    if arm == "town":
        town = R.Rung("life", i)
        town.him = x.him  # he himself
        for _ in range(days - far):
            town.gap()
        own = town.b.me.count.get("plate", 0) - town.plates0
    still, numbers = {}, {"before": brain(x.him)}
    if ask:
        still["before"] = G.asked(x)
    marks = []
    for _ in range(rounds):
        x.gap()
        ate, n = x.go("back"), 0
        while not ate and n < G.MORE:
            ate, n = x.go("more"), n + 1
        marks.append([int(ate), n])
    numbers["after"] = brain(x.him)
    if ask:
        still["after"] = G.asked(x)
    return dict(arm=arm, i=i, goes=x.log, marks=marks, still=still, brain=numbers, steps=x.steps, own_plates=own, sec=round(time.time() - t0, 1))


def job(a):
    r = live(*a)
    OUT.mkdir(parents=True, exist_ok=True)
    json.dump(r, open(OUT / f"{a[0]}_{a[1]}.json", "w"), default=int)
    return a, r["sec"], sum(m[0] for m in r["marks"])


if __name__ == "__main__":
    if sys.argv[1] == "one":
        a = (sys.argv[2], *map(int, sys.argv[3:6]))
        r, quiet = live(*a), live(*a, ask=False)
        assert all(quiet[k] == r[k] for k in r if k not in ("sec", "still")), "asking changed his life"
        print("the same life without the questions;", r["arm"], "sec", r["sec"], "| back", G.tests(r, "back"), r["marks"], "| still", {k: round(q["takes"], 2) for k, q in r["still"].items()}, "| own plates in the town", r["own_plates"])
        for k, b in r["brain"].items():
            print(k, {n: (round(v["size"], 3), round(v["step"], 3)) for n, v in b.items()})
    if sys.argv[1] == "run":
        todo = [(a, i) for i in BOBS for a in ARMS if not (OUT / f"{a}_{i}.json").exists()]
        with ProcessPoolExecutor(int(sys.argv[2])) as ex:
            for f in as_completed([ex.submit(job, x) for x in todo]):
                print(time.strftime("%H:%M"), *f.result(), flush=True)
        print("ALL DONE", flush=True)
    if sys.argv[1] == "count":
        D = {(a, i): json.load(open(OUT / f"{a}_{i}.json")) for a in ARMS for i in BOBS}
        T = {a: np.array([G.tests(D[a, i], "back") for i in BOBS]) for a in ARMS}
        for a in ARMS:
            print(f"{a:5s} by 5 rounds", " ".join(f"{T[a][:, k:k + 5].mean():.2f}" for k in range(0, 30, 5)),
                  f"| a bread in {np.mean([[m[0] for m in D[a, i]['marks']] for i in BOBS]):.2f} of the rounds, goes more {np.mean([[m[1] for m in D[a, i]['marks']] for i in BOBS]):.1f}",
                  "| a still copy takes", *(f"{k} {np.mean([D[a, i]['still'][k]['takes'] for i in BOBS]):.2f}" for k in ("before", "after")), f"| own plates in the town {np.mean([D[a, i]['own_plates'] for i in BOBS]):.1f}")
        last = {a: T[a][:, 10:].mean(1) for a in ARMS}
        K.line("Y1 rounds 11 to 30: young - quiet", last["young"] - last["quiet"])
        K.line("Y2 rounds 11 to 30: quiet - town", last["quiet"] - last["town"])
        print("beside:")
        K.line("rounds 11 to 30: young - town", last["young"] - last["town"])
        for k in ("before", "after"):
            for a in ARMS:
                print(f"{a:5s} {k} the rounds, size of the numbers and of the steps:", {n: tuple(round(float(np.mean([D[a, i]['brain'][k][n][w] for i in BOBS])), 3) for w in ("size", "step")) for n in D[a, BOBS[0]]["brain"][k]})
