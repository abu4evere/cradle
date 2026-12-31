"""Parents who teach, and a town that eats where one can see it (plan: docs/C3_parents_who_teach_v1.md).   python studies/C3/teach.py who arm town years
arm: today | seen | ghost | placed | taught"""
import json, sys
sys.path[:0] = ["D:/cradle", "D:/mindlab", "D:/cradle/studies/C3"]
import numpy as np
import life as L

LAW = {"today": {}, "seen": dict(table="seen"), "ghost": dict(table="ghost"), "placed": dict(lessons="placed"), "taught": dict(table="seen", lessons=True)}
EXAMS = (3, 5, 8, 10, 12, 14)

if __name__ == "__main__":
    who, arm, town, years = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4])
    x = L.live(who, town, years, False, True, EXAMS, **LAW[arm])
    out = L.OUT.parent / "out_teach"
    out.mkdir(exist_ok=True)
    np.savez_compressed(out / f"{who}-{arm}_{town}.npz", **x["R"])
    if x["album"]:
        np.savez_compressed(out / f"{who}-{arm}_{town}_album.npz", **{f"{y}/{k}": v for y, d in x["album"].items() for k, v in d.items()})
    json.dump({k: x[k] for k in ("rows", "words", "born", "people", "me", "parents")}, open(out / f"{who}-{arm}_{town}.json", "w"))
    print("DONE", who, arm, town, flush=True)
