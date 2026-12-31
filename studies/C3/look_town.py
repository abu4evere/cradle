import sys
from collections import Counter
sys.path.insert(0, "D:/cradle")
from cradle.town import DAY, YEAR, Town
from cradle.ground import W
t = Town(int(sys.argv[1]))
days = int(sys.argv[2])
prev = Counter()
for i in range(days * DAY):
    t.step()
    if i % DAY in (150, 200, 250, 330, 395, 470) and i // DAY in (1, 5):
        print(i // DAY, round(t.h, 1), Counter((t.age(p) >= 18, p.what, t.g.place[p.c][:6], p.errand[0] if p.errand else None) for p in t.living).most_common(14))
    if (i + 1) % DAY == 0:
        now = Counter()
        for p in t.people.values(): now.update(p.count)
        d = now - prev; prev = now
        print("day", i // DAY, "stock", t.stock, "home", sum(h.food for h in t.homes), "mean hunger", round(sum(p.hunger for p in t.living) / len(t.living), 2), dict(d), "ripe", sum(v <= t.t for v in t.ripe.values()))
