"""Seen by him, 3 to 13: bread in somebody's hand (its own colour), bread that goes out of a hand he keeps in sight, and how much of it is near his table with a plate gone."""
import sys; sys.path[:0]=["D:/cradle","D:/cradle/studies/C3"]
import numpy as np, count as K
from cradle.newcomer import CARRY
from cradle.ground import Ground, W
g=Ground(); H={h["name"]:h for h in g.homes}; b=np.array(CARRY["bread"],float); R=[]
for t in range(113,125):
    x,y=K.f("bob",t),K.j("bob",t); s,h,dow,age=K.clock("bob",t); S=x["S"].astype(float); ok=(x["state"]&7)==0; pl=x["plates"].astype(int); br=S[:,92]>0; m=ok&(age>=3)&(age<13); home=m&(x["place"]==1)
    dim=(.3+.7*x["light"].astype(float))[:,None]; hold=np.zeros((len(S),9),bool)
    for k in range(9): hold[:,k]=(S[:,8*k]>0)&(np.abs(S[:,8*k+4:8*k+7]-b*dim).max(1)<.03)
    see=hold.any(1); start=np.r_[False,see[1:]&~see[:-1]]
    dp=np.r_[0,np.diff(pl)]; mine=np.r_[False,(x["act"][:-1]==3)&~br[:-1]&br[1:]]; took=(dp<0)&(dp>-4)&~mine
    I=np.flatnonzero(took&home); seen=[(see[i:i+2].any() and not see[i-1]) for i in I]
    R.append(((start&m).sum()/10,(start&home).sum()/10,len(I)/10,sum(seen)/10,(start&home&(age<8)).sum()/5))
R=np.array(R)
for i,n in enumerate(("times a year he sees bread come into sight in somebodys hand","the same, at home","plates taken by others while he is at home","of these: bread appears in a hand he sees, times a year","at home, only 3 to 8, a year")): print(f"{n:70s}{R[:,i].mean():7.1f}",R[:,i].round(1).tolist())
