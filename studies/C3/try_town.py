"""The town alone, nobody from outside: does it work? python studies/C3/try_town.py seed years"""
import sys, time
from collections import Counter
sys.path.insert(0, "D:/cradle")
from cradle.town import DAY, YEAR, Town
seed, years = int(sys.argv[1]), float(sys.argv[2])
t = Town(seed); t0 = time.time()
n = int(years * YEAR)
hung = []; places = Counter()
for i in range(n):
    t.step()
    if i % 97 == 0:
        hung += [p.hunger for p in t.living]
    if (i + 1) % (max(1, int(years / 6)) * YEAR) == 0 or i + 1 == n:
        kids = [p for p in t.living if t.age(p) < 18]
        print(f"year {t.t / YEAR:.0f}: {len(t.living)} people, {len(kids)} under 18, jobs {dict(Counter(p.job for p in t.living if p.job))}, stock {t.stock}, home food {sum(h.food for h in t.homes)}, coins {sum(p.coins for p in t.living)}, "
              f"hunger mean {sum(hung) / len(hung):.2f} over .8 {sum(x > .8 for x in hung) / len(hung):.3f}, collapses {sum(p.count.get('collapsed', 0) for p in t.people.values())}, {(time.time() - t0) / (i + 1) * 1e3:.2f} ms a step", flush=True)
        hung = []
