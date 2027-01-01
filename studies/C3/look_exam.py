"""What does he do in the exam? The same life again; at 8 and 10 the exam is sat four ways: as it was (still copy, nothing pulls him), with the pull of his own curiosity,
and both once more standing in front of the laid table.  python look_exam.py arm town years. A look afterwards (31 December 2026), no line was written for it."""
import collections, copy, json, sys
sys.path[:0] = ["D:/cradle", "D:/mindlab", "D:/cradle/studies/C3"]
import numpy as np
import life as L
from teach import LAW
from cradle.town import ACTIONS, GO

arm, town, years = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
OUT = L.OUT.parent / "out_teach"


def sit(who, him, ag, b, strange):
    L.picture(him, ag)
    was = {k: copy.copy(getattr(him, k)) for k in L.KEEP}
    mine, his = ag._bundles[ag._attached_id], him._bundles[him._attached_id]
    out, lp0 = {}, mine.lp
    for pull in (False, True):
        for front in (False, True):
            did, faced, tables = collections.Counter(), 0, 0

            def act(two, x, j):
                nonlocal faced, tables
                if j is not None:
                    for k in L.KEEP:
                        setattr(ag, k, copy.copy(was[k]))
                    ag.rng.bit_generator.state = np.random.default_rng([b.seed, 97, len(two.town.people), j]).bit_generator.state
                    mine.lp = copy.deepcopy(his.lp, {id(his.lp.rng): ag.rng, id(his.lp.cfg): ag.cfg}) if pull else lp0
                    if front:
                        h = two.me.home.house
                        two.me.c = h["by_table"][0]
                        two.me.face = next(d for d in range(4) if two.me.c + GO[d] == h["table"])
                        x = two.obs()
                ag.learning = pull
                a = ag.act(x)
                ag.learning = False
                did[ACTIONS[a]] += 1
                tables += 1
                faced += two.me.c + GO[two.me.face] == two.me.home.house["table"]
                return a
            r = L.exam(b, act, strange)
            out[("pull" if pull else "still") + (" front" if front else " far")] = dict(got=sum(v is not None for v in r), quick=sum(v is not None and v <= 10 for v in r), faces=round(faced / tables, 3), acts={k: round(v / tables, 2) for k, v in did.most_common(5)})
    mine.lp = lp0
    return out


L.sit = sit
x = L.live("bob", town, years, False, False, (8, 10), **LAW[arm])
y = np.load(OUT / f"bob-{arm}_{town}.npz")
n = len(x["R"]["act"])
print(arm, town, "the same life as before:", bool(np.array_equal(x["R"]["act"], y["act"][:n])), flush=True)
for r in x["rows"]:
    if "exam" in r:
        for k, v in r["exam"].items():
            print(arm, town, r["age"], k, json.dumps(v), flush=True)
