"""How often does he relive the moment in which the plate came into his hand? The rooms hungry, rare and before once more (keep_room.py's goes, practice brains 66,000,312 to 314 again, only watched); no line.
  python look_relive.py ROOM I"""
import json, sys
sys.path[:0] = ["D:/cradle/studies/C3"]
import keep_room as K
import numpy as np

room, i = sys.argv[1], int(sys.argv[2])
x, when = K.Life(i), []
if room == "before":
    for _ in range(100):
        x.gap()
while x.had < 100:
    s, n = x.steps, x.had
    ate = x.go("")
    if x.had > n:
        when.append(s + x.log[-1][2] - 1)
    if ate and room == "rare":
        x.gap()
m, v, kept = x.him.memory()
w = np.array(when)
other = np.ones(len(m), bool); other[w] = False
late = other.copy(); late[: w[0]] = False
print(json.dumps(dict(room=room, i=i, steps=x.steps, plates=len(w), relived_plate=round(float(m[w].mean()), 2), relived_others=round(float(m[late].mean()), 2), share_of_relived=round(float(m[w].sum() / m.sum()), 4), share_since_first_plate=round(float(m[w].sum() / m[w[0]:].sum()), 4),
                      total=int(m[w].sum()), scorer_plate=round(float(v[w].mean()), 2), still=int(kept[w].sum()), own_goes_from_80=round(float(np.mean([1 <= g[2] <= 10 for g in x.log if g[1] >= 80])), 2))), flush=True)
