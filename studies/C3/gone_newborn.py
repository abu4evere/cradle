"""Beside gone.py, made after its count (2 January 2027, 07:01): the first rounds of a newborn in the small room against the rounds after the town, and who had a bread."""
import json, random
import numpy as np
from pathlib import Path
h=Path("D:/cradle/studies/C3/out_plate/gone"); B=range(126,138)
L=lambda a,i: json.loads((h/f"{a}_{i}.json").read_text())
def newborn(r):
    out=[]; new=True
    for x in r["goes"]:
        if x[0]=="":
            if new: out.append(1<=x[3]<=10)
            new=bool(x[5])
    return out
n=[newborn(L("again",i)) for i in B]; print("stretches per Bob",[len(x) for x in n], "ate in the small room",[sum(x[5] for x in L("again",i)["goes"] if x[0]=="") for i in B],"took a plate in go, 10+ steps", [sum(x[3]>0 for x in L("again",i)["goes"] if x[0]=="") for i in B])
ok=[x[1:31] for x in n if len(x)>=31]; N=np.array(ok,float); print("newborn, rounds 1-30 by 5",N.reshape(len(ok),6,5).mean((0,2)).round(2), N.shape)
hit=lambda a,n: np.array([[1<=x[3]<=10 for x in L(a,i)["goes"] if x[0]==n] for i in B],float)
r=random.Random(5)
def ci(d): m=sorted(sum(r.choice(d) for _ in d)/len(d) for _ in range(20000)); return f"{sum(d)/len(d):+.2f} [{m[499]:+.2f}, {m[19499]:+.2f}] above 0: {sum(x>0 for x in d)} of {len(d)}"
W=[k for k,x in enumerate(n) if len(x)>=31]
for a in ("again","first"): print("newborn rounds 11-30 minus",a,"back 11-30",ci(list(N[:,10:].mean(1)-hit(a,"back")[W][:,10:].mean(1))))
print("rounds with a bread", {a+" "+n:round(float(np.mean([m[0] for i in B for m in L(a,i)["marks"][n]])),2) for a in ("again","first") for n in ("town","back")})
