"""Is it the learning in the quiet days? (docs/C3_paused_days_v1.md; written before the first counted life.) PRACTICE BOBS ONLY.
  python paused.py one I DAYS ROUNDS | run WORKERS | count"""
import json
import sys
import time

sys.path[:0] = ["D:/cradle/studies/C3"]
from concurrent.futures import ProcessPoolExecutor, as_completed

import young as Y
import gone as G
import keep_room as K
import ladder as R
import numpy as np


def still_gap(x):
    """One stretch as Rung.gap in the empty houses, but he learns nothing and keeps nothing."""
    from portable.body import Obs
    o = x.b.obs()
    for j in range(720):
        o2 = x.b.step(x.him.act(o))
        x.steps += 1
        o = Obs(o2.senses, o2.needs, j == 719)


def live(i, days=Y.DAYS, rounds=30):
    t0, x = time.time(), R.Rung("room", i)
    before = [w.copy() for w in weights(x.him)]
    x.him.learning = False
    for _ in range(days):
        still_gap(x)
    assert all((a == b).all() for a, b in zip(before, weights(x.him))), "he learned in the paused days"
    x.him.learning = True
    still, numbers, marks = {"before": G.asked(x)}, {"before": Y.brain(x.him)}, []
    for _ in range(rounds):
        x.gap()
        ate, n = x.go("back"), 0
        while not ate and n < G.MORE:
            ate, n = x.go("more"), n + 1
        marks.append([int(ate), n])
    still["after"], numbers["after"] = G.asked(x), Y.brain(x.him)
    return dict(arm="paused", i=i, goes=x.log, marks=marks, still=still, brain=numbers, steps=x.steps, own_plates=0, sec=round(time.time() - t0, 1))


def weights(him):
    b = him._bundles[him._attached_id]
    return [w for o in (him.encoder._core_opt(), him.model.opt, him.value.opt, him.encoder._adapter_opt(b.adapter), b.head.opt) for w in o.modules[0].params.values()]


def job(i):
    r = live(i)
    json.dump(r, open(Y.OUT / f"paused_{i}.json", "w"), default=int)
    return i, r["sec"], sum(m[0] for m in r["marks"])


if __name__ == "__main__":
    if sys.argv[1] == "one":
        r = live(*map(int, sys.argv[2:5]))
        print("sec", r["sec"], "| back", G.tests(r, "back"), r["marks"], "| still", {k: round(q["takes"], 2) for k, q in r["still"].items()}, r["steps"])
    if sys.argv[1] == "run":
        with ProcessPoolExecutor(int(sys.argv[2])) as ex:
            for f in as_completed([ex.submit(job, i) for i in Y.BOBS if not (Y.OUT / f"paused_{i}.json").exists()]):
                print(time.strftime("%H:%M"), *f.result(), flush=True)
        print("ALL DONE", flush=True)
    if sys.argv[1] == "count":
        arms = ("young", "paused", "quiet")
        D = {(a, i): json.load(open(Y.OUT / f"{a}_{i}.json")) for a in arms for i in Y.BOBS}
        T = {a: np.array([G.tests(D[a, i], "back") for i in Y.BOBS]) for a in arms}
        for a in arms:
            print(f"{a:6s} by 5 rounds", " ".join(f"{T[a][:, k:k + 5].mean():.2f}" for k in range(0, 30, 5)), f"| a bread in {np.mean([[m[0] for m in D[a, i]['marks']] for i in Y.BOBS]):.2f} of the rounds",
                  "| a still copy takes", *(f"{k} {np.mean([D[a, i]['still'][k]['takes'] for i in Y.BOBS]):.2f}" for k in ("before", "after")))
        last = {a: T[a][:, 10:].mean(1) for a in arms}
        K.line("Z1 rounds 11 to 30: paused - quiet", last["paused"] - last["quiet"])
        print("beside:")
        K.line("rounds 11 to 30: young - paused", last["young"] - last["paused"])
