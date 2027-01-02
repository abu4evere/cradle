"""The second count of young.py, written before the first counted Bob, from the saved lives alone; it uses nothing of young.py."""
import json
import random
from pathlib import Path

here = Path("D:/cradle/studies/C3/out_plate/young")
bobs = list(range(138, 150))


def rounds(path):
    hit = [int(first != 0 and first < 11) for kind, _had, _beside, first, _steps, _ate in json.loads(path.read_text())["goes"] if kind == "back"]
    assert len(hit) == 30, (path.name, len(hit))
    return hit


V = {a: [rounds(here / f"{a}_{i}.json") for i in bobs] for a in ("young", "quiet", "town")}
draw = random.Random(17)
for a, v in V.items():
    print(a, [round(sum(sum(x[j:j + 5]) for x in v) / 60, 3) for j in range(0, 30, 5)])


def say(name, one, two):
    d = [sum(p[10:]) / 20 - sum(q[10:]) / 20 for p, q in zip(V[one], V[two])]
    means = sorted(sum(draw.choice(d) for _ in d) / len(d) for _ in range(20000))
    print(f"{name} {one} - {two}: {sum(d) / len(d):+.3f} [{means[499]:+.3f}, {means[19499]:+.3f}]", "yes" if means[499] > 0 else "no", "| Bobs above, at, below 0:", sum(x > 1e-9 for x in d), sum(abs(x) <= 1e-9 for x in d), sum(x < -1e-9 for x in d))


say("Y1", "young", "quiet")
say("Y2", "quiet", "town")
say("beside", "young", "town")
