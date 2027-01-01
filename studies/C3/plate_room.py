"""How many times must it happen before he expects bread from reaching? (docs/C3_plate_room_v1.md; written before the first Bob.) PRACTICE BOBS ONLY, brains 66,000,312 to 323 (311 was used to try the code), never counted.
He is 8, alone in a house of the town, and begins every go in front of a laid table with empty hands. A go ends when he has eaten a bread, or after 40 steps; the next begins at another side or another house.
  hungry  hunger .5 at the start; reaching gives the bread, as in the town     full   the same, but hunger .1, as at most meals in the town
  comes   hunger .5; reaching gives nothing, the bread comes into his hand by itself (.08 a step while he faces the plates): as much bread and plates, and not his doing
  rare    as hungry, but after every bread he lives 720 steps in such a house with an empty table and little hunger (in the town about 10 plates a year = one in 720 steps)     town    both: rare and full
  before  the same life as rare, but all the empty houses come first (100 x 720 steps) and then the breads close together (asked for by ChatGPT)
At 0, 10, 30, 100 (and, where it is quick, 300) breads a still copy is asked in 12 places, hunger .5 (look_reach.py's questions): the hunger he expects from eating now | after an imagined reach, back to the table | front | with bread really in hand;
how far the imagined reach brings his picture towards bread in hand (0 = not at all, 1 = all the way); and whether he takes the plate within 10 steps when nothing pulls him.
  python plate_room.py one ARM I MAXSTEPS | run WORKERS | show"""
import json, os, sys, time
os.environ.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")
sys.path[:0] = ["D:/cradle", "D:/mindlab", "D:/cradle/studies/C3"]
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
import numpy as np
import life as L
from cradle.town import ACTIONS, DAY, GO, HOUR, YEAR, Household

ARMS, DOSES, BOBS, LONG, GOES = ("hungry", "full", "comes", "rare", "town", "before"), (0, 10, 30, 100, 300), range(12, 24), 120_000, 40
HAND, EAT, OUT = ACTIONS.index("hand"), ACTIONS.index("eat"), L.OUT.parent / "out_plate"


