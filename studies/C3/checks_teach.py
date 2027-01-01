"""Checks before the first counted life of the town with parents who teach. python studies/C3/checks_teach.py a|b|c|d arm|e (each alone, side by side; d takes today, seen, ghost, placed, taught; f arm town: added 31 December, 19:52)"""
import sys
sys.path[:0] = ["D:/cradle", "D:/mindlab", "D:/cradle/studies/C3"]
import numpy as np
import life as L
from cradle import newcomer as N
from cradle.town import YEAR
from teach import LAW

same = lambda x, y, k: all(np.array_equal(x[q], y[q]) for q in k)  # noqa: E731
which = sys.argv[1]
if which == "a":      # without the new laws the town is still the town of the first look, step by step
    old, n = np.load(L.OUT / "dice_113.npz"), 5 * YEAR
    x = L.live("dice", 113, 5, False, False)["R"]
    print("a the old town, 5 years, is unchanged:", all(np.array_equal(x[k], old[k][:n]) for k in old.files if k not in ("word",)))
if which == "b":      # the exam leaves no trace in the life
    x, y = (L.live("bob", 5, 3.3, False, False, e, **LAW["taught"]) for e in ((3,), ()))
    print("b a life with the exam = the same life without it:", same(x["R"], y["R"], x["R"]), "| wires too:", all(np.array_equal(x["album"]["4"][k], y["album"]["4"][k]) for k in x["album"]["4"]), "| exam at 3:", x["rows"][2]["exam"])
if which == "c":      # nobody asks who he is, in the taught town too
    x = L.live("dice", 5, 6, False, False, **LAW["taught"])
    old = N.Newcomer.__init__
    N.Newcomer.__init__ = lambda self, until=24.0, before=3, name="Bob", outside=True, **k: old(self, until, before, "Karel", outside, **k)
    y = L.live("dice", 5, 6, False, False, **LAW["taught"])
    print("c the taught town does the same for a child of another name:", same(x["R"], y["R"], [k for k in x["R"] if k != "word"]))
if which == "d":      # the four towns: food, care, falls of the others, what there is to see
    arm, town = sys.argv[2], int(sys.argv[3])
    b = N.Newcomer(30, **LAW[arm]); b.odd = None; b.reset(town); t, me, d = b.town, b.me, np.random.default_rng([town, 5])
    n = 12 * YEAR
    food, plates, sight, was, ghost, taken = np.zeros(2), np.zeros(2), 0, False, 0, {}
    for i in range(n):
        s = b.step(int(d.integers(12))).senses
        k = int(t.age(me) >= 8)
        food[k] += me.home.food > 0; plates[k] += me.home.plates > 0
        dim, now = .3 + .7 * t.light(), False
        for r in range(9):
            now |= s[8 * r] > 0 and np.abs(s[8 * r + 4:8 * r + 7] - np.array(N.CARRY["bread"]) * dim).max() < .03
            ghost += bool(b.seen) and b.seen[r] is not None and b.seen[r][2] is None and t.shown.get(b.seen[r][0], 0) > t.t if r < len(b.seen) else 0
        sight, was = sight + (now and not was and t.age(me) >= 3), now
        if i + 1 in (3 * YEAR, 8 * YEAR, 12 * YEAR):
            taken[(i + 1) // YEAR] = {k: me.count.get(k, 0) for k in ("fed", "given", "plate", "led_table", "collapsed")}
    kids = [p for p in t.people.values() if p is not me and p.born > -8 * YEAR]
    print("d", arm, town, "food at home before / from 8: %.2f %.2f | a plate on the table %.2f %.2f" % (*(food / np.array([8, 4]) / YEAR), *(plates / np.array([8, 4]) / YEAR)), "| him by 3, 8, 12:", taken,
          "| falls a year of the other children %.2f, grown-ups %.2f" % (sum(p.count.get("collapsed", 0) for p in kids) / 12 / len(kids), sum(p.count.get("collapsed", 0) for p in t.people.values() if p.born <= -18 * YEAR) / 12 / sum(p.born <= -18 * YEAR for p in t.people.values())),
          "| bread comes into sight in a hand, 3 to 12: %.1f times a year; steps with bread seen on the table in nobody's hand: %.0f a year" % (sight / 9, ghost / 12))
if which == "e":      # the exam can be passed with this body: the walker who knows the way
    x = L.live("able", int(sys.argv[2]), 14, False, False, (3, 5, 8, 10, 12, 14))
    print("e the walker's exam, steps until the plate:", [(r["age"], sum(v is not None for v in r["exam"]), max(v or 0 for v in r["exam"])) for r in x["rows"] if "exam" in r])
if which == "f":      # no family's cupboard or table ever holds less than nothing (the fault of 31 December: a small child was fed out of an empty cupboard)
    arm, town = sys.argv[2], int(sys.argv[3])
    b = N.Newcomer(30, **LAW[arm]); b.odd = None; b.reset(town); d, low, seen = np.random.default_rng([town, 5]), 0, set()
    for i in range(14 * YEAR):
        b.step(int(d.integers(12)))
        bad = [hh.house["name"] for hh in b.town.homes if hh.food < 0 or hh.plates < 0]
        low += bool(bad); seen |= set(bad)
    print("f", arm, town, "steps with a family below zero:", low, "| families:", len(seen))
