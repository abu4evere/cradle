"""The lives of the second look: towns 125 to 136, 14 years; finished lives are kept. python studies/C3/run_teach.py workers"""
import os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
env = dict(os.environ, OMP_NUM_THREADS="1")
KINDS = [("bob", "taught"), ("bob", "today"), ("dice", "taught"), ("dice", "today"), ("bob", "placed"), ("bob", "seen"), ("bob", "ghost")]


def one(job):
    who, arm, town = job
    if (HERE / "out_teach" / f"{who}-{arm}_{town}.json").exists():
        return f"{who} {arm} {town} was there"
    for _ in range(3):
        r = subprocess.run([sys.executable, str(HERE / "teach.py"), who, arm, str(town), "14"], env=env, capture_output=True, text=True, creationflags=0x40)
        if "DONE" in r.stdout:
            return f"{who} {arm} {town} done"
        time.sleep(20)
    return f"{who} {arm} {town} FAILED {r.stderr[-600:]}"


if __name__ == "__main__":
    with ThreadPoolExecutor(int(sys.argv[1])) as ex:
        for line in ex.map(one, [(w, a, t) for t in range(125, 137) for w, a in KINDS]):
            print(time.strftime("%H:%M"), line, flush=True)
    print("ALL DONE", flush=True)
