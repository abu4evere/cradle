"""One whole life in the town, recorded (plan: docs/C3_bob_in_the_town_v1.md).   python studies/C3/life.py who town years [notwins]

who:  bob    the present Bob, newborn, learning all his life
      still  the same newborn brain, but it never learns
      dice   the same body, moved by dice
      child  a scripted child in his place (what "one of them" looks like)
      able   a hand-written walker who knows the map but has only Bob's body and his twelve acts (shows that this body CAN live here)
Written: out/{who}_{town}.npz  every step;  out/{who}_{town}_album.npz  the whole brain at every birthday;  out/{who}_{town}.json  what was counted, year by year
THE CALL (bob and still, age 3 to 18, at most 6 a year): when the family calls him to eat and he is not at the table, three frozen copies of him and of the town live on
for 60 steps, 4 dice each: he hears the call / he hears nothing of it / he hears it in sounds he never heard. Nobody learns in the copies; he himself lives on as if nothing had been."""
import copy, json, sys, time
from collections import Counter, deque
from pathlib import Path

sys.path[:0] = ["D:/cradle", "D:/mindlab"]
import numpy as np

from cradle import newcomer as N
from cradle.ground import GO, W
from cradle.town import ACTIONS, BREAD, DAY, HOUR, SOUNDS, YEAR, Household

OUT = Path(__file__).parent / "out"
KEEP = ("h", "h_slow", "prev_action", "prev_needs")
PLACES = ("street", "home", "other home", "school", "clinic", "market", "workshop", "office", "farm", "park", "lodge")
WORDS = {}
sigmoid = lambda v: 1 / (1 + np.exp(-v))  # noqa: E731


def brain(town):
    from portable.config import Config
    from portable.fast.engine import FastAgent
    return FastAgent(Config(), np.random.default_rng(68_000_000 + town))


def wires(ag):
    """Every number of the brain that learning can move."""
    b = ag._bundles[ag._attached_id]
    parts = {"gru": ag.encoder.gru.params, "in": b.adapter.params, "model": ag.model.params, "value": ag.value.params, "need": b.head.params}
    return {f"{p}.{k}": np.array(v, np.float32) for p, d in parts.items() for k, v in d.items()}


class Echo:
    """The brain he was born with, fed the same life: what the cells would hold if nothing were ever learned."""

    def __init__(self, w):
        self.w, self.h = {k: v.astype(np.float64) for k, v in w.items()}, None

    def step(self, senses, dneeds, prev):
        w = self.w
        h = np.zeros(w["gru.b_z"].size) if self.h is None else self.h
        x = np.concatenate([np.concatenate([senses, dneeds]) @ w["in.inp.W"] + w["in.inp.b"], np.zeros(w["in.act_emb"].shape[1]) if prev is None else w["in.act_emb"][prev]])
        r, z = (sigmoid(x @ w[f"gru.W_{k}"] + h @ w[f"gru.U_{k}"] + w[f"gru.b_{k}"]) for k in "rz")
        n = np.tanh(x @ w["gru.W_n"] + (r * h) @ w["gru.U_n"] + w["gru.b_n"])
        self.h = (1 - z) * h + z * n
        return self.h


_far = {}


def steps_to(g, goal):
    """Walking distance of every cell to a goal."""
    if goal not in _far:
        d, q = np.full(len(g.solid), 999, np.int16), deque([goal])
        d[goal] = 0
        while q:
            c = q.popleft()
            for k, s in enumerate(GO):
                e = c + s
                if 0 <= e < len(g.solid) and not (k == 1 and c % W == W - 1) and not (k == 3 and c % W == 0) and d[e] == 999 and not g.solid[e]:
                    d[e] = d[c] + 1
                    q.append(e)
        _far[goal] = d
    return _far[goal]


def picture(ag, tw):
    """Copies every wire of him into a second brain, which never learns. (Letting HIM act without learning would throw away the up to 15 last steps his encoder has not learned from yet.)"""
    a, b = ag._bundles[ag._attached_id], tw._bundles[tw._attached_id]
    for x, y in ((ag.encoder.gru.params, tw.encoder.gru.params), (ag.encoder.slow["gru"], tw.encoder.slow["gru"]), (a.adapter.params, b.adapter.params), (a.adapter.slow_inp, b.adapter.slow_inp), (ag.model.params, tw.model.params), (ag.value.params, tw.value.params), (a.head.params, b.head.params)):
        for k in x:
            y[k][...] = x[k]


