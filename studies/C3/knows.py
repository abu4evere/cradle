"""Does the brain of each birthday expect that biting fills him when bread is in his hand, and not when the hand is empty? knows.py town"""
import sys; sys.path[:0]=["D:/cradle","D:/cradle/studies/C3"]
import numpy as np, count as K
t=int(sys.argv[1]); x=K.f("bob",t); s,h,dow,age=K.clock("bob",t); al=np.load(f"D:/cradle/studies/C3/out/bob_{t}_album.npz")
S,A,hu,ti=x["S"].astype(np.float32),x["act"].astype(int),x["hunger"].astype(float),x["tired"].astype(float)
N=np.c_[hu,ti]; dN=np.r_[np.zeros((1,2)),np.diff(N,axis=0)]; ok=(x["state"]&7)==0; br=S[:,92]>0; rng=np.random.default_rng(0)
base=ok&(age>=3)&(age<13)&(hu>.35)&(np.arange(len(A))>100)
B,E=np.flatnonzero(base&br),np.flatnonzero(base&~br&(x["place"]==1))
B,E=(rng.choice(q,min(500,len(q)),False) for q in (B,E)); I=np.r_[B,E]; y=np.r_[np.ones(len(B),bool),np.zeros(len(E),bool)]
sig=lambda v:1/(1+np.exp(-v))
def code(w,I,L=60):
    z=np.zeros((len(I),24))
    for k in range(L,-1,-1):
        j=I-k; q=np.c_[np.c_[S[j],dN[j]]@w["in.inp.W"]+w["in.inp.b"],w["in.act_emb"][A[j-1]]]
        r,u=(sig(q@w[f"gru.W_{c}"]+z@w[f"gru.U_{c}"]+w[f"gru.b_{c}"]) for c in "rz")
        n=np.tanh(q@w["gru.W_n"]+(r*z)@w["gru.U_n"]+w["gru.b_n"]); z=(1-u)*z+u*n
    return z
def expect(w,z,a):
    e=np.repeat(w["in.act_emb"][[a]],len(z),0); f=(z@w["model.lin_z.W"]+w["model.lin_z.b"])*(e@w["model.lin_a.W"]+w["model.lin_a.b"])
    return (f@w["need.lin_on.W"]+w["need.lin_on.b"]+np.c_[z,e]@w["need.lin_sn.W"]+w["need.lin_sn.b"])[:,0]
nxt=np.r_[hu[1:],hu[-1]]-hu; m=ok&(age>=3)&(age<13)&(hu>.35)&(A==4)
print(t,"moments",len(B),len(E),"| what a bite REALLY does to hunger: bread %.3f (%d), empty %.3f"%(nxt[m&br].mean(),(m&br).sum(),nxt[m&~br].mean()))
for yr in (3,4,5,6,8,10,11,12):
    w={k.split("/",1)[1]:al[k].astype(float) for k in al.files if k.startswith(f"{yr}/")}
    F=age[I]>=yr; z=code(w,I[F]); e=expect(w,z,4); y=np.r_[np.ones(len(B),bool),np.zeros(len(E),bool)][F]; print("   only moments he has not lived yet:",int(y.sum()),end=" ") 
    # check of the reader itself: the cells computed here against the recorded ones, in the days after that birthday
    print(f"  brain at {yr:2d}: expects of a bite with bread {e[y].mean():+.3f}, empty {e[~y].mean():+.3f}; tells bread from empty by it {K.auc(-e,y):.2f}; a straight line reads 'bread in hand' from his cells {K.read(z,y,np.arange(len(y))%2==0,np.arange(len(y))%2==1):.2f}")
j=np.flatnonzero((age>=5)&(age<5.02))[70:130]; w={k.split("/",1)[1]:al[k].astype(float) for k in al.files if k.startswith("5/")}
print("  reader check: cells here against recorded, biggest / mean difference",round(float(np.abs(code(w,j)-x["H"][j]).max()),3),round(float(np.abs(code(w,j)-x["H"][j]).mean()),3))
