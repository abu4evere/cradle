"""How rare is the plate for him: how many plates are among his last 5,000 moments, and does he face a laid table when hungry?"""
import sys; sys.path[:0]=["D:/cradle","D:/cradle/studies/C3"]
import numpy as np, count as K
from cradle.ground import Ground, GO
g=Ground(); H={h["name"]:h for h in g.homes}; R=[]
for t in range(113,125):
    x,y=K.f("bob",t),K.j("bob",t); s,h,dow,age=K.clock("bob",t); hu=x["hunger"].astype(float); br=x["S"][:,92]>0; ok=(x["state"]&7)==0; A=x["act"]; pl=x["plates"].astype(int)
    T=H[y["rows"][8]["home"]]["table"]; front=(x["c"].astype(int)+np.array(GO)[x["face"]])==T
    got=np.zeros(len(A),bool); got[:-1]=(A[:-1]==3)&~br[:-1]&br[1:]&front[:-1]&(pl[:-1]>0)
    m=(age>=8)&(age<13); d=np.r_[np.diff(hu),0]; bite=d<-.1
    c=np.cumsum(np.r_[0,got]); b=np.cumsum(np.r_[0,bite]); I=np.flatnonzero(m)[::200]; learnt=lambda q:np.array([q[i]-q[max(0,i-5000)] for i in I]).mean()
    n=np.flatnonzero(got&m); ate=[bite[i+1:i+31].any() for i in n]
    f=m&ok&~br&front&(pl>0); R.append((got[m].sum(),learnt(c),learnt(b),100*np.mean(ate) if len(ate) else np.nan,f.sum(),(f&(hu>.5)).sum(),100*(A[f&(hu>.5)]==3).mean(),100*f[m&ok&~br&(pl>0)&(x["place"]==1)&(hu>.5)].mean()))
R=np.array(R)
for i,n in enumerate(("plates taken 8-13","plates among his last 5000 moments","meals among them","bite within 30 steps after a plate, of 100","moments facing a laid table 8-13","of them very hungry","of those he reaches out, of 100","very hungry, at home, table laid: facing it, of 100")): print(f"{n:55s}{np.nanmean(R[:,i]):8.2f}  ",R[:,i].round(1).tolist())
