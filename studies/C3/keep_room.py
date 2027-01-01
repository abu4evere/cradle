"""Does he never fix what comes rarely, or does he learn it and lose it in every gap? (docs/C3_keep_room_v1.md; written before the first Bob.) PRACTICE BOBS ONLY, brains 66,000,324 to 335, never counted.
The goes, the houses and the questions are those of plate_room.py; he is always hungry (.5) in front of the plates. A gap = 720 steps of life in houses with an empty table.
  close  100 breads close together; asked at once, after 1, 3 and 10 gaps; then the plates come back for 20 goes
  rare   a gap after every bread; at 10, 30 and 100 breads asked right after the bread and again after the gap
  python keep_room.py one ROOM I | run WORKERS | count"""
import json, sys, time
sys.path[:0] = ["D:/cradle/studies/C3"]
import plate_room as P
import numpy as np
from concurrent.futures import ProcessPoolExecutor, as_completed

ROOMS, BOBS, OUT = ("close", "rare"), range(24, 36), P.OUT.parent / "out_plate" / "keep"


class Life:
    def __init__(self, i):
        import cradle.newcomer as N
        from portable.config import Config
        from portable.fast.engine import FastAgent
        seed = 66_000_300 + i
        self.b = b = N.Newcomer(24.0)
        b.odd, b.seed = None, seed
        b.reset(i % 6 + 1)
        g = b.town.g
        self.hh, self.d = P.Household(0, g.homes[0]), np.random.default_rng([seed, 3])
        self.him, self.twin = (FastAgent(Config(), np.random.default_rng(seed)) for _ in range(2))
        self.him.attach(b), self.twin.attach(b)
        self.twin.learning = False
        self.sides, self.far = ([(h, c) for h in g.homes for c in h[k]] for k in ("by_table", "inside"))
        self.places = [self.sides[j] for j in np.random.default_rng([seed, 4]).choice(len(self.sides), 12, replace=False)]
        self.had = self.steps = 0
        self.log, self.asked = [], []

    def one(self, o, a, end=False):
        from portable.body import Obs
        o2 = self.b.step(a)
        o2 = Obs(o2.senses, o2.needs, end)
        self.him.learn(o, a, o2)
        self.steps += 1
        return o2

    def go(self, when):
        """One go in front of the plates, exactly as in plate_room.py's room hungry. True if he ate."""
        from portable.body import Obs
        b, me, hh = self.b, self.b.me, self.hh
        o = P.begin(b, hh, *self.sides[int(self.d.integers(len(self.sides)))], .5)
        ate0, first = me.count.get("ate_bread", 0), 0
        for k in range(P.GOES):
            a, held = self.him.act(o), me.load
            o2 = b.step(a)
            self.steps += 1
            if held is None and me.load == "bread":
                self.had += 1
                first = first or k + 1
            hh.plates = max(hh.plates, 1)
            ate = me.count.get("ate_bread", 0) > ate0
            o2 = Obs(o2.senses, o2.needs, ate or k + 1 == P.GOES)
            self.him.learn(o, a, o2)
            o = o2
            if o.done:
                break
        self.log.append([when, self.had, first, k + 1, int(ate)])
        return ate

    def gap(self):
        b = self.b
        for _ in range(8):
            h, c = self.far[int(self.d.integers(len(self.far)))]
            P.begin(b, self.hh, h, h["by_table"][0], .1)
            self.hh.plates, b.me.c, b.me.face = 0, c, int(self.d.integers(4))
            o = b.obs()
            for j in range(90):
                o = self.one(o, self.him.act(o), j == 89)

    def ask(self, when):
        kept = self.him.memory()[2]
        self.asked.append(dict(when=when, breads=self.had, steps=self.steps, **P.ask(self.him, self.twin, self.b, self.hh, self.places)))


def live(room, i):
    t0, x = time.time(), Life(i)
    if room == "close":
        while x.had < 100:
            x.go("first")
        x.ask("at once")
        for n in range(1, 11):
            x.gap()
            if n in (1, 3, 10):
                x.ask(f"{n} gaps")
        for _ in range(20):
            x.go("again")
    else:
        todo = [10, 30, 100]
        while todo:
            ate, now = x.go("rare"), x.had >= todo[0]
            if now:
                x.ask(f"{todo[0]} right after")
            if ate or now:
                x.gap()
            if now:
                x.ask(f"{todo.pop(0)} after the gap")
    return dict(room=room, i=i, asked=x.asked, goes=x.log, sec=round(time.time() - t0, 1))


def job(x):
    r = live(*x)
    OUT.mkdir(parents=True, exist_ok=True)
    json.dump(r, open(OUT / f"{x[0]}_{x[1]}.json", "w"))
    return x, r["sec"]


def line(name, x):
    x = np.asarray(x, float)
    m = x[np.random.default_rng(7).integers(len(x), size=(20000, len(x)))].mean(1)
    lo, hi = np.percentile(m, [2.5, 97.5])
    print(f"   {name}: {x.mean():+.2f} [{lo:+.2f}, {hi:+.2f}] {'yes' if lo > 0 else 'no'}")
    return lo > 0


if __name__ == "__main__":
    if sys.argv[1] == "one":
        r = live(sys.argv[2], int(sys.argv[3]))
        for q in r["asked"]:
            print({k: v if isinstance(v, str) else round(v, 2) for k, v in q.items()})
        print(r["sec"], "sec")
    if sys.argv[1] == "run":
        todo = [(a, i) for i in BOBS for a in ROOMS if not (OUT / f"{a}_{i}.json").exists()]
        with ProcessPoolExecutor(int(sys.argv[2])) as ex:
            for f in as_completed([ex.submit(job, x) for x in todo]):
                print(time.strftime("%H:%M"), *f.result(), flush=True)
        print("ALL DONE", flush=True)
    if sys.argv[1] == "count":
        R = {(a, i): json.load(open(OUT / f"{a}_{i}.json")) for a in ROOMS for i in BOBS}
        T = {(a, q["when"]): [next(v["takes"] for v in R[a, i]["asked"] if v["when"] == q["when"]) for i in BOBS] for a in ROOMS for q in R[a, BOBS[0]]["asked"]}
        for k, v in T.items():
            print(f"{k[0]:6s}{k[1]:18s} takes {np.mean(v):.2f} |", *(f"{x:.2f}" for x in v))
        D = lambda a, b: np.array(T[a]) - np.array(T[b])  # noqa: E731
        print("K1 one gap", line("at once - 1 gap", D(("close", "at once"), ("close", "1 gaps"))), "| ten gaps", line("at once - 10 gaps", D(("close", "at once"), ("close", "10 gaps"))))
        print("K2", line("rare, right after - after the gap, 100", D(("rare", "100 right after"), ("rare", "100 after the gap"))))
        quick = lambda g: np.mean([0 < v[2] <= 10 for v in g])  # noqa: E731
        new = [quick([v for v in R["close", i]["goes"] if v[0] == "first"][:20]) for i in BOBS]
        back = [quick([v for v in R["close", i]["goes"] if v[0] == "again"]) for i in BOBS]
        print(f"first 20 goes of his life {np.mean(new):.2f}, first 20 after ten gaps {np.mean(back):.2f}")
        print("K3", line("again - newborn", np.array(back) - np.array(new)))
