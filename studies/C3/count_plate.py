"""The lines of docs/C3_plate_room_v1.md, at 100 breads; written before the first counted room."""
import json
from pathlib import Path
import numpy as np
OUT, BOBS, DICE = Path(__file__).resolve().parent / "out_plate", range(12, 24), .344
T = {}
for a in ("hungry", "full", "comes", "rare", "town", "before"):
    q = [next((v for v in json.load(open(OUT / f"{a}_{i}.json"))["asked"] if v["breads"] >= 100), None) for i in BOBS]
    print(f"{a:7s} reached 100 breads: {sum(v is not None for v in q)} of 12 | takes", " ".join("  - " if v is None else f"{v['takes']:.2f}" for v in q), "| still", [v and v["still"] for v in q])
    T[a] = np.array([np.nan if v is None else v["takes"] for v in q])


def line(name, x):
    x = x[~np.isnan(x)]
    m = x[np.random.default_rng(7).integers(len(x), size=(20000, len(x)))].mean(1)
    lo, hi = np.percentile(m, [2.5, 97.5])
    print(f"   {name}: {x.mean():+.2f} [{lo:+.2f}, {hi:+.2f}] ({len(x)} Bobs) {'yes' if lo > 0 else 'no'}")
    return lo > 0


print("1", "YES" if all([line("hungry - dice", T["hungry"] - DICE), line("hungry - comes", T["hungry"] - T["comes"])]) else "NO")
print("2", "YES" if line("hungry - full", T["hungry"] - T["full"]) else "NO")
print("3", "YES" if all([line("hungry - rare", T["hungry"] - T["rare"]), line("before - rare", T["before"] - T["rare"])]) else "NO")
print("4", "NO" if line("town - dice", T["town"] - DICE) else "YES (town is not shown to be above dice)")
