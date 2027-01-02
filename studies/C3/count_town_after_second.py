"""The second count of town_after.py, written before the first counted Bob, from the saved lives alone; it uses nothing of town_after.py."""
import json
import random
from pathlib import Path

here = Path("D:/cradle/studies/C3/out_plate/town_after")


def rounds(path):
    hit = []
    for kind, _had, _beside, first, _steps, _ate in json.loads(path.read_text())["goes"]:
        if kind == "test":
            hit.append(int(first != 0 and first < 11))
    assert len(hit) == 60, (path.name, len(hit))
    return hit


bobs = list(range(112, 124))
stay, moved = ([rounds(here / f"{a}_{i}.json") for i in bobs] for a in ("stay", "moved"))
part = lambda v, lo, hi: sum(v[lo:hi]) / (hi - lo)  # noqa: E731
for name, v in (("stay", stay), ("moved", moved)):
    print(name, [round(sum(part(x, k, k + 10) for x in v) / 12, 3) for k in range(0, 60, 10)])
draw = random.Random(12)


def say(name, d):
    means = sorted(sum(draw.choice(d) for _ in d) / len(d) for _ in range(20000))
    print(f"{name}: {sum(d) / len(d):+.3f} [{means[499]:+.3f}, {means[19499]:+.3f}]", "yes" if means[499] > 0 else "no", "| Bobs above, at, below 0:", sum(x > 1e-9 for x in d), sum(abs(x) <= 1e-9 for x in d), sum(x < -1e-9 for x in d))


say("G1", [part(s, 40, 60) - part(m, 40, 60) for s, m in zip(stay, moved)])
say("G2", [(part(m, 0, 10) - part(m, 40, 60)) - (part(s, 0, 10) - part(s, 40, 60)) for s, m in zip(stay, moved)])
