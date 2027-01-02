"""The second count of gone.py, written before the first counted Bob, from the saved lives alone; it uses nothing of gone.py."""
import json
import random
from pathlib import Path

here = Path("D:/cradle/studies/C3/out_plate/gone")


def rounds(path, name):
    hit = []
    for kind, _had, _beside, first, _steps, _ate in json.loads(path.read_text())["goes"]:
        if kind == name:
            hit.append(int(first != 0 and first < 11))
    assert len(hit) == 30, (path.name, name, len(hit))
    return hit


bobs = list(range(126, 138))
V = {(a, n): [rounds(here / f"{a}_{i}.json", n) for i in bobs] for a in ("again", "first") for n in ("town", "back")}
part = lambda v, lo, hi: sum(v[lo:hi]) / (hi - lo)  # noqa: E731
for k, v in V.items():
    print(*k, [round(sum(part(x, j, j + 5) for x in v) / 12, 3) for j in range(0, 30, 5)])
draw = random.Random(13)


def say(name, d):
    means = sorted(sum(draw.choice(d) for _ in d) / len(d) for _ in range(20000))
    print(f"{name}: {sum(d) / len(d):+.3f} [{means[499]:+.3f}, {means[19499]:+.3f}]", "yes" if means[499] > 0 else "no", "| Bobs above, at, below 0:", sum(x > 1e-9 for x in d), sum(abs(x) <= 1e-9 for x in d), sum(x < -1e-9 for x in d))


say("H1", [part(a, 0, 10) - part(f, 0, 10) for a, f in zip(V["again", "back"], V["first", "back"])])
still = lambda a, m: [json.loads((here / f"{a}_{i}.json").read_text())["still"][m]["takes"] for i in bobs]  # noqa: E731
for a in ("again", "first"):
    print(a, "a still copy takes", {m: round(sum(still(a, m)) / 12, 3) for m in ("before", "town 1", "town 30", "back 1", "back 30")})
say("H2", [b - t for b, t in zip(still("again", "back 1"), still("again", "town 30"))])
say("H3", [a - f for a, f in zip(still("again", "back 1"), still("first", "back 1"))])
