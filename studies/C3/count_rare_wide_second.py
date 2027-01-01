"""Second count of the rare room with a wider brain (docs/C3_rare_wide_v1.md), written before its results were opened; shares no code with rare_wide.py.
Each go in the files is [name, breads held so far in his life, step of the first plate in this go (0 = none), steps, ate]. A go counts when it ended at 80 breads or more.  python count_rare_wide_second.py"""
import json
import math
from pathlib import Path

HERE, BOBS = Path(__file__).parent / "out_plate" / "rare_wide", range(60, 84)


def quick(life, low, high):
    some = [g for g in life["goes"] if low <= g[1] <= high]
    return sum(1 for g in some if g[2] != 0 and g[2] < 11) / len(some) if some else 0.0


L = {w: [json.loads((HERE / f"{w}_{i}.json").read_text()) for i in BOBS] for w in ("today", "wide")}
for w, lives in L.items():
    print(w, "from 80 on %.2f" % (sum(quick(x, 80, 999) for x in lives) / 24), "| by 20 breads", " ".join("%.2f" % (sum(quick(x, b, b + 19) for x in lives) / 24) for b in range(0, 100, 20)),
          "| goes %.0f, steps in them %.0f" % (sum(len(x["goes"]) for x in lives) / 24, sum(g[3] for x in lives for g in x["goes"]) / 24), "| breads, fewest", min(x["goes"][-1][1] for x in lives))
d = [quick(a, 80, 999) - quick(b, 80, 999) for a, b in zip(L["wide"], L["today"])]
m = sum(d) / 24
e = 2.069 * math.sqrt(sum((x - m) ** 2 for x in d) / 23 / 24)      # Student's t, 23 degrees
print("V1", "YES" if m - e > 0 else "NO", "%+.2f [%+.2f, %+.2f] higher in %d of 24" % (m, m - e, m + e, sum(x > 0 for x in d)))
