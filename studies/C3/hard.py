"""Does an old Bob stay a good learner if he learns less when nothing is new? (docs/C3_hardest_push_v1.md; written before the first counted life.) PRACTICE BOBS ONLY.
Each weight divides its push by the hardest it has felt in its life, and no longer by the recent ones only (AMSGrad). Nothing else is changed, and his store is left alone.
  today   Bob as he is
  hard    the change, from birth
  slow    Bob as he is, but all his learning is slower all his life, so that he moves about as much in the quiet days as `hard` does: is it only the slowness?
  python hard.py one KIND I DAYS ROUNDS | same I DAYS | trial I | run WORKERS | count"""
import ctypes as C
import json
import sys
import time
from pathlib import Path

sys.path[:0] = ["D:/cradle/studies/C3"]
from concurrent.futures import ProcessPoolExecutor, as_completed

import young as Y
import gone as G
import keep_room as K
import ladder as R
import numpy as np
from portable.fast import engine as E

HERE = Path(__file__).resolve().parent
E.LIB, E._lib = HERE / "engine_hard" / "libpbrain.dll", None
KINDS, BOBS, OUT, RATE = ("today", "hard", "slow"), range(151, 175), Y.OUT / "hard", HERE / "hard_rate.json"


def born(kind, i, rate=None):
    """A newborn of this kind in the small room with the empty houses."""
    L = E.lib()
    L.pb_hard.restype, L.pb_hard.argtypes = None, [C.c_double]
    L.pb_rates.restype, L.pb_rates.argtypes = C.c_int, [C.c_void_p, C.c_double, C.c_double, C.c_double]
    L.pb_hard(1.0 if kind == "hard" else 0.0)  # for the whole process: one life at a time
    x = R.Rung("room", i)
    if kind == "slow":
        r = rate or json.load(open(RATE))["rates"]
        assert L.pb_rates(x.him._c, r["gru"], r["model"], r["value"]) == 1
    return x


def live(kind, i, days=Y.DAYS, rounds=30, rate=None):
    t0, x = time.time(), born(kind, i, rate)
    for _ in range(days):
        x.gap()
    still, numbers, marks = {"before": G.asked(x)}, {"before": Y.brain(x.him)}, []
    for _ in range(rounds):
        x.gap()
        ate, n = x.go("back"), 0
        while not ate and n < G.MORE:
            ate, n = x.go("more"), n + 1
        marks.append([int(ate), n])
    still["after"], numbers["after"] = G.asked(x), Y.brain(x.him)
    return dict(kind=kind, i=i, goes=x.log, marks=marks, still=still, brain=numbers, steps=x.steps, sec=round(time.time() - t0, 1))


def job(a):
    r = live(*a)
    OUT.mkdir(parents=True, exist_ok=True)
    json.dump(r, open(OUT / f"{a[0]}_{a[1]}.json", "w"), default=int)
    return a, r["sec"], sum(m[0] for m in r["marks"])


def moves(kind, i, days=Y.DAYS, every=97):
    """How far his numbers move in one step of his quiet days, by part; and how wrong his picture of the next moment is. Only trial Bobs."""
    x = born(kind, i)
    him, learn, n, got = x.him, x.him.learn, [0], {}
    parts = dict(gru=him.encoder._core_opt(), model=him.model.opt, value=him.value.opt)
    err, far = [], []

    def watched(*a):
        n[0] += 1
        look = n[0] % every == 0
        if look:  # his recurrent core learns once in a window of steps, and not inside learn()
            far[:] = [n[0] + him.cfg.bptt, [w.copy() for w in parts["gru"].modules[0].params.values()]]
        elif far and n[0] == far[0]:
            got.setdefault("gru", []).append(float(np.sqrt(sum(((w - q) ** 2).sum() for w, q in zip(parts["gru"].modules[0].params.values(), far[1])))))
        old = {k: [w.copy() for w in o.modules[0].params.values()] for k, o in parts.items()} if look else None
        r = learn(*a)
        err.append(him.last_err_m)
        if look:
            for k, o in list(parts.items())[1:]:
                got.setdefault(k, []).append(float(np.sqrt(sum(((w - q) ** 2).sum() for w, q in zip(o.modules[0].params.values(), old[k])))))
        return r
    him.learn = watched
    for _ in range(days):
        x.gap()
    fifth = lambda v: [float(np.mean(q)) for q in np.array_split(np.array(v), 5)]
    return dict(kind=kind, i=i, steps=n[0], moved={k: fifth(v) for k, v in got.items()}, wrong=fifth(err), size=Y.brain(him))


