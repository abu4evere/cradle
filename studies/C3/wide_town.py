"""Bob with the wider brain in the town (plan: docs/C3_wide_in_the_town_v1.md). PRACTICE BOBS ONLY. The town, the lessons and the exam are those of teach.py; the brain is every layer twice as wide and nothing else.
  python studies/C3/wide_town.py one WHO ARM TOWN YEARS [OUT] | check | run WORKERS
WHO: wide | bob (today's) | dice; ARM: taught | today"""
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path[:0] = ["D:/cradle", "D:/mindlab", "D:/cradle/studies/C3"]
import numpy as np  # noqa: E402

HERE = Path(__file__).parent
OUT, TOWNS = HERE / "out_wide", range(137, 149)
KINDS = [("wide", "taught"), ("bob", "taught"), ("dice", "taught"), ("wide", "today"), ("bob", "today")]
BIG = dict(d_in=32, d_z=48, d_a=12, hidden=64)  # D:/mindlab/portable/studies/fair_memory/unseen.py


def one(who, arm, town, years, out):
    import life as L
    import teach as T
    from portable.config import Config
    from portable.fast.engine import FastAgent
    if who == "wide":
        L.brain = lambda t: FastAgent(Config(**BIG), np.random.default_rng(68_000_000 + t))
    x = L.live("bob" if who == "wide" else who, town, years, False, True, tuple(a for a in T.EXAMS if a <= years), **T.LAW[arm])
    out.mkdir(exist_ok=True)
    np.savez_compressed(out / f"{who}-{arm}_{town}.npz", **{k: v for k, v in x["R"].items() if k not in ("H", "E", "S")})
    json.dump({k: x[k] for k in ("rows", "words", "born", "people", "me", "parents")}, open(out / f"{who}-{arm}_{town}.json", "w"))


def start(job):
    who, arm, town = job
    if (OUT / f"{who}-{arm}_{town}.json").exists():
        return f"{who} {arm} {town} was there"
    for _ in range(3):
        t0 = time.time()
        r = subprocess.run([sys.executable, str(HERE / "wide_town.py"), "one", who, arm, str(town), "14"], env=dict(os.environ, OMP_NUM_THREADS="1"), capture_output=True, text=True, creationflags=0x40)
        if "DONE" in r.stdout:
            return f"{who} {arm} {town} done {time.time() - t0:.0f} s"
        time.sleep(20)
    return f"{who} {arm} {town} FAILED {r.stderr[-600:]}"


if __name__ == "__main__":
    if sys.argv[1] == "one":
        who, arm, town, years = sys.argv[2], sys.argv[3], int(sys.argv[4]), float(sys.argv[5])
        t0 = time.time()
        one(who, arm, town, years, Path(sys.argv[6]) if len(sys.argv) > 6 else OUT)
        print("DONE", who, arm, town, round(time.time() - t0), "s", flush=True)
    if sys.argv[1] == "run":
        with ThreadPoolExecutor(int(sys.argv[2])) as ex:
            for line in ex.map(start, [(w, a, t) for t in TOWNS for w, a in KINDS]):
                print(time.strftime("%H:%M"), line, flush=True)
        print("ALL DONE", flush=True)
