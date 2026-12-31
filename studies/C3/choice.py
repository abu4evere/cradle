"""What wins inside him when he is hungry, holds bread and does not bite?   python studies/C3/choice.py town years
The same life again (same numbers, nothing added to him); at such moments his own scores are written down: with the pull of curiosity, and once more as if nothing pulled.
A look afterwards (31 December 2026), no line was written for it."""
import json, sys
sys.path[:0] = ["D:/cradle", "D:/mindlab", "D:/cradle/studies/C3"]
import numpy as np
import life as L

town, years, log = int(sys.argv[1]), float(sys.argv[2]), []
make = L.brain


def brain(t):
    ag = make(t)
    def plan(z, n, emb, model, value, needs, pull, cfg, rng):
        b = np.array([pull(a) for a in range(n)])
        full = ag.scores(z, needs, b)
        calls = ag.calls
        if ag.attached[0].me.load == "bread" and needs[0] > .3:
            me, tw = ag.attached[0].me, ag.attached[0].town
            log.append([round(tw.age(me), 2), float(needs[0]), *full.round(4).tolist(), *b.round(4).tolist(), *ag.scores(z, needs, np.zeros(n)).round(4).tolist()])
        ties = np.flatnonzero(full == full.max())
        return int(ties[0] if len(ties) == 1 else ties[int(rng.integers(len(ties)))]), calls
    old = ag.attach
    ag.attach = lambda body: (setattr(ag, "attached", [body]), old(body))[1]
    ag.plan_fn = plan
    return ag


L.brain = brain
x = L.live("bob", town, years, False, False)
y = np.load(L.OUT / f"bob_{town}.npz")
n = len(x["R"]["act"])
print(town, "the same life as before:", bool(np.array_equal(x["R"]["act"], y["act"][:n])), "moments", len(log), flush=True)
json.dump(log, open(L.OUT / f"choice_{town}.json", "w"))
