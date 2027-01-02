"""What takes the lesson away between the small room and the town? (docs/C3_room_to_town_v1.md; written before the first counted Bob.) PRACTICE BOBS ONLY, the wider brain, brains 66,000,384 to 395.
The rare room of keep_room.py, where the wider brain learned the plate, and then one difference of the town at a time. Every life: 100 breads (or 130,000 steps), 720 steps of other life after each of them.
  room      as it was: hungry (.5), beside the table and facing it, a go of 40 steps; between the breads empty houses
  full      only: nearly full (.1) when a go begins, as at most tables of the town
  anywhere  only: a go begins anywhere in the house, facing anywhere, and may last 100 steps
  life      only: between the breads he lives in the real town (720 steps of it go on where they stopped; he is 4 when it begins, moved by dice until then); the goes happen in copies of the town
  all       the three together
After 100 breads the same for all: HE HIMSELF, living on as before (he tries, he learns): 24 goes more, 720 steps of his rung's other life after each of them, in turn as in `room` (test "table") and as in `anywhere`, but hungry (test "far").
Beside, before these and at 40 breads: a still copy of him, 12 places (plate_room.ask), and at 100 the exam of the town (a still copy, a strange house, from anywhere, 100 steps, 20 tries).
  python ladder.py one RUNG I BREADS | run WORKERS | count"""
import copy
import json
import os
import sys
import time

os.environ.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")
sys.path[:0] = ["D:/cradle", "D:/mindlab", "D:/cradle/studies/C3"]
from concurrent.futures import ProcessPoolExecutor, as_completed  # noqa: E402

import keep_room as K  # noqa: E402
import life as L  # noqa: E402
import numpy as np  # noqa: E402
import plate_room as P  # noqa: E402
from wide_town import BIG  # noqa: E402

RUNGS, BOBS, OUT, MOST, YEARS = ("room", "full", "anywhere", "life", "all"), range(84, 96), P.OUT / "ladder", 130_000, 4


class Rung(K.Life):
    def __init__(self, rung, i):
        from portable.config import Config
        from portable.fast.engine import FastAgent
        super().__init__(i)
        self.rung, seed = rung, 66_000_300 + i
        self.him, self.twin = (FastAgent(Config(**BIG), np.random.default_rng(seed)) for _ in range(2))
        self.him.attach(self.b), self.twin.attach(self.b)
        self.twin.learning = False
        self.real, self.full, self.anywhere = rung in ("life", "all"), rung in ("full", "all"), rung in ("anywhere", "all")
        if self.real:
            dice = np.random.default_rng([seed, 5])
            for _ in range(YEARS * L.YEAR):
                self.b.step(int(dice.integers(12)))
            self.o, self.plates0 = self.b.obs(), self.b.me.count.get("plate", 0)

    def room(self):
        """Where a go or a question happens: in the town itself if he does not live there, else in a copy of it."""
        if not self.real:
            return self.b
        two = copy.copy(self.b)
        two.town, two.me = copy.deepcopy((self.b.town, self.b.me), {id(self.b.town.g): self.b.town.g})
        return two

    def go(self, test=""):
        """One go as on his rung; `table` and `far`: the same for every rung."""
        from portable.body import Obs
        full, anywhere = (False, test == "far") if test else (self.full, self.anywhere)
        b, hh = self.room(), self.hh
        h, c = self.sides[int(self.d.integers(len(self.sides)))]
        o = P.begin(b, hh, h, c, .1 if full else .5)
        me, first, beside, most = b.me, 0, 0, 100 if anywhere else P.GOES
        if anywhere:
            far = [e for e in h["inside"] if e not in h["by_table"]]
            me.c, me.face = far[int(self.d.integers(len(far)))], int(self.d.integers(4))
            o = b.obs()
        ate0 = me.count.get("ate_bread", 0)
        for k in range(most):
            beside = beside or (k + 1 if me.c in h["by_table"] else 0)
            a, held = self.him.act(o), me.load
            o2 = b.step(a)
            self.steps += 1
            if held is None and me.load == "bread":
                self.had += not test
                first = first or k + 1
            hh.plates = max(hh.plates, 1)
            ate = me.count.get("ate_bread", 0) > ate0
            o2 = Obs(o2.senses, o2.needs, ate or k + 1 == most)
            self.him.learn(o, a, o2)
            o = o2
            if o.done:
                break
        self.log.append([test, self.had, beside, first, k + 1, int(ate)])
        return ate

    def gap(self):
        if not self.real:
            return super().gap()
        from portable.body import Obs
        o = self.b.obs()
        for j in range(720):
            a = self.him.act(o)
            o2 = self.b.step(a)
            o2 = Obs(o2.senses, o2.needs, j == 719)
            self.him.learn(o, a, o2)
            self.steps += 1
            o = o2

    def ask(self, strange=False):
        q = dict(breads=self.had, steps=self.steps, **P.ask(self.him, self.twin, self.room(), self.hh, self.places))
        if strange:
            q["strange"] = L.sit("bob", self.him, self.twin, self.room(), True)
        self.asked.append(q)


