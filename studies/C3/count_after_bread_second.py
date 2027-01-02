"""The second count of after_bread.py, written before the first counted Bob, from the saved lives alone; it uses nothing of after_bread.py."""
import json
import random
from pathlib import Path

here = Path("D:/cradle/studies/C3/out_plate/after_bread")


def rate(path, kind):
    hits = total = 0
    for test, _had, _beside, first, _steps, _ate in json.loads(path.read_text())["goes"]:
        if test == kind:
            total += 1
            hits += first != 0 and first < 11
    assert total == 16, (path.name, kind, total)
    return hits / total


bobs = list(range(99, 111))
t = {(a, k): [rate(here / f"{a}_{i}.json", k) for i in bobs] for a in ("room", "life") for k in ("later", "now")}
for key, v in t.items():
    print(*key, round(sum(v) / 12, 3))
draw = random.Random(11)


def say(name, d):
    means = sorted(sum(draw.choice(d) for _ in d) / len(d) for _ in range(20000))
    print(f"{name}: {sum(d) / len(d):+.3f} [{means[499]:+.3f}, {means[19499]:+.3f}]", "yes" if means[499] > 0 else "no", "| Bobs above, at, below 0:", sum(x > 0 for x in d), sum(x == 0 for x in d), sum(x < 0 for x in d))


rl, rn, ll, ln = t["room", "later"], t["room", "now"], t["life", "later"], t["life", "now"]
say("E1", [a - b for a, b in zip(ln, ll)])
say("E2", [(a - b) - (c - d) for a, b, c, d in zip(ln, ll, rn, rl)])
say("E3", [a - b for a, b in zip(rn, ln)])
