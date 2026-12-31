"""Checks before the first counted life. python studies/C3/checks.py 1..5 (each alone, so that they can run side by side)"""
import re, sys
sys.path[:0] = ["D:/cradle", "D:/cradle/studies/C3"]
import numpy as np
import life as L
from cradle import newcomer as N

same = lambda x, y, k=None: all(np.array_equal(x["R"][q], y["R"][q]) for q in (k or x["R"]))  # noqa: E731
which = sys.argv[1]
if which == "1":      # the same seed gives the same life; the frozen copies of THE CALL leave no trace in it
    x, y = (L.live("bob", 5, 3.7, q, False) for q in (True, False))
    for c in x["calls"]:
        print("  ", c[:3], c[3][0], c[3][4], c[3][8])
    print("1 a life with the three futures = the same life without them:", same(x, y), "| calls looked at:", len(x["calls"]), "| dice in the copies: the silent arm differs from the call in", sum(any(p[2:] != q[2:] for p, q in zip(c[3][:4], c[3][4:8])) for c in x["calls"]), "of them")
if which == "2":      # the echo is exactly the brain he was born with
    x = L.live("still", 5, 1, False, False)
    print("2 cells of the brain that never learns = its echo:", float(np.abs(x["R"]["H"] - x["R"]["E"]).max()), "| his wires never moved:", all(np.array_equal(x["album"]["0"][k], x["album"]["1"][k]) for k in x["album"]["0"]))
if which == "3":      # nobody asks who he is: with another name the town does exactly the same
    x = L.live("dice", 5, 6, False, False)
    old = N.Newcomer.__init__
    N.Newcomer.__init__ = lambda self, until=24.0, before=3, name="Bob", outside=True, **k: old(self, until, before, "Karel", outside, **k)
    y = L.live("dice", 5, 6, False, False)
    print("3 the town does the same for a child of another name:", same(x, y, [k for k in x["R"] if k != "word"]))
    src = open("D:/cradle/cradle/town.py", encoding="utf-8").read()
    print("  lines of the town that know his name:", [s.strip() for s in src.splitlines() if re.search(r"\bBob\b|\bbob\b", s)])
if which == "4":      # his senses: range, and looking changes nothing
    b = N.Newcomer(1); o = b.reset(5)
    lo, hi, d = np.full(97, 9.0), np.full(97, -9.0), np.random.default_rng(1)
    for i in range(6000):
        o = b.step(int(d.integers(12)))
        p = b.obs()
        assert np.array_equal(p.senses, o.senses) and np.array_equal(p.needs, o.needs)
        lo, hi = np.minimum(lo, o.senses), np.maximum(hi, o.senses)
    print("4 looking twice gives the same; senses lie between", round(float(lo.min()), 2), "and", round(float(hi.max()), 2), "| senses that never changed:", np.flatnonzero(hi == lo).tolist())
if which == "5":      # a Bob, a newborn who never learns and a scripted child get the same care while they are small
    for who in ("still", "child", "dice"):
        x = L.live(who, 6, 3, False, False)
        print("5 care in the first three years:", who, {k: sum(r.get(k, 0) for r in x["rows"]) for k in ("fed", "given", "collapsed")}, "mean hunger", round(float(x["R"]["hunger"].astype(float).mean()), 3))
if which == "6":      # is there really food? checks.py 6 town who: every family's cupboard, the table, and bread that a grown-up carries about (added after towns 101-104 were spoiled by exactly this)
    from cradle.town import DAY, YEAR
    town, who = int(sys.argv[2]), sys.argv[3]
    b = N.Newcomer(10); b.odd = None; b.seed = town; b.reset(town)
    t, me, d = b.town, b.me, np.random.default_rng([town, 5])
    n, food, table, all_, held, worst = np.zeros(10), np.zeros(10), np.zeros(10), [0, 0], {}, 0
    for i in range(10 * YEAR):
        b.step(int(d.integers(12)) if who == "dice" else 5)
        y = i // YEAR
        n[y] += 1; food[y] += me.home.food > 0; table[y] += me.home.plates > 0
        if i % 20 == 0:
            for hh in t.homes:
                if hh.members and hh.house is not t.g.lodge:
                    all_[0] += 1; all_[1] += hh.food > 0
            now = {p.id: held.get(p.id, 0) + 20 for p in t.living if p is not me and p.load == "bread" and p.n > 1}
            held, worst = now, max([worst, *now.values()])
    print("6", who, town, "food in his family's cupboard, year by year:", (food / n).round(2).tolist(), "| a plate on the table from 8 on:", (table / n).round(2).tolist()[8:], "| all families:", round(all_[1] / all_[0], 3), "| longest a grown-up carried bread about:", round(worst / DAY, 2), "days")