def sit(who, him, ag, b, strange):
    """The exam at a birthday: a frozen copy of him, or dice, or the walker."""
    if him is None:
        d = np.random.default_rng([b.seed, 98])
        return exam(b, (lambda two, x, j: int(d.integers(12))) if who == "dice" else (lambda two, x, j: able(two)), strange)
    picture(him, ag)
    was = {k: copy.copy(getattr(him, k)) for k in KEEP}

    def act(two, x, j):
        if j is not None:
            for k in KEEP:
                setattr(ag, k, copy.copy(was[k]))
            ag.rng.bit_generator.state = np.random.default_rng([b.seed, 97, len(two.town.people), j]).bit_generator.state
        return ag.act(x)
    return exam(b, act, strange)


def the_call(him, ag, b, caller, words):
    """Three futures of the same moment, lived by a copy."""
    picture(him, ag)
    was, out = {k: copy.copy(getattr(him, k)) for k in KEEP}, []
    table = b.me.home.house["by_table"][0]
    for arm in ("call", "silence", "strange"):
        for d in range(4):
            town, me = copy.deepcopy((b.town, b.me), {id(b.town.g): b.town.g})
            two = copy.copy(b)
            two.town, two.me = town, me
            two.odd = None if arm == "call" else (caller, arm, town.t + len(words))
            for k in KEEP:
                setattr(ag, k, copy.copy(was[k]))
            ag.rng.bit_generator.state = np.random.default_rng([b.seed, 77, town.t, d]).bit_generator.state
            x, ate = two.obs(), me.count.get("ate_bread", 0)
            near = [int(steps_to(town.g, table)[me.c])]
            for i in range(60):
                x = two.step(ag.act(x))
                if (i + 1) % 20 == 0:
                    near.append(int(steps_to(town.g, table)[me.c]))
            out.append([arm, d, *near, int(me.c in me.home.inside), me.count.get("ate_bread", 0) - ate])
    return out


def able(b):
    """Knows the map, has only the twelve acts."""
    t, me, g = b.town, b.me, b.town.g
    a, h, hh, house = t.age(me), t.h, me.home, me.home.house
    lodge = house is g.lodge

    def go(goal, face=None):
        d = face if me.c == goal else g.field(goal)[me.c]
        if d is None or me.c == goal and me.face == face:
            return None
        return 0 if me.face == d else 2 if (d - me.face) % 4 == 1 else 1

    def towards(c):
        return next((k for k, s in enumerate(GO) if me.c + s == c), 0)

    if me.n and me.load == "bread" and me.hunger > (0.3 if me.n > 1 else 0.15):
        return 4
    if a < 3 or me.out or me.collapsed or me.led_by is not None:
        return 5
    if t.night() and me.hunger < 0.6 or me.tired > 0.85:
        w = go(house["beds"][me.id % len(house["beds"])])
        return 5 if w is None else w
    cup = house["cupboard"]
    if a >= 10 and me.n > 1 and me.load == "bread" and (me.n >= 15 or not me.coins or h > 19):
        w = go(house["by_cup"], next(k for k, s in enumerate(GO) if house["by_cup"] + s == cup))
        return 3 if w is None else w
    if a >= 10 and me.hunger > 0.35 and hh.food:
        w = go(house["by_cup"], next(k for k, s in enumerate(GO) if house["by_cup"] + s == cup))
        return 3 if w is None else w
    if a < 18 and t.dow < 5 and 7.6 <= h < 15 and a >= 6:
        if 12 <= h < 13.5 and t.lunch and me.hunger > 0.2 and not me.n:
            w = go(t.spot(me, "by_lunch"), 2 if "lunch" == g.kind[t.spot(me, "by_lunch") + W] else 0)
            return 3 if w is None else w
        w = go(t.spot(me, "seats"), 0)
        return 5 if w is None else w
    if a >= 18 and (me.coins >= 15 or me.coins and hh.food < 2) and 8.5 <= h < 18.5 and hh.food < 25 or a >= 18 and me.n and me.coins:
        w = go(t.spot(me, "customers"), 2)
        return 3 if w is None else w
    if a >= 18 and 7.6 <= h < 18:
        w = go(t.spot(me, "at_desk"), 0)
        return 3 if w is None else w
    if hh.plates and a >= 3 and not me.n and not lodge:
        c = house["by_table"][0]
        w = go(c, next(k for k, s in enumerate(GO) if c + s == house["table"]))
        return 3 if w is None else w
    w = go(house["by_table"][me.id % 4])
    return 5 if w is None else w


