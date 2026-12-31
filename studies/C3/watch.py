"""Records some whole days of one Bob's life in the town, to be watched (viewer/town.html). Only for looking; the life is the very one of life.py (same town, same dice).
python studies/C3/watch.py record town      writes out/watch_{town}.json
python studies/C3/watch.py page town        puts it into viewer/town_{town}.html"""
import json, sys, time
from pathlib import Path
sys.path[:0] = ["D:/cradle", "D:/mindlab", "D:/cradle/studies/C3"]
import numpy as np
import life as L
from cradle import newcomer as N
from cradle.ground import GO, H, W
from cradle.town import ACTIONS, DAY, YEAR

AGES = (0.1, 1.5, 3.5, 7, 9, 13, 17, 18.1, 21, 23.7)
HEX = "0123456789abcdefghijklmnopqrstuvwxyz"


def state(p):
    return 5 if p.collapsed else 4 if p.out or p.rest and p.what == "sleep" else 3 if p.led_by is not None else 2 if p.load == "crop" and p.n else 1 if p.load == "bread" and p.n else 0


def record(town, years=24.0):
    b = N.Newcomer(years)
    b.seed = town
    o = b.reset(town)
    t, me, g = b.town, b.me, b.town.g
    ag = L.brain(town)
    ag.attach(b)
    born, starts, days, cur, x = t.t, [], [], None, None
    for a in AGES:
        s = (born + int(a * YEAR) + DAY - 1) // DAY * DAY
        while (s // DAY) % 7 >= 5:
            s += DAY
        if s + DAY <= born + int(years * YEAR):
            starts.append(s)
    while not o.done:
        T = t.t
        if T in starts:
            cur = T
            ppl = {p.id: p for p in t.living}
            ripe = {c for c, w in t.ripe.items() if w <= T}
            x = dict(age=round(t.age(me), 2), dow=t.dow, weather="", people=[[p.id, p.name, round(t.age(p), 1), p.sex, p.job or p.role, p.home.house["name"], [int(255 * v) for v in N._clothes(p)], p.c] for p in t.living],
                     way={p.id: [] for p in t.living}, jumps=[], state=[], ripe=sorted(ripe), ripes=[], balls=[], said=[], face=[], act=[], cells=[], hunger=[], tired=[], hears=[], light=[], family=[me.mother, me.father, *[c for c in t.people[me.mother].children if c != me.id]])
            pos, st, balls, said = {i: p.c for i, p in ppl.items()}, {}, None, len(t.said)
            pos = dict(pos)
        a = ag.act(o)
        if cur is not None:
            k = T - cur
            x["face"].append(str(me.face)), x["act"].append(HEX[a]), x["cells"].append("".join(HEX[int(round((min(max(v, -1), 1) + 1) * 17.5))] for v in ag.h))
            x["hears"].append(b.hears and [b.hears[0], b.hears[1]])
            if k % 5 == 0:
                x["hunger"].append(round(me.hunger, 2)), x["tired"].append(round(me.tired, 2)), x["light"].append(round(t.light(), 2))
        o2 = b.step(a)
        ag.learn(o, a, o2)
        o = o2
        if cur is not None:
            k = T - cur
            if k == 0:                                                      # the day's weather is known only after its first step
                x["weather"] = "festival" if t.festival else "storm" if t.storm else ""
            for i, p in ppl.items():
                d = p.c - pos[i]
                if p.gone is None and d in GO:
                    x["way"][i].append("nesw"[GO.index(d)])
                elif d == 0 or p.gone is not None:
                    x["way"][i].append(".")
                else:
                    x["way"][i].append("j")
                    x["jumps"] += [k, i, p.c]
                pos[i] = p.c
                s = 6 if p.gone is not None else state(p)
                if st.get(i, 0) != s:
                    x["state"] += [k, i, s]
                    st[i] = s
            now = {c for c, w in t.ripe.items() if w <= t.t}
            x["ripes"] += [v for c in sorted(now ^ ripe) for v in (k, c, int(c in now))]
            ripe = now
            q = [z[0] for z in t.balls]
            if q != balls:
                x["balls"].append([k, *q])
                balls = q
            x["said"] += [[k, w[1], w[2], w[3]] for w in t.said if w[0] == T]
            if k == DAY - 1:
                x["way"] = {i: "".join(v) for i, v in x["way"].items()}
                x["face"], x["act"], x["cells"] = "".join(x["face"]), "".join(x["act"]), "".join(x["cells"])
                days.append(x)
                cur = None
                print(time.strftime("%H:%M"), "a day at", x["age"], flush=True)
    G = dict(W=W, H=H, solid="".join("1" if v else "0" for v in g.solid), look=[c and [int(255 * v) for v in c] for c in g.look], kind=list(g.kind), place=list(g.place))
    json.dump(dict(town=town, me=me.id, name=me.name, acts=ACTIONS, ground=G, days=days, digest=[me.c, round(me.hunger, 6), me.coins, len(t.chronicle)]), open(L.OUT / f"watch_{town}.json", "w"), separators=(",", ":"))


def page(town):
    root = Path("D:/cradle")
    d = json.load(open(L.OUT / f"watch_{town}.json"))
    from cradle.ground import Ground
    d["ground"]["homes"] = {h["name"]: [h["door"] % W, min(c // W for c in h["inside"]) - 1] for h in Ground().homes}
    y = L.OUT / f"bob_{town}.json"
    if y.exists():
        d["rows"] = json.load(open(y))["rows"]
        alb = np.load(L.OUT / f"bob_{town}_album.npz")
        W_ = lambda q: np.concatenate([alb[k].ravel() for k in sorted(alb.files) if k.startswith(f"{q}/")])  # noqa: E731
        n = len(d["rows"])
        d["moved"] = [round(float(np.linalg.norm(W_(q) - W_(q - 1)) / np.linalg.norm(W_(0))), 3) for q in range(1, n + 1)]
    s = (root / "viewer" / "town.html").read_text(encoding="utf-8").replace("/*DATA*/null", json.dumps(d, separators=(",", ":")))
    (root / "viewer").mkdir(exist_ok=True)
    (root / "viewer" / f"town_{town}.html").write_text(s, encoding="utf-8")
    print(round(len(s) / 1e6, 2), "MB")


if __name__ == "__main__":
    {"record": record, "page": page}[sys.argv[1]](int(sys.argv[2]))
