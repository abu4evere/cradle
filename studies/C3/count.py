"""Counts the lives of C3 as the plan says. python studies/C3/count.py lines | brain | life"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np

OUT, TOWNS, DAY, YEAR = Path(__file__).parent / "out", range(101, 113), 720, 7200
f = lambda who, t: np.load(OUT / f"{who}_{t}.npz")  # noqa: E731
j = lambda who, t: json.load(open(OUT / f"{who}_{t}.json"))  # noqa: E731


def clock(who, t):
    b = j(who, t)["born"]
    n = len(f(who, t)["act"])
    s = b + np.arange(n)
    return s, (s % DAY) / 30, (s // DAY) % 7, np.arange(n) / YEAR


def one(who, t):
    """The numbers of one life."""
    x, y = f(who, t), j(who, t)
    s, h, dow, age = clock(who, t)
    st, act, light = x["state"], x["act"], x["light"].astype(float)
    free = (st & 7) == 0
    out = {}
    m = free & (age >= 1) & (age < 3)
    out["near"] = float((x["mum"][m] <= 3).mean())
    m = free & (age >= 3)
    out["night"] = float((act[m & (light < .3)] == 5).mean() - (act[m & (light >= .3)] == 5).mean())
    m = free & (age >= 8) & (age < 18) & (dow < 5) & (h >= 9) & (h < 15)
    out["school"] = float((x["place"][m] == 3).mean())
    m = free & (age >= 12) & (age < 18) & (h >= 20) & (h < 22)
    out["evening home"] = float((x["place"][m] == 1).mean())
    r = [q for q in y["rows"] if q["age"] > 18]
    g = lambda k, rows=r: sum(q.get(k, 0) for q in rows)  # noqa: E731
    out["bought"], out["earned"], out["falls 18-24"] = g("bought") / 60, g("earned") / 60, g("collapsed") / 6
    kids = [q for q in y["rows"] if q["age"] <= 18]
    out["falls 0-18"], out["hunger 0-18"], out["hunger 18-24"] = g("collapsed", kids) / 18, float(np.mean([q["hunger"] for q in kids])), float(np.mean([q["hunger"] for q in r]))
    out["eaten 18-24"] = (g("ate_bread") + g("ate_crop")) / 60
    out["talk"] = float(x["to_me"].mean() * DAY)
    if who in ("bob", "still") and y["calls"]:
        d = {a: [] for a in ("call", "silence", "strange")}
        for c in y["calls"]:
            for a in d:
                d[a].append(np.mean([q[2] - q[5] for q in c[3] if q[0] == a]))
        out["call-silence"], out["call-strange"], out["calls"] = float(np.mean(np.subtract(d["call"], d["silence"]))), float(np.mean(np.subtract(d["call"], d["strange"]))), len(y["calls"])
    return out


def ci(d, seed=0):
    d = np.asarray(d, float)
    k = np.random.default_rng(seed).integers(len(d), size=(20000, len(d)))
    return d.mean(), *np.percentile(d[k].mean(1), [2.5, 97.5])


def lines():
    A = {w: [one(w, t) for t in TOWNS] for w in ("bob", "still", "dice", "child", "able")}
    keys = [k for k in A["bob"][0]]
    print(f"{'':16s}" + "".join(f"{w:>10s}" for w in A) + "   bob-still [95%]                bob-dice [95%]")
    for k in keys:
        v = {w: [q.get(k, np.nan) for q in A[w]] for w in A}
        s = f"{k:16s}" + "".join(f"{np.nanmean(v[w]) if not np.isnan(v[w]).all() else np.nan:10.3f}" for w in A)
        for w in ("still", "dice"):
            if not np.isnan(v[w]).any() and not np.isnan(v["bob"]).any():
                s += "   {:+.3f} [{:+.3f}, {:+.3f}]".format(*ci(np.subtract(v["bob"], v[w])))
        print(s)
    for k in ("call-silence", "call-strange"):
        for w in ("bob", "still"):
            v = [q[k] for q in A[w] if k in q]
            print(f"{w} {k}: " + "{:+.2f} steps nearer [{:+.2f}, {:+.2f}]".format(*ci(v)), len(v), "towns")


def auc(score, y):
    n1, n0 = int(y.sum()), int((~y).sum())
    if n1 < 20 or n0 < 20:
        return np.nan
    r = np.empty(len(score))
    o = np.argsort(score, kind="stable")
    r[o] = np.arange(len(score))
    return float((r[y].sum() - n1 * (n1 - 1) / 2) / (n1 * n0))


def read(X, y, train, test):
    X = np.nan_to_num(X.astype(np.float64))
    m, d = X[train].mean(0), X[train].std(0) + 1e-6
    A = np.c_[(X - m) / d, np.ones(len(X))]
    P, q = A[train], y[train].astype(float)
    w = np.linalg.solve(P.T @ P + 10 * np.eye(A.shape[1]), P.T @ (q - q.mean()))
    return auc(A[test] @ w, y[test])


def brain_of(t, who="bob"):
    x, y = f(who, t), j(who, t)
    s, h, dow, age = clock(who, t)
    H, E, S = x["H"], x["E"], x["S"]
    word, known, seen = x["word"], np.zeros(len(age), bool), {}
    for i in np.flatnonzero(word):
        w = int(word[i])
        seen[w] = seen.get(w, 0) + 1
        known[i] = seen[w] > 50
    fell = np.diff(x["hunger"].astype(float), append=x["hunger"][-1]) < -.05
    after = np.convolve(fell, np.ones(30), "full")[:0:-1] if False else np.array(np.lib.stride_tricks.sliding_window_view(np.r_[fell, np.zeros(30, bool)], 30)[1:len(fell) + 1].any(1))
    what = {"mother near": x["mum"] <= 3, "night": x["light"].astype(float) < .3, "in my house": x["place"] == 1, "known word": known, "food within 30": after}
    ok, day, out = (x["state"] & 7) == 0, s // DAY, {}
    for yr in range(int(round(age[-1]))):
        m = ok & (age >= yr) & (age < yr + 1)
        tr, te = m & (day % 2 == 1), m & (day % 2 == 0)
        out[yr] = {k: [read(X, v, tr, te) if v[tr].sum() > 20 and (~v[tr]).sum() > 20 else np.nan for X in (H, E, S)] for k, v in what.items()}
    alb = np.load(OUT / f"{who}_{t}_album.npz")
    W = lambda q, p: np.concatenate([alb[k].ravel() for k in sorted(alb.files) if k.startswith(f"{q}/{p}")])  # noqa: E731
    move = {p: [[float(np.linalg.norm(W(q, p) - W(0, p)) / np.linalg.norm(W(0, p))), float(np.linalg.norm(W(q, p) - W(q - 1, p)) / np.linalg.norm(W(0, p)))] for q in range(1, int(round(age[-1])) + 1)] for p in ("gru", "in", "model", "value", "need")}
    return out, move


def brain():
    with ProcessPoolExecutor(2) as ex:
        A = list(ex.map(brain_of, TOWNS))
    json.dump(A, open(OUT / "brain_bob.json", "w"))
    bands = {"0-3": range(3), "3-8": range(3, 8), "8-18": range(8, 18), "18-24": range(18, 24)}
    print("How well a straight line reads it from: his cells | the echo (never learned) | his senses now   (0.5 = nothing, 1 = perfectly)")
    for k in A[0][0][0]:
        for b, yr in bands.items():
            v = np.array([np.nanmean([o[y][k] for y in yr], 0) for o, _ in A])
            v = v[~np.isnan(v).any(1)]
            if len(v) > 2:
                print(f"{k:15s} {b:6s} {v[:, 0].mean():.3f} | {v[:, 1].mean():.3f} | {v[:, 2].mean():.3f}   cells-echo {{:+.3f}} [{{:+.3f}}, {{:+.3f}}]   cells-senses {{:+.3f}} [{{:+.3f}}, {{:+.3f}}]  ({len(v)} towns)".format(*ci(v[:, 0] - v[:, 1]), *ci(v[:, 0] - v[:, 2])))
    print("\nHow far the wiring moved in each year of life (share of its size at birth), middle of the towns")
    for p in A[0][1]:
        v = np.array([m[p] for _, m in A])
        print(f"{p:6s} in the year " + " ".join(f"{q:.2f}" for q in np.median(v[:, :, 1], 0)) + f" | from birth at 24: {np.median(v[:, -1, 0]):.2f}")


if __name__ == "__main__":
    {"lines": lines, "brain": brain}[sys.argv[1]]()
