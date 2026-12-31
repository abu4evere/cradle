"""The first look: 12 towns, five lives each, at most `workers` at once, at idle priority; finished lives are kept. python studies/C3/run.py workers"""
import os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
env = dict(os.environ, OMP_NUM_THREADS="1")


def one(job):
    who, town = job
    if (HERE / "out" / f"{who}_{town}.json").exists():
        return f"{who} {town} was there"
    for _ in range(3):
        r = subprocess.run([sys.executable, str(HERE / "life.py"), who, str(town), "24"], env=env, capture_output=True, text=True, creationflags=0x40)
        if "DONE" in r.stdout:
            return f"{who} {town} done"
        time.sleep(20)
    return f"{who} {town} FAILED {r.stderr[-600:]}"


if __name__ == "__main__":
    with ThreadPoolExecutor(int(sys.argv[1])) as ex:
        for line in ex.map(one, [(w, t) for t in range(101, 113) for w in ("bob", "still", "dice", "child", "able")]):
            print(time.strftime("%H:%M"), line, flush=True)
    print("ALL DONE", flush=True)