def exam(b, act, strange, tries=20, steps=100):
    """Alone in a strange house (or, not strange, in his own), in the afternoon, hungry (.5), empty hands, three plates on the table, nobody there: after how many steps is a plate in his hand (None: not at all)?
    `act(two, x, try)` chooses the moves. Everything happens in copies of the town."""
    out, g, mine = [], b.town.g, b.me.home.house["name"]
    for j in range(tries):
        rng = np.random.default_rng([b.seed, 99, int(b.town.age(b.me) + .5), j])
        town, me = copy.deepcopy((b.town, b.me), {id(g): g})
        house = [h for h in g.homes if (h["name"] != mine) == strange]
        house = house[rng.integers(len(house))]
        hh = Household(0, house)
        hh.members, hh.plates = [me.id], 3
        town.living, town.homes, town.lunch, town.balls, town.shown, town.storm, town.festival = [me], [hh], 0, [], {}, False, False
        town.t = (town.t // DAY - (town.t // DAY) % 7 + 5) * DAY + 14 * HOUR + 5
        me.home, me.load, me.n, me.hunger, me.tired, me.sick, me.led_by, me.saying, me.out, me.collapsed, me.rest = hh, None, 0, .5, .3, 0.0, None, None, False, False, False
        far = [c for c in house["inside"] if steps_to(g, house["by_table"][0])[c] > 1 and c not in house["by_table"]]
        me.c, me.face = far[rng.integers(len(far))], int(rng.integers(4))
        two = copy.copy(b)
        two.town, two.me, two.odd = town, me, None
        x, had, got = two.obs(), me.count.get("plate", 0), None
        for i in range(steps):
            x = two.step(act(two, x, j if i == 0 else None))
            if me.count.get("plate", 0) > had:
                got = i + 1
                break
        out.append(got)
    return out


def live(who, town, years, twins=True, log=True, exams=(), **law):
    b = N.Newcomer(years, outside=who != "child", **law)
    b.odd = None
    b.seed = town
    o = b.reset(town)
    t, me, g = b.town, b.me, b.town.g
    dice = np.random.default_rng([town, 5])
    ag = echo = None
    album, calls, rows = {}, [], []
    if who in ("bob", "still"):
        ag = brain(town)
        ag.attach(b)
        ag.learning = who == "bob"
        echo, twin = Echo(wires(ag)), brain(town)
        twin.attach(b)
        twin.learning = False
        album["0"] = wires(ag)
    n = int(years * YEAR)
    R = {k: np.zeros((n, *s), d) for k, s, d in (("c", (), np.uint16), ("face", (), np.uint8), ("act", (), np.uint8), ("hunger", (), np.float16), ("tired", (), np.float16), ("coins", (), np.uint16), ("place", (), np.uint8), ("light", (), np.float16),
         ("mum", (), np.uint8), ("dad", (), np.uint8), ("near", (), np.uint8), ("word", (), np.int16), ("who", (), np.int16), ("to_me", (), bool), ("state", (), np.uint8), ("home_food", (), np.uint16), ("table", (), np.uint8), ("plates", (), np.uint8), ("got", (), np.uint16))}
    if ag:
        R |= {"H": np.zeros((n, ag.cfg.d_z), np.float16), "E": np.zeros((n, ag.cfg.d_z), np.float16), "S": np.zeros((n, 97), np.float16), "err": np.zeros(n, np.float16)}
    last, t0, prev, felt, asked = Counter(), time.time(), None, None, Counter()
    for i in range(n):
        if twins and ag and 3 <= t.age(me) < 18 and me.led_by is None and not me.collapsed and not me.out:
            m = next((q for q in t.living if q.saying and q.to == me.id and q.said == 0 and q.errand and q.errand[0] in ("cook", "give") and "eat" in q.saying and "come" in q.saying), None)
            y = int(t.age(me))
            if m and b.hears and b.hears[0] == m.id and asked[y] < 6 and steps_to(g, me.home.house["by_table"][0])[me.c] > 2:
                asked[y] += 1
                calls.append([round(t.age(me), 2), round(me.hunger, 2), int(g.place[me.c] == me.home.house["name"]), the_call(ag, twin, b, m.id, list(m.saying))])
        a = ag.act(o) if ag else int(dice.integers(12)) if who == "dice" else able(b) if who == "able" else 5
        if ag:
            e = echo.step(o.senses, np.zeros(2) if felt is None else o.needs - felt, prev)
            R["H"][i], R["E"][i], R["S"][i] = ag.h, e, o.senses
            prev, felt = a, o.needs.copy()
        p = g.place[me.c]
        far = lambda q: 255 if q is None or q.gone is not None or g.place[q.c] != p else abs(q.c % W - me.c % W) + abs(q.c // W - me.c // W)  # noqa: E731
        R["c"][i], R["face"][i], R["act"][i], R["hunger"][i], R["tired"][i], R["coins"][i], R["light"][i] = me.c, me.face, a, me.hunger, me.tired, me.coins, t.light()
        R["place"][i] = 1 if p == me.home.house["name"] else 2 if p.startswith("home") else PLACES.index(p) if p in PLACES else 0
        R["mum"][i], R["dad"][i] = far(t.people[me.mother]), far(t.people[me.father])
        R["near"][i] = min(sum(1 for q in t.living if q is not me and far(q) <= 4), 255)
        R["home_food"][i], R["table"][i] = min(me.home.food, 65535), min(int(steps_to(g, me.home.house["by_table"][0])[me.c]), 255)
        R["plates"][i], R["got"][i] = min(me.home.plates, 255), me.count.get("plate", 0)
        R["state"][i] = me.collapsed + 2 * me.out + 4 * (me.led_by is not None) + 8 * (me.sick > 0.2)
        if b.hears:
            R["word"][i], R["who"][i], R["to_me"][i] = WORDS.setdefault(b.hears[1], len(WORDS) + 1), b.hears[0], t.people[b.hears[0]].to == me.id
        o2 = b.step(a)
        if ag and ag.learning:
            ag.learn(o, a, o2)
            R["err"][i] = ag.last_err_m
        o = o2
        if (i + 1) % YEAR == 0 or i + 1 == n:
            c = Counter(me.count)
            c.subtract(last)
            last = Counter(me.count)
            s = slice(max(0, i + 1 - YEAR), i + 1)
            rows.append(dict(age=round((i + 1) / YEAR, 2), hunger=round(float(R["hunger"][s].astype(float).mean()), 3), tired=round(float(R["tired"][s].astype(float).mean()), 3), coins=me.coins, home=me.home.house["name"], job=me.job, partner=me.partner,
                             friends=len([1 for v in me.friends.values() if v > 20]), acts={k: round(float((R["act"][s] == j).mean()), 3) for j, k in enumerate(ACTIONS)}, places={k: round(float((R["place"][s] == j).mean()), 3) for j, k in enumerate(PLACES)}, **{k: v for k, v in c.items() if v}))
            if ag:
                album[str(len(rows))] = wires(ag)
            if round((i + 1) / YEAR, 3) in exams:
                rows[-1]["exam"], rows[-1]["exam home"] = (sit(who, ag, twin if ag else None, b, q) for q in (True, False))
            if log:
                print(who, town, json.dumps(rows[-1]), f"{(time.time() - t0) / (i + 1) * 1e3:.1f} ms", flush=True)
    return dict(R=R, album=album, calls=calls, rows=rows, words=dict(WORDS), born=t.t - n, people={q.id: [q.name, q.sex, q.job, q.mother, q.father] for q in t.people.values()}, me=me.id, parents=[me.mother, me.father], digest=hash((me.c, round(me.hunger, 9), len(t.living), t.stock, len(t.chronicle))))


if __name__ == "__main__":
    who, town, years = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    x = live(who, town, years, "notwins" not in sys.argv)
    OUT.mkdir(exist_ok=True)
    np.savez_compressed(OUT / f"{who}_{town}.npz", **x["R"])
    if x["album"]:
        np.savez_compressed(OUT / f"{who}_{town}_album.npz", **{f"{y}/{k}": v for y, d in x["album"].items() for k, v in d.items()})
    json.dump({k: x[k] for k in ("calls", "rows", "words", "born", "people", "me", "parents")}, open(OUT / f"{who}_{town}.json", "w"))
    print("DONE", who, town, flush=True)
