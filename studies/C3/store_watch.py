"""What lies in the store of an old Bob? WATCHING ONLY: the same lives as in young.py once more, step for step, and beside them a shadow of his store, kept by the same rule
(portable/core/replay.py: 5,000 moments; the last 500 always stay; of the older ones the least surprising goes first; the surprise is the one he felt when it happened).
  python store_watch.py one ARM I DAYS ROUNDS | run WORKERS FIRST LAST | show"""
import heapq
import json
import sys
import time
from collections import deque

sys.path[:0] = ["D:/cradle/studies/C3"]
from concurrent.futures import ProcessPoolExecutor, as_completed

import young as Y
import gone as G
import ladder as R
import numpy as np
from portable.fast.engine import felt


class Shadow:
    def __init__(self, him, me):
        self.him, self.me, self.seq, self.heap, self.recent, self.tag, self.N = him, me, 0, [], deque(), ("day", 0), him.cfg.replay_size
        learn = him.learn

        def watched(o, a, o2):
            learn(o, a, o2)
            change = him.cfg.reward_scale * (felt(np.array(o.needs, np.float64)) - felt(np.array(o2.needs, np.float64)))
            self.add(.001 + him.last_err_m + abs(change))
        him.learn = watched

    def add(self, p):
        e = (p, self.seq, self.tag)
        self.seq += 1
        if len(self.heap) + len(self.recent) >= self.N:
            heapq.heappop(self.heap)
        self.recent.append(e)
        if len(self.recent) > 500:
            heapq.heappush(self.heap, self.recent.popleft())

    def look(self, r):
        """Of all he holds: how much is from the days before, from quiet stretches of the rounds, from goes at the table; how surprising a moment must be to stay; of the goes of the round three back, how much is left."""
        whole = list(self.heap) + list(self.recent)
        n, kind = len(whole), lambda k: sum(e[2][0] == k for e in whole) / len(whole)
        return dict(round=r, n=n, days=kind("day"), houses=kind("gap"), goes=kind("go"), bar=self.heap[0][0] if self.heap and n >= self.N else 0.,
                    kept=sum(e[2] == ("go", r - 3) for e in whole) / max(1, self.count.get(r - 3, 0)) if r >= 3 else None)


def live(arm, i, days=Y.DAYS, rounds=30):
    t0, x = time.time(), R.Rung("room", i)
    s = Shadow(x.him, x)
    s.count = {}
    for _ in range(days if arm == "quiet" else 0):
        x.gap()
    G.asked(x)
    looks = [s.look(0)] if s.seq else []
    for r in range(rounds):
        s.tag = ("gap", r)
        x.gap()
        s.tag, n0 = ("go", r), s.seq
        ate, n = x.go("back"), 0
        while not ate and n < G.MORE:
            ate, n = x.go("more"), n + 1
        s.count[r] = s.seq - n0
        looks.append(s.look(r))
    return dict(arm=arm, i=i, goes=x.log, looks=looks, sec=round(time.time() - t0, 1))


def job(a):
    r = live(*a)
    saved = json.load(open(Y.OUT / f"{a[0]}_{a[1]}.json"))
    r["same"] = json.loads(json.dumps(r["goes"], default=int)) == saved["goes"]
    (Y.OUT / "store").mkdir(exist_ok=True)
    json.dump(r, open(Y.OUT / "store" / f"{a[0]}_{a[1]}.json", "w"), default=float)
    return a, r["sec"], "the same life" if r["same"] else "NOT the same life"


if __name__ == "__main__":
    if sys.argv[1] == "one":
        r = live(sys.argv[2], *map(int, sys.argv[3:6]))
        print(r["sec"], *r["looks"], sep="\n")
    if sys.argv[1] == "run":
        todo = [(a, i) for i in range(int(sys.argv[3]), int(sys.argv[4]) + 1) for a in ("young", "quiet")]
        with ProcessPoolExecutor(int(sys.argv[2])) as ex:
            for f in as_completed([ex.submit(job, x) for x in todo]):
                print(time.strftime("%H:%M"), *f.result(), flush=True)
        print("ALL DONE", flush=True)
    if sys.argv[1] == "show":
        for arm in ("young", "quiet"):
            v = [json.load(open(p)) for p in sorted((Y.OUT / "store").glob(f"{arm}_*.json"))]
            print(arm, len(v), "Bobs, all the same lives as before:", all(r["same"] for r in v))
            for k in (0, 5, 10, 20, 29):
                w = [next((q for q in reversed(r["looks"]) if q["round"] == k), None) for r in v]
                print(f"  after round {k + 1:2d}:", " ".join(f"{q} {np.mean([z[q] for z in w if z[q] is not None]):.3f}" for q in ("days", "houses", "goes", "bar") if w), "| kept of the goes three rounds back", round(float(np.mean([z["kept"] for z in w if z["kept"] is not None] or [np.nan])), 2))