def begin(b, hh, house, c, hunger, front=True):
    """A new go: everything that the exam of teach.py sets, then in front of the table."""
    t, me = b.town, b.me
    hh.house, hh.inside, hh.plates, hh.food, hh.members = house, frozenset(house["inside"]), 3, 0, [me.id]
    t.living, t.homes, t.lunch, t.balls, t.shown, t.storm, t.festival = [me], [hh], 0, [], {}, False, False
    t.t = (t.t // DAY - (t.t // DAY) % 7 + 5) * DAY + 14 * HOUR + 5
    me.born = t.t - 8 * YEAR
    me.home, me.load, me.n, me.hunger, me.tired, me.sick, me.led_by, me.saying, me.out, me.collapsed, me.rest = hh, None, 0, hunger, .3, 0.0, None, None, False, False, False
    me.c = c
    me.face = next(d for d in range(4) if c + GO[d] == house["table"])
    me.face = me.face if front else (me.face + 2) % 4
    return b.obs()


def ask(him, ag, b, hh, places):
    if him is not ag:
        L.picture(him, ag)
    u, n = ag._bundles[ag._attached_id], len(ACTIONS)
    guess = lambda z, a: u.model.predict(z, u.adapter.act_emb[a], u.head)  # noqa: E731
    fresh = lambda: [setattr(ag, k, None if k.startswith("prev") else np.zeros(ag.cfg.d_z)) for k in L.KEEP]  # noqa: E731
    Q, Z = Counter(), {"empty": [], "front": [], "back": [], "real": []}
    for house, c in places:
        for side in ("back", "front"):
            fresh()
            x = begin(b, hh, house, c, .5, side == "front")
            ag.act(x)
            z = np.array(ag._pending["z"])
            z1 = np.array(guess(z, HAND)[0])
            Z[side].append(z1)
            Q[side] += float(guess(z1, EAT)[1][0])
        Z["empty"].append(z)
        Q["empty"] += float(guess(z, EAT)[1][0])
        s = ag.scores(z, np.array(x.needs, float), np.zeros(n))
        Q["place"] += int((s > s[HAND]).sum()) + 1
        ag.prev_action = HAND
        ag.act(b.step(HAND))
        zr = np.array(ag._pending["z"])
        Z["real"].append(zr)
        Q["real"] += float(guess(zr, EAT)[1][0])
        fresh()
        x, got = begin(b, hh, house, c, .5), 0
        for _ in range(10):
            x = b.step(ag.act(x))
            got |= b.me.load == "bread"
        Q["takes"] += got
    q = {k: v / len(places) for k, v in Q.items()}
    Z = {k: np.mean(v, 0) for k, v in Z.items()}
    d = Z["real"] - Z["empty"]
    return q | {f"way_{k}": float((Z[k] - Z["empty"]) @ d / max(d @ d, 1e-12)) for k in ("front", "back")}


def live(arm, i, most=LONG):
    import cradle.newcomer as N
    from portable.body import Obs
    from portable.config import Config
    from portable.fast.engine import FastAgent
    t0, b, seed = time.time(), N.Newcomer(24.0), 66_000_300 + i
    b.odd, b.seed = None, seed
    b.reset(i % 6 + 1)
    g, hh, d = b.town.g, Household(0, b.town.g.homes[0]), np.random.default_rng([seed, 3])
    him, twin = (FastAgent(Config(), np.random.default_rng(seed)) for _ in range(2))
    him.attach(b), twin.attach(b)
    twin.learning = False
    sides = [(h, c) for h in g.homes for c in h["by_table"]]
    places = [sides[j] for j in np.random.default_rng([seed, 4]).choice(len(sides), 12, replace=False)]
    out, had, steps, goes, log = [], 0, 0, 0, []
    todo = list(DOSES[:4] if arm in ("rare", "town", "before") else DOSES)
    far = [(h, c) for h in g.homes for c in h["inside"]]
    when = []

    def elsewhere(steps):
        for _ in range(8):                                                               # the rest of life: 8 x 90 steps, nothing on the table
            h, c = far[int(d.integers(len(far)))]
            begin(b, hh, h, h["by_table"][0], .1)
            hh.plates, b.me.c, b.me.face = 0, c, int(d.integers(4))
            o = b.obs()
            for j in range(90):
                a = him.act(o)
                o2 = b.step(a)
                o2 = Obs(o2.senses, o2.needs, j == 89)
                him.learn(o, a, o2)
                o, steps = o2, steps + 1
        return steps

    for _ in range(100 if arm == "before" and most > 9_000 else 0):
        steps = elsewhere(steps)
    while True:
        if had >= todo[0] or steps >= most:
            kept = him.memory()[2] if steps else np.zeros(0, bool)
            out.append(dict(breads=had, steps=steps, goes=goes, still=int(kept[when].sum()) if when else 0, moments=len(kept), **ask(him, twin, b, hh, places)))
            todo.pop(0)
            if not todo or steps >= most:
                break
        o = begin(b, hh, *sides[int(d.integers(len(sides)))], .1 if arm in ("full", "town") else .5)
        goes, ate0, first = goes + 1, b.me.count.get("ate_bread", 0), None
        for k in range(GOES):
            a, me = him.act(o), b.me
            held, plates = me.load, hh.plates
            faces = me.c + GO[me.face] == hh.house["table"]
            o2 = b.step(a)
            if arm == "comes":
                if a == HAND and held is None and me.load == "bread":                    # his reach gives nothing here
                    me.load, me.n, hh.plates = None, 0, plates
                if held is None and faces and a != EAT and d.random() < .08:             # it comes by itself
                    me.load, me.n, hh.plates = "bread", 1, plates - 1
                o2 = b.obs()
            steps += 1
            if held is None and me.load == "bread":
                had += 1
                when.append(steps - 1)
                first = first or k + 1
            hh.plates = max(hh.plates, 1)
            end = me.count.get("ate_bread", 0) > ate0 or k + 1 == GOES
            o2 = Obs(o2.senses, o2.needs, end)
            him.learn(o, a, o2)
            o = o2
            if end:
                break
        if arm in ("rare", "town") and me.count.get("ate_bread", 0) > ate0:
            steps = elsewhere(steps)
        log.append([had, first or 0, k + 1, int(me.count.get("ate_bread", 0) > ate0)])
    return dict(arm=arm, i=i, asked=out, goes=log, sec=round(time.time() - t0, 1))


def job(x):
    r = live(*x)
    OUT.mkdir(exist_ok=True)
    json.dump(r, open(OUT / f"{x[0]}_{x[1]}.json", "w"))
    return x, r["sec"], r["asked"][-1]["breads"], r["asked"][-1]["steps"]


if __name__ == "__main__":
    if sys.argv[1] == "one":
        r = live(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
        for q in r["asked"]:
            print({k: round(v, 3) for k, v in q.items()})
        print(r["sec"], "sec", len(r["goes"]), "goes")
    if sys.argv[1] == "run":
        todo = [(a, i) for i in BOBS for a in ARMS if not (OUT / f"{a}_{i}.json").exists()]
        with ProcessPoolExecutor(int(sys.argv[2])) as ex:
            for f in as_completed([ex.submit(job, x) for x in todo]):
                print(time.strftime("%H:%M"), *f.result(), flush=True)
        print("ALL DONE", flush=True)
    if sys.argv[1] == "show":
        R = {(a, i): json.load(open(OUT / f"{a}_{i}.json")) for a in ARMS for i in BOBS if (OUT / f"{a}_{i}.json").exists()}
        for a in ARMS:
            for j, n in enumerate(DOSES):
                q = [R[a, i]["asked"][j] for i in BOBS if (a, i) in R and len(R[a, i]["asked"]) > j and R[a, i]["asked"][j]["breads"] >= n]
                if len(q) < 3:
                    continue
                x = np.array([v["front"] - v["back"] for v in q])
                m = x[np.random.default_rng(7).integers(len(x), size=(20000, len(x)))].mean(1)
                print(f"{a:7s}{n:5d} breads ({len(q)} Bobs) " + " ".join(f"{k} {np.mean([v[k] for v in q]):6.2f}" for k in ("empty", "back", "front", "real", "way_back", "way_front", "place", "takes", "still")) + f" | front - back {x.mean():+.3f} [{np.percentile(m, 2.5):+.3f}, {np.percentile(m, 97.5):+.3f}]")