if __name__ == "__main__":
    if sys.argv[1] == "one":
        r = live(sys.argv[2], *map(int, sys.argv[3:6]), rate=dict(gru=.76, model=.55, value=.05))
        print(r["kind"], "sec", r["sec"], "| back", G.tests(r, "back"), r["marks"], "| still", {k: round(q["takes"], 2) for k, q in r["still"].items()})
    if sys.argv[1] == "same":  # strength 0 is the Bob of today, number for number
        i, days = map(int, sys.argv[2:4])
        mine = live("today", i, days, 3)
        E.LIB, E._lib = Path(E.__file__).parent / "libpbrain.dll", None
        x = R.Rung("room", i)
        for _ in range(days):
            x.gap()
        print("strength 0 is the same brain as today, number for number:", Y.brain(x.him) == mine["brain"]["before"])
    if sys.argv[1] == "trial":
        for kind in (sys.argv[4:] or ("today", "hard")):
            r = moves(kind, int(sys.argv[2]), *(int(a) for a in sys.argv[3:4]))
            json.dump(r, open(HERE / f"hard_trial_{kind}_{sys.argv[2]}.json", "w"))
            print(kind, "steps", r["steps"], "| moved in a step, by fifths of the days", {k: [round(q, 4) for q in v] for k, v in r["moved"].items()}, "| wrong", [round(q, 5) for q in r["wrong"]], "| sizes", {k: round(v["size"], 3) for k, v in r["size"].items()}, flush=True)
    if sys.argv[1] == "rate":  # the speeds of `slow`: for each part, how much less `hard` moves in all the quiet days (the geometric middle of the two trial Bobs)
        M = {(k, i): json.load(open(HERE / f"hard_trial_{k}_{i}.json"))["moved"] for k in ("today", "hard") for i in (150, 175)}
        rates = {p: round(float(np.sqrt(np.prod([np.mean(M["hard", i][p]) / np.mean(M["today", i][p]) for i in (150, 175)]))), 3) for p in ("gru", "model", "value")}
        json.dump(dict(rates=rates), open(RATE, "w"))
        print("speeds of `slow`", rates)
    if sys.argv[1] == "run":
        todo = [(k, i) for i in BOBS for k in KINDS if not (OUT / f"{k}_{i}.json").exists()]
        with ProcessPoolExecutor(int(sys.argv[2])) as ex:
            for f in as_completed([ex.submit(job, a) for a in todo]):
                print(time.strftime("%H:%M"), *f.result(), flush=True)
        print("ALL DONE", flush=True)
    if sys.argv[1] == "count":
        D = {(k, i): json.load(open(OUT / f"{k}_{i}.json")) for k in KINDS for i in BOBS}
        T = {k: np.array([G.tests(D[k, i], "back") for i in BOBS]) for k in KINDS}
        for k in KINDS:
            print(f"{k:5s} by 5 rounds", " ".join(f"{T[k][:, q:q + 5].mean():.2f}" for q in range(0, 30, 5)), f"| rounds 11 to 30 {T[k][:, 10:].mean():.3f} | a bread in {np.mean([[m[0] for m in D[k, i]['marks']] for i in BOBS]):.2f} of the rounds",
                  "| a still copy takes", *(f"{w} {np.mean([D[k, i]['still'][w]['takes'] for i in BOBS]):.2f}" for w in ("before", "after")), "| value size", *(f"{np.mean([D[k, i]['brain'][w]['value']['size'] for i in BOBS]):.2f}" for w in ("before", "after")))
        last = {k: T[k][:, 10:].mean(1) for k in KINDS}
        K.line("H1 rounds 11 to 30: hard - today", last["hard"] - last["today"])
        K.line("H2 rounds 11 to 30: hard - slow", last["hard"] - last["slow"])
        K.line("beside: slow - today", last["slow"] - last["today"])
