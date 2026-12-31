import sys; sys.path[:0]=["D:/cradle","D:/cradle/studies/C3"]
import numpy as np, count as K
from cradle.ground import Ground, GO, W
g=Ground(); H={h["name"]:h for h in g.homes}; sig=lambda v:1/(1+np.exp(-v))
def code(w,I,S,dN,A,L=60):
    z=np.zeros((len(I),24))
    for k in range(L,-1,-1):
        j=I-k; q=np.c_[np.c_[S[j],dN[j]]@w["in.inp.W"]+w["in.inp.b"],w["in.act_emb"][A[j-1]]]
        r,u=(sig(q@w[f"gru.W_{c}"]+z@w[f"gru.U_{c}"]+w[f"gru.b_{c}"]) for c in "rz")
        n=np.tanh(q@w["gru.W_n"]+(r*z)@w["gru.U_n"]+w["gru.b_n"]); z=(1-u)*z+u*n
    return z
def step(w,z,a):
    e=np.repeat(w["in.act_emb"][[a]],len(z),0); f=(z@w["model.lin_z.W"]+w["model.lin_z.b"])*(e@w["model.lin_a.W"]+w["model.lin_a.b"]); c=np.c_[z,e]
    return f@w["model.lin_o.W"]+w["model.lin_o.b"]+c@w["model.lin_s.W"]+w["model.lin_s.b"],(f@w["need.lin_on.W"]+w["need.lin_on.b"]+c@w["need.lin_sn.W"]+w["need.lin_sn.b"])[:,0]
for t in map(int,sys.argv[1:]):
    x,y=K.f("bob",t),K.j("bob",t); s,h,dow,age=K.clock("bob",t); al=np.load(f"D:/cradle/studies/C3/out/bob_{t}_album.npz")
    S,A,hu,ti=x["S"].astype(np.float32),x["act"].astype(int),x["hunger"].astype(float),x["tired"].astype(float); N=np.c_[hu,ti]; dN=np.r_[np.zeros((1,2)),np.diff(N,axis=0)]
    ok=(x["state"]&7)==0; br=S[:,92]>0; home=y["rows"][8]["home"]; T=H[home]["table"]; front=(x["c"].astype(int)+np.array(GO)[x["face"]])==T; pl=x["plates"]>0
    m=ok&~br&(age>=8)&(age<13)&(x["place"]==1); F,N0,O=m&front&pl,m&front&~pl,m&~front
    took=sum(r.get("plate",0) for r in y["rows"][8:13]); D=K.j("dice",t)["rows"][8:13]; 
    txt=f"{t} plates taken 8-13 {took} (dice {sum(r.get('plate',0) for r in D)}) | in front of a laid table {F.sum()} steps, takes in {100*(A[F]==3).mean():.0f} of 100, elsewhere {100*(A[O]==3).mean():.0f}; hungry >.3: {100*(A[F&(hu>.3)]==3).mean() if (F&(hu>.3)).any() else np.nan:.0f}"
    rng=np.random.default_rng(0); fi,oi=(rng.choice(np.flatnonzero(q&(hu>.35)),min(250,(q&(hu>.35)).sum()),False) for q in (F,O))
    w={k.split("/",1)[1]:al[k].astype(float) for k in al.files if k.startswith("13/")}; res=[]
    for I in (fi,oi):
        z=code(w,I,S,dN,A); z1,_=step(w,z,3); res.append(step(w,z1,4)[1].mean()); z2,_=step(w,z,2); res.append(step(w,z2,4)[1].mean())
    print(txt,"| brain at 13 expects of take-then-bite: laid table %+.3f, elsewhere %+.3f; of turn-then-bite: %+.3f, %+.3f (really -.35, 0; 0, 0)"%(res[0],res[2],res[1],res[3]),flush=True)
