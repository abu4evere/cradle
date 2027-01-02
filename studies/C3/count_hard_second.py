"""The second count of hard.py, written before the first counted life; it uses nothing of hard.py."""
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent / "out_plate" / "young" / "hard"
draw = random.Random(7)
V = {}
for kind in ("today", "hard", "slow"):
    V[kind] = []
    for i in range(151, 175):
        goes = [g for g in json.loads((HERE / f"{kind}_{i}.json").read_text())["goes"] if g[0] == "back"]
        assert len(goes) == 30, (kind, i, len(goes))
        V[kind].append([1 if g[3] >= 1 and g[3] <= 10 else 0 for g in goes])
    print(kind, [round(sum(sum(x[j:j + 5]) for x in V[kind]) / (5 * 24), 3) for j in range(0, 30, 5)])


def say(name, one, two):
    d = [sum(p[10:]) / 20 - sum(q[10:]) / 20 for p, q in zip(V[one], V[two])]
    means = sorted(sum(draw.choice(d) for _ in d) / len(d) for _ in range(20000))
    print(f"{name} {one} - {two}: {sum(d) / len(d):+.3f} [{means[499]:+.3f}, {means[19499]:+.3f}]", "yes" if means[499] > 0 else "no", "| Bobs above, at, below 0:", sum(x > 1e-9 for x in d), sum(abs(x) < 1e-9 for x in d), sum(x < -1e-9 for x in d))


say("H1", "hard", "today")
say("H2", "hard", "slow")
say("beside", "slow", "today")
