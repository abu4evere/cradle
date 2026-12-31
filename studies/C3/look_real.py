"""Is waiting really cheap? What his best imagined way promises against what truly came (150 steps, his own discount), in the lives already lived. real.py towns"""
import sys; src=open("D:/cradle/studies/C3/look_why.py").read(); exec(src[:src.index("for t in map(int,sys.argv[1:])")])
f=np.vectorize(lambda a,b: felt(np.array([a,b])))
for t in map(int,sys.argv[1:]):
    x=K.f("bob",t); s,h,dow,age=K.clock("bob",t); al=np.load(f"D:/cradle/studies/C3/out/bob_{t}_album.npz")
    S,A,hu,ti=x["S"].astype(np.float32),x["act"].astype(int),x["hunger"].astype(float),x["tired"].astype(float); N=np.c_[hu,ti]; dN=np.r_[np.zeros((1,2)),np.diff(N,axis=0)]
    ok=(x["state"]&7)==0; br=S[:,92]>0; F=np.array([felt(n) for n in N[(age<13.2)]]); r=10*(F[:-1]-F[1:]); T=len(r); g=.97**np.arange(150)
    rng=np.random.default_rng(1); out=[]
    # every bread held from hungry on: how long until it is eaten, or lost
    held=np.flatnonzero(ok&br&(hu>.35)&(age>=6)&(age<13)); held=held[held<T-160]; W=[]; last=-1
    for i in held:
        if i<=last: continue
        j=i
        while j<T-1 and br[j] and j-i<2000: j+=1
        ate=hu[j]<hu[j-1]-.1; W.append((j-i,ate,hu[j-1])); last=j
    W=np.array(W,float)
    for yr in (6,8,10,12):
        w={k.split("/",1)[1]:al[k].astype(float) for k in al.files if k.startswith(f"{yr}/")}; I=np.flatnonzero(ok&br&(hu>.35)&(age>=yr)&(age<yr+1)); I=I[I<T-160]; I=rng.choice(I,min(40,len(I)),False)
        for i,z in zip(I,code(w,I,S,dN,A)):
            b=paths(w,z,N[i]); win=max(b,key=lambda a:b[a][0]); G=float((r[i:i+150]*g).sum()); out.append((win==4,A[i]==4,b[win][0],b[win][2],b[4][0],float((r[i:i+3]*g[:3]).sum()),G))
    o=np.array(out,float); e,n=o[o[:,1]==1],o[o[:,1]==0]
    print(t,"breads held when hungry",len(W),"eaten %.0f of 100, middle wait %d steps, nine of ten within %d, hunger at the bite %.2f"%(100*W[:,1].mean(),np.median(W[W[:,1]==1,0]),np.quantile(W[W[:,1]==1,0],.9),W[W[:,1]==1,2].mean()),"| did not bite: promised %.2f (relief in 3 steps %.2f), came %.2f (in 3 steps %.2f), bite promised %.2f"%(n[:,2].mean(),n[:,3].mean(),n[:,6].mean(),n[:,5].mean(),n[:,4].mean()),"| bit: promised %.2f came %.2f (n %d)"%(e[:,4].mean(),e[:,6].mean(),len(e)),flush=True)
