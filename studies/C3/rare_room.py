"""Can a memory with a brain for each situation learn what comes rarely? (docs/C3_rare_room_v1.md; written before the first Bob.) PRACTICE BOBS ONLY, brains 66,000,336 to 347, never counted.
The room `rare` of keep_room.py: hungry in front of a laid table until he has eaten, then 720 steps of life in houses with an empty table, until 100 breads (or 130,000 steps). The learners are those of the fair test
(D:/mindlab/portable/studies/fair_memory/fair.py), unchanged; nobody tells them which room they are in, except told.
  today   today's Bob     more   the same, relives three times as much     copies   goes back to old copies of himself     bank   v27, a brain for each situation     shared   v27, one shared part, a small part for each
  told    two of today's Bob in one body: one lives only in front of the laid tables, the other only in the empty houses, and somebody tells which (asked for by the council: what separate brains could do if they noticed)
  python rare_room.py one WHO I BREADS | run WORKERS | count"""
import json, os, sys, time
os.environ.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")
sys.path[:0] = ["D:/cradle/studies/C3"]
from concurrent.futures import ProcessPoolExecutor, as_completed
import keep_room as K
import plate_room as P
import numpy as np
sys.path[:0] = ["D:/mindlab/portable/studies/fair_memory"]
import fair as F

WHO, BOBS, OUT = {"today": "today", "more": "today_more", "copies": "copies", "bank": "bank", "shared": "shared", "told": None}, range(36, 48), P.OUT / "rare"


class Quiet:
    """The learners of the fair test behind keep_room's two calls."""

    def __init__(self, x):
        self.x = x

    def act(self, o):
        return self.x.act(o, phase_char="H")

    def learn(self, o, a, o2):
        return self.x.learn(o, a, o2, phase_char="H")


class Told:
    def __init__(self, b, seed):
        from portable.config import Config
        from portable.fast.engine import FastAgent
        self.bank, self.promotions, self.now = [FastAgent(Config(), np.random.default_rng([seed, 1])) for _ in range(2)], [], 0
        [g.attach(b) for g in self.bank]

    def act(self, o):
        return self.bank[self.now].act(o)

    def learn(self, o, a, o2):
        return self.bank[self.now].learn(o, a, o2)


def live(who, i, breads=100):
    t0, x = time.time(), K.Life(i)
    him = Told(x.b, 66_000_300 + i) if who == "told" else F.make_bob(WHO[who], x.b, 66_000_300 + i)
    x.him = him if who == "told" else Quiet(him)
    while x.had < breads and x.steps < 130_000:
        him.now = 0
        if x.go("rare"):
            him.now = 1
            x.gap()
    return dict(who=who, i=i, goes=x.log, steps=x.steps, brains=len(him.bank), kept_at=[str(k) for k in him.promotions], sec=round(time.time() - t0, 1))


def job(x):
    r = live(*x)
    OUT.mkdir(parents=True, exist_ok=True)
    json.dump(r, open(OUT / f"{x[0]}_{x[1]}.json", "w"))
    return x, r["sec"], r["brains"], r["goes"][-1][1]


if __name__ == "__main__":
    if sys.argv[1] == "one":
        r = live(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
        print(r["who"], "sec", r["sec"], "steps", r["steps"], "brains", r["brains"], "breads", r["goes"][-1][1], "goes within 10:", np.mean([1 <= g[2] <= 10 for g in r["goes"]]).round(2))
    if sys.argv[1] == "run":
        todo = [(a, i) for i in BOBS for a in WHO if not (OUT / f"{a}_{i}.json").exists()]
        with ProcessPoolExecutor(int(sys.argv[2])) as ex:
            for f in as_completed([ex.submit(job, x) for x in todo]):
                print(time.strftime("%H:%M"), *f.result(), flush=True)
        print("ALL DONE", flush=True)
    if sys.argv[1] == "count":
        R = {(a, i): json.load(open(OUT / f"{a}_{i}.json")) for a in WHO for i in BOBS}
        share = lambda r: float(np.mean([1 <= g[2] <= 10 for g in r["goes"] if g[1] >= 80] or [0]))  # noqa: E731
        T = {a: np.array([share(R[a, i]) for i in BOBS]) for a in WHO}
        for a in WHO:
            print(f"{a:7s} own goes from bread 80 on {T[a].mean():.2f} |", *(f"{v:.2f}" for v in T[a]), "| brains", [R[a, i]["brains"] for i in BOBS], "| breads", min(R[a, i]["goes"][-1][1] for i in BOBS))
        print("R0", "YES" if K.line("told - today", T["told"] - T["today"]) else "NO")
        print("R1", "YES" if all([K.line("bank - today", T["bank"] - T["today"]), K.line("bank - more", T["bank"] - T["more"])]) else "NO")
        print("R2", "YES" if all([K.line("shared - today", T["shared"] - T["today"]), K.line("shared - more", T["shared"] - T["more"])]) else "NO")
        print("R3", "YES" if K.line("more - today", T["more"] - T["today"]) else "NO")
        print("told beside:"); K.line("copies - today", T["copies"] - T["today"])