def live(rung, i, breads=100):
    t0, x = time.time(), Rung(rung, i)
    todo = [40, breads] if breads > 40 else [breads]
    while todo:
        ate = x.go()
        over = x.steps >= MOST
        if ate:
            x.gap()
        if x.had >= todo[0] or over:
            if not ate:
                x.gap()
            todo = [] if over else todo[1:]
            x.ask(not todo)
    steps = x.steps
    for n in range(24):
        x.go("far" if n % 2 else "table")
        x.gap()
    own = x.b.me.count.get("plate", 0) - x.plates0 if x.real else 0
    return dict(rung=rung, i=i, goes=x.log, asked=x.asked, steps=steps, own_plates=own, sec=round(time.time() - t0, 1))


def share(r, test):
    """table: a plate within 10 steps of the start. far: a plate within the 100 steps."""
    return float(np.mean([1 <= g[3] <= (10 if test == "table" else 100) for g in r["goes"] if g[0] == test]))


def own(r, lo=80, hi=101):
    """His own goes while he lived: a plate within 10 steps from the first step beside the table."""
    return float(np.mean([g[2] > 0 and 1 <= g[3] - g[2] + 1 <= 10 for g in r["goes"] if not g[0] and lo <= g[1] < hi] or [0]))


def job(x):
    r = live(*x)
    OUT.mkdir(parents=True, exist_ok=True)
    json.dump(r, open(OUT / f"{x[0]}_{x[1]}.json", "w"), default=int)
    return x, r["sec"], r["asked"][-1]["breads"]


if __name__ == "__main__":
    if sys.argv[1] == "one":
        r = live(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
        json.dump(r, open(P.OUT / f"ladder_trial_{sys.argv[2]}_{sys.argv[3]}.json", "w"), default=int)
        print(r["rung"], "sec", r["sec"], "steps", r["steps"], "goes", len(r["goes"]), "breads", r["asked"][-1]["breads"], "| table", share(r, "table"), "far", share(r, "far"), "own from 80", round(own(r), 2), "| asked", [(q["breads"], round(q["takes"], 2)) for q in r["asked"]], "| strange", sum(v is not None for v in r["asked"][-1]["strange"]), "of 20 | own plates in the town", r["own_plates"])
    if sys.argv[1] == "run":
        todo = [(a, i) for i in BOBS for a in RUNGS if not (OUT / f"{a}_{i}.json").exists()]
        with ProcessPoolExecutor(int(sys.argv[2])) as ex:
            for f in as_completed([ex.submit(job, x) for x in todo]):
                print(time.strftime("%H:%M"), *f.result(), flush=True)
        print("ALL DONE", flush=True)
    if sys.argv[1] == "count":
        R = {(a, i): json.load(open(OUT / f"{a}_{i}.json")) for a in RUNGS for i in BOBS}
        T = {(a, q): np.array([share(R[a, i], q) for i in BOBS]) for a in RUNGS for q in ("table", "far")}
        for a in RUNGS:
            q = [R[a, i]["asked"][-1] for i in BOBS]
            print(f"{a:9s} table {T[a, 'table'].mean():.2f} |", *(f"{v:.2f}" for v in T[a, "table"]), f"| far {T[a, 'far'].mean():.2f} | own goes from bread 80 on {np.mean([own(R[a, i]) for i in BOBS]):.2f} | still copy {np.mean([x['takes'] for x in q]):.2f}, exam of the town {np.mean([[v is not None for v in x['strange']] for x in q]):.3f}",
                  "| breads", min(x["breads"] for x in q), f"| steps {np.mean([R[a, i]['steps'] for i in BOBS]):.0f} | goes until then {np.mean([sum(not g[0] for g in R[a, i]['goes']) for i in BOBS]):.0f} | own plates in the town {np.mean([R[a, i]['own_plates'] for i in BOBS]):.0f}")
        for n, a in enumerate(RUNGS[1:], 1):
            print(f"D{n}", "YES" if K.line(f"table: room - {a}", T["room", "table"] - T[a, "table"]) else "NO")
        print("beside:")
        for a in RUNGS[1:]:
            K.line(f"far: room - {a}", T["room", "far"] - T[a, "far"])
        K.line("table: what all take beyond the three one by one", sum(T[a, "table"] for a in ("full", "anywhere", "life")) - 2 * T["room", "table"] - T["all", "table"])
