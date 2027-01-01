"""Does he know that reaching gives bread? The same life again; at 8 and 10 a still copy stands hungry in front of the laid table, and his own expectations are asked (hunger, minus = relief):
eat now with empty hands | eat after an IMAGINED reach | eat after a REAL reach (bread in his hand) | what eating the bread truly does; the same imagined reach with his back to the table;
and the place of 'hand' among his twelve scores (1 = what he would do).  python look_reach.py arm town years. A look afterwards (31 December 2026), no line was written for it."""
import copy, json, sys
sys.path[:0] = ["D:/cradle", "D:/mindlab", "D:/cradle/studies/C3"]
import numpy as np
import life as L
from teach import LAW
from cradle.town import ACTIONS, GO

arm, town, years = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
HAND, EAT = ACTIONS.index("hand"), ACTIONS.index("eat")
OUT = L.OUT.parent / "out_teach"


def sit(who, him, ag, b, strange):
    if strange:
        return []
    L.picture(him, ag)
    was, u, rows = {k: copy.copy(getattr(him, k)) for k in L.KEEP}, ag._bundles[ag._attached_id], []

    def ask(z, a):
        z1, d = u.model.predict(z, u.adapter.act_emb[a], u.head)
        return np.array(z1), float(d[0])

    def act(two, x, j):
        if j is None:
            return 0
        h, me, got = two.me.home.house, two.me, {}
        for side in ("back", "front"):
            for k in L.KEEP:
                setattr(ag, k, copy.copy(was[k]))
            me.c = h["by_table"][0]
            me.face = next(d for d in range(4) if (me.c + GO[d] == h["table"]) == (side == "front") and (side == "front" or me.c + GO[(d + 2) % 4] == h["table"]))
            x = two.obs()
            ag.act(x)
            z = np.array(ag._pending["z"])
            z1, _ = ask(z, HAND)
            got[side] = ask(z1, EAT)[1]
        got["empty"] = ask(z, EAT)[1]
        s = ag.scores(z, np.array(x.needs, float), np.zeros(len(ACTIONS)))
        got["place"] = int((s > s[HAND]).sum()) + 1
        got["first"] = ACTIONS[int(np.argmax(s))]
        ag.prev_action = HAND
        before = me.count.get("plate", 0)
        x2 = two.step(HAND)
        got["plate"] = me.count.get("plate", 0) - before
        ag.act(x2)
        got["real"] = ask(np.array(ag._pending["z"]), EAT)[1]
        s = ag.scores(np.array(ag._pending["z"]), np.array(x2.needs, float), np.zeros(len(ACTIONS)))
        got["then"] = ACTIONS[int(np.argmax(s))]
        x3 = two.step(EAT)
        got["truth"] = float(x3.needs[0] - x2.needs[0])
        rows.append(got)
        return 0
    L.exam(b, act, strange, steps=1)
    return rows


L.sit = sit
ages = tuple(int(v) for v in sys.argv[4].split(",")) if len(sys.argv) > 4 else (8, 10)
x = L.live("bob", town, years, False, False, ages, **LAW[arm])
y = np.load(OUT / f"bob-{arm}_{town}.npz")
n = len(x["R"]["act"])
print(arm, town, "the same life as before:", bool(np.array_equal(x["R"]["act"], y["act"][:n])), flush=True)
for r in x["rows"]:
    q = r.get("exam home")
    if q:
        m = {k: round(float(np.mean([v[k] for v in q])), 3) for k in ("empty", "back", "front", "real", "truth", "plate", "place")}
        print(arm, town, r["age"], json.dumps(m), "first", {a: sum(v["first"] == a for v in q) for a in {v["first"] for v in q}}, "with bread", {a: sum(v["then"] == a for v in q) for a in {v["then"] for v in q}}, flush=True)
