"""Second count of the plate room, written before the first count was run. It does not use the answers of the still copy but what HE HIMSELF did, go by go: of his goes in front of a laid table, in how many was a bread in his hand within 10 steps?
Window: the goes that ended with 80 to 119 breads in all (rare and town have only those up to 100). Dice .344. He learns and is curious here, so it need not give the same numbers; it should tell the same story."""
import json
from pathlib import Path
import numpy as np
D = Path(__file__).resolve().parent / "out_plate"
W = {}
for room in ("hungry", "full", "comes", "rare", "town", "before"):
    for name, lo, hi in (("first 10", 1, 10), ("80-119", 80, 119)):
        v = []
        for f in sorted(D.glob(f"{room}_*.json")):
            g = [x for x in json.loads(f.read_text())["goes"] if lo <= x[0] <= hi]
            v.append(np.mean([0 < x[1] <= 10 for x in g]) if g else np.nan)
        W[room, name] = np.array(v)
    print(f"{room:7s}", " | ".join(f"{n}: {np.nanmean(W[room, n]):.2f}" for n in ("first 10", "80-119")), "| each", np.round(W[room, "80-119"], 2))
for a, b in (("hungry", "comes"), ("hungry", "full"), ("hungry", "rare"), ("before", "rare"), ("rare", "town")):
    d = W[a, "80-119"] - W[b, "80-119"]
    d = d[~np.isnan(d)]
    if len(d) > 2:
        print(f"{a} - {b}: {d.mean():+.2f} +- {2.2 * d.std(ddof=1) / len(d) ** .5:.2f} ({len(d)} Bobs, {int((d > 0).sum())} above 0)")
