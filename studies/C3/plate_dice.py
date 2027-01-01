"""Dice in the same 10 steps of plate_room.py: how often a plate comes into the hand."""
import sys
sys.argv = ["x", "no"]
sys.path[:0] = ["D:/cradle/studies/C3"]
import plate_room as P
import numpy as np
import cradle.newcomer as N
b = N.Newcomer(24.0); b.odd, b.seed = None, 1; b.reset(1)
d, hh, n = np.random.default_rng(1), P.Household(0, b.town.g.homes[0]), 0
sides = [(h, c) for h in b.town.g.homes for c in h["by_table"]]
for _ in range(3000):
    P.begin(b, hh, *sides[int(d.integers(len(sides)))], .5)
    got = 0
    for _ in range(10):
        b.step(int(d.integers(12))); got |= b.me.load == "bread"
    n += got
print("dice take the plate within 10 steps:", n / 3000)
