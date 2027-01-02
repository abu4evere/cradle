"""Is it his store that makes an old Bob a worse learner? (docs/C3_empty_store_v1.md; written before the first counted life.) PRACTICE BOBS ONLY. A cut to find out, never a cure.
  python cut.py one I DAYS ROUNDS | run WORKERS | count"""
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

E.LIB, E._lib = Path(__file__).resolve().parent / "engine_cut" / "libpbrain.dll", None  # the same engine with one function more: pb_forget


def forget(him):
    import ctypes as C
    f = him._L.pb_forget
    f.restype, f.argtypes = None, [C.c_void_p]
    assert him.memory()[2].sum() > 0
    f(him._c)
    assert him.memory()[2].sum() == 0


def live(i, days=Y.DAYS, rounds=30, cut=True):
    t0, x = time.time(), R.Rung("room", i)
    for _ in range(days):
        x.gap()
    still, numbers, marks = {}, {"before": Y.brain(x.him)}, []
    born = len(x.him.memory()[2])
    if cut:
        forget(x.him)
    assert Y.brain(x.him) == numbers["before"], "the cut touched his numbers"
    still["before"] = G.asked(x)
    for _ in range(rounds):
        x.gap()
        ate, n = x.go("back"), 0
        while not ate and n < G.MORE:
            ate, n = x.go("more"), n + 1
        marks.append([int(ate), n])
    kept = x.him.memory()[2]
    still["after"], numbers["after"] = G.asked(x), Y.brain(x.him)
    return dict(arm="cut" if cut else "quiet", i=i, goes=x.log, marks=marks, still=still, brain=numbers, steps=x.steps, own_plates=0, old_share=float(kept[:born].sum() / kept.sum()), sec=round(time.time() - t0, 1))


def job(i):
    r = live(i)
    saved = json.load(open(Y.OUT / f"quiet_{i}.json"))
    assert json.loads(json.dumps(r["brain"]["before"])) == saved["brain"]["before"], "his days were not the same days as in `quiet`"
    json.dump(r, open(Y.OUT / f"cut_{i}.json", "w"), default=int)
    return i, r["sec"], sum(m[0] for m in r["marks"]), "the same days as quiet"


if __name__ == "__main__":
    if sys.argv[1] == "one":
        a = tuple(map(int, sys.argv[2:5]))
        for cut in (True, False):
            r = live(*a, cut=cut)
            print(r["arm"], "sec", r["sec"], "| back", G.tests(r, "back"), r["marks"], "| still", {k: round(q["takes"], 2) for k, q in r["still"].items()}, "| of his store from before the cut", round(r["old_share"], 2))
    if sys.argv[1] == "run":
        with ProcessPoolExecutor(int(sys.argv[2])) as ex:
            for f in as_completed([ex.submit(job, i) for i in Y.BOBS if not (Y.OUT / f"cut_{i}.json").exists()]):
                print(time.strftime("%H:%M"), *f.result(), flush=True)
        print("ALL DONE", flush=True)
    if sys.argv[1] == "count":
        arms = ("young", "cut", "quiet")
        D = {(a, i): json.load(open(Y.OUT / f"{a}_{i}.json")) for a in arms for i in Y.BOBS}
        T = {a: np.array([G.tests(D[a, i], "back") for i in Y.BOBS]) for a in arms}
        for a in arms:
            print(f"{a:5s} by 5 rounds", " ".join(f"{T[a][:, k:k + 5].mean():.2f}" for k in range(0, 30, 5)), f"| rounds 11 to 30 {T[a][:, 10:].mean():.3f} | a bread in {np.mean([[m[0] for m in D[a, i]['marks']] for i in Y.BOBS]):.2f} of the rounds",
                  "| a still copy takes", *(f"{k} {np.mean([D[a, i]['still'][k]['takes'] for i in Y.BOBS]):.2f}" for k in ("before", "after")))
        last = {a: T[a][:, 10:].mean(1) for a in arms}
        K.line("C1 rounds 11 to 30: cut - quiet", last["cut"] - last["quiet"])
        K.line("C2 rounds 11 to 30: young - cut", last["young"] - last["cut"])
