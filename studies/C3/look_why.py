"""Hungry, bread in hand, free to act: which imagined way wins, and why? why.py towns"""
import sys; sys.path[:0]=["D:/cradle","D:/mindlab","D:/cradle/studies/C3"]
import numpy as np, count as K
from portable.core.imagine import felt
src=open("D:/cradle/studies/C3/look_plate.py").read(); pre=src[:src.index("for t in map")]; exec(pre)
def V(w,z): return float((np.tanh(z@w["value.0.W"]+w["value.0.b"])@w["value.1.W"]+w["value.1.b"])[0])
def paths(w,z,n):
    """his way of planning (beam 3, three steps, 60 looks), keeping the way itself: (score, way, relief part, last guess part)"""
    best={}; calls=0
    def im(node,a):
        z,n,way,acc=node; d=len(way); z1,_=step(w,z[None],a); dn=both(w,z[None],a)[0]; n1=np.clip(n+dn,0,1); acc1=acc+.97**d*10*(felt(n)-felt(n1)); v=.97**(d+1)*V(w,z1[0]); return (z1[0],n1,way+(a,),acc1),acc1+v,v
    fr=[]
    for a in range(12):
        nd,s,v=im((z,n,(),0.),a); calls+=1; fr.append((s,nd)); best[a]=(s,nd[2],nd[3],v)
    fr.sort(key=lambda q:-q[0]); fr=fr[:3]
    for _ in range(2):
        ch=[]
        for s0,nd0 in fr:
            for a in range(12):
                if calls>=60: break
                nd,s,v=im(nd0,a); calls+=1; ch.append((s,nd))
                if s>best[nd[2][0]][0]: best[nd[2][0]]=(s,nd[2],nd[3],v)
        ch.sort(key=lambda q:-q[0]); fr=ch[:3]
    return best
def both(w,z,a):
    e=np.repeat(w["in.act_emb"][[a]],len(z),0); f=(z@w["model.lin_z.W"]+w["model.lin_z.b"])*(e@w["model.lin_a.W"]+w["model.lin_a.b"]); c=np.c_[z,e]
    return f@w["need.lin_on.W"]+w["need.lin_on.b"]+c@w["need.lin_sn.W"]+w["need.lin_sn.b"]
NAMES=("step","left","right","hand","eat","rest","mama","papa","food","hello","no","play")
for t in map(int,sys.argv[1:]):
    x=K.f("bob",t); s,h,dow,age=K.clock("bob",t); al=np.load(f"D:/cradle/studies/C3/out/bob_{t}_album.npz")
    S,A,hu,ti=x["S"].astype(np.float32),x["act"].astype(int),x["hunger"].astype(float),x["tired"].astype(float); N=np.c_[hu,ti]; dN=np.r_[np.zeros((1,2)),np.diff(N,axis=0)]
    ok=(x["state"]&7)==0; br=S[:,92]>0; rng=np.random.default_rng(0); out=[]
    for yr in (6,8,10,12):
        w={k.split("/",1)[1]:al[k].astype(float) for k in al.files if k.startswith(f"{yr}/")}; I=np.flatnonzero(ok&br&(hu>.3)&(age>=yr-1)&(age<yr+1)); I=rng.choice(I,min(40,len(I)),False)
        for i,z in zip(I,code(w,I,S,dN,A)):
            b=paths(w,z,N[i]); win=max(b,key=lambda a:b[a][0]); e=b[4]; r1=10*(felt(N[i])-felt(np.clip(N[i]+both(w,z[None],4)[0],0,1)))
            out.append((win==4, win!=4 and 4 in b[win][1], b[win][0]-e[0], r1, b[win][3]-e[3], b[win][2]-e[2], win))
    o=np.array(out,float); n=o[o[:,0]==0]
    print(t,len(o),"now %.0f, later in the winning way %.0f, never in it %.0f (of 100)"%(100*o[:,0].mean(),100*o[:,1].mean(),100*(1-o[:,0]-o[:,1]).mean()),"| relief he expects of the bite %.2f"%o[:,3].mean(),"| where another move wins: by %.2f; from relief %+.2f, from his guess of what comes after %+.2f"%(np.median(n[:,2]),np.median(n[:,5]),np.median(n[:,4])),"| winners",{NAMES[int(k)]:int(c) for k,c in zip(*np.unique(n[:,6],return_counts=True))},flush=True)
