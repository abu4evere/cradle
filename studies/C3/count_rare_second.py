"""Second count of the rare room (docs/C3_rare_room_v1.md), written before its results were opened; shares no code with rare_room.py.
Each go in the files is [name, breads held so far in his life, step of the first plate in this go (0 = none), steps, ate]. A go counts when it ended at 80 breads or more.
  python count_rare_second.py            the rare room
  python count_rare_second.py keep       trial: the room `rare` of the keep room, known from before (.27)"""
import json, math, sys
from pathlib import Path

HERE = Path(__file__).parent / "out_plate"


def quick(life):
    late = [g for g in life["goes"] if g[1] >= 80]
    return sum(1 for g in late if g[2] != 0 and g[2] < 11) / len(late) if late else 0.0


def read(folder, name, bobs):
    return [quick(json.loads((HERE / folder / f"{name}_{i}.json").read_text())) for i in bobs]


def beside(a, b):
    """Mean difference, its 95 of 100 interval by Student's t over the pairs, and in how many pairs a is higher."""
    d = [x - y for x, y in zip(a, b)]
    m = sum(d) / len(d)
    e = 2.201 * math.sqrt(sum((x - m) ** 2 for x in d) / (len(d) - 1) / len(d))
    return m, m - e, m + e, sum(x > 0 for x in d)


if len(sys.argv) > 1:
    v = read("keep", "rare", range(24, 36))
    print("trial, keep room, rare: %.2f" % (sum(v) / 12))
else:
    T = {w: read("rare", w, range(36, 48)) for w in ("today", "more", "copies", "bank", "shared", "told")}
    for w, v in T.items():
        print("%-7s %.2f" % (w, sum(v) / 12), " ".join("%.2f" % x for x in v))
    for line, pairs in (("R0", [("told", "today")]), ("R1", [("bank", "today"), ("bank", "more")]), ("R2", [("shared", "today"), ("shared", "more")]), ("R3", [("more", "today")]), ("beside", [("copies", "today")])):
        r = [beside(T[a], T[b]) for a, b in pairs]
        print(line, "YES" if all(x[1] > 0 for x in r) else "NO", *("%s - %s %+.2f [%+.2f, %+.2f] higher in %d of 12;" % (*p, *x) for p, x in zip(pairs, r)))
