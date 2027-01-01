"""Only watching, today's Bob in the rare room once more (practice brains 66,000,312 to 314 again; no line, never counted): do the two ways of helping him have anything to hold on to?
  B  if his lessons were drawn evenly over the kinds of moments, how large a share would the plate moments get? Kinds: the regions he already sorts his moments into for his curiosity (lp.region), and groups of
     his codes (k-means, 16 and 64). Beside it the same kinds dealt out by dice.
  A  is he more surprised about the next moment (his own model's error about the next code) when he comes to a laid table than when he comes into one more empty house?
  python look_kinds.py I [BREADS]"""
import json, sys
sys.path[:0] = ["D:/cradle/studies/C3"]
import keep_room as K
import numpy as np

i, most = int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 100
x = K.Life(i)
him, rec, act, learn = x.him, [], x.him.act, x.him.learn
phase = ["go", 0]


def watch_learn(o, a, o2):
    p = him._pending
    z, r = p["z"].copy(), -1 if p["region"] is None else int(p["region"])
    learn(o, a, o2)
    rec.append((z, r, float(him._errs[0]), phase[0], phase[1], np.array(o.senses, np.float32)))
    phase[1] += 1
    if o2.done:
        phase[1] = 0


him.learn = watch_learn
plates = []
while x.had < most:
    phase[:] = ["go", 0]
    s, n = x.steps, x.had
    ate = x.go("")
    if x.had > n:
        plates.append(s + x.log[-1][2] - 1)
    if ate:
        phase[:] = ["gap", 0]
        x.gap()
m, _, kept = him.memory()
Z, R, E = np.array([r[0] for r in rec]), np.array([r[1] for r in rec]), np.array([r[2] for r in rec])
go, at = np.array([r[3] == "go" for r in rec]), np.array([r[4] for r in rec])
pl = np.zeros(len(rec), bool); pl[plates] = True
have = np.flatnonzero(kept)
S = np.array([r[5] for r in rec])


def told_apart(X, y, d):
    """How well a straight line (least squares, fitted on one half of the kept moments) tells y in the other half: 1 = always, .5 = dice."""
    X = np.c_[(X - X.mean(0)) / (X.std(0) + 1e-6), np.ones(len(X))]
    half = d.random(len(y)) < .5
    w = np.linalg.solve(X[half].T @ (X[half] * np.where(y[half], 1 / max(1, y[half].sum()), 1 / max(1, (~y[half]).sum()))[:, None]) + 1e-4 * np.eye(X.shape[1]), X[half].T @ (np.where(y[half], 1 / max(1, y[half].sum()), -1 / max(1, (~y[half]).sum()))))
    v, q = X[~half] @ w, y[~half]
    return round(float(np.mean(v[q][:, None] > v[~q][None])), 2)



def groups(X, k, d):
    c = X[d.choice(len(X), k, replace=False)]
    for _ in range(25):
        g = ((X[:, None] - c[None]) ** 2).sum(2).argmin(1)
        c = np.array([X[g == j].mean(0) if (g == j).any() else c[j] for j in range(k)])
    return g


def share(g, p):
    """Plate share of a lesson drawn evenly over the kinds that exist, and within a kind evenly."""
    return float(np.mean([p[g == j].mean() for j in np.unique(g)]))


d, p = np.random.default_rng(i), pl[have]
out = dict(i=i, steps=len(rec), kept=len(have), plates_kept=int(p.sum()), base=round(100 * p.mean(), 2), relived_now=round(100 * float(m[pl].sum() / m.sum()), 2), regions=len(np.unique(R[have])),
           his_regions=round(100 * share(R[have], p), 2), groups16=round(100 * share(groups(Z[have], 16, d), p), 2), groups64=round(100 * share(groups(Z[have], 64, d), p), 2), dice64=round(100 * share(d.integers(64, size=len(have)), p), 2),
           senses16=round(100 * share(groups(S[have], 16, d), p), 2), senses64=round(100 * share(groups(S[have], 64, d), p), 2), code_knows_table=told_apart(Z[have], go[have], d), senses_know_table=told_apart(S[have].astype(float), go[have], d),
           code_knows_plate=told_apart(Z[have], p, d), senses_know_plate=told_apart(S[have].astype(float), p, d), go_moments_share=round(100 * go[have].mean(), 2))
late = np.arange(len(rec)) > len(rec) // 2
start = lambda w: [E[j:j + 5].mean() for j in np.flatnonzero(w & late & (at == 0))]
a, b = np.array(start(go)), np.array(start(~go))
out.update(surprise_table=round(float(a.mean()), 4), surprise_empty=round(float(b.mean()), 4), surprise_rest=round(float(E[late & ~go & (at > 20)].mean()), 4), surprise_plate=round(float(E[pl & late].mean()), 4),
           table_above_empty=round(float(np.mean(a[:, None] > b[None])), 2))
print(json.dumps(out), flush=True)
