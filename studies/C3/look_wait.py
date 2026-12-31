import sys; src=open("D:/cradle/studies/C3/look_why.py").read(); exec(src[:src.index("for t in map(int,sys.argv[1:])")])
out=[]
for t in range(113,125):
    x=K.f("bob",t); s,h,dow,age=K.clock("bob",t); al=np.load(f"D:/cradle/studies/C3/out/bob_{t}_album.npz")
    S,A,hu,ti=x["S"].astype(np.float32),x["act"].astype(int),x["hunger"].astype(float),x["tired"].astype(float); N=np.c_[hu,ti]; dN=np.r_[np.zeros((1,2)),np.diff(N,axis=0)]
    ok=(x["state"]&7)==0; br=S[:,92]>0; rng=np.random.default_rng(0); L=[]
    for yr in (8,10,12):
        w={k.split("/",1)[1]:al[k].astype(float) for k in al.files if k.startswith(f"{yr}/")}; near=ok&(age>=yr-1)&(age<yr+1)
        I=np.flatnonzero(near&br&(hu>.35)); I=rng.choice(I,min(80,len(I)),False); z=code(w,I,S,dN,A)
        r=np.array([10*(felt(N[i])-felt(np.clip(N[i]+both(w,z[[k]],4)[0],0,1))) for k,i in enumerate(I)]); vn=np.array([V(w,q) for q in z])
        va=np.array([.97*V(w,step(w,z[[k]],4)[0][0]) for k in range(len(I))]); vo=np.array([[.97*V(w,step(w,z[[k]],a)[0][0]) for a in range(12) if a!=4] for k in range(len(I))])
        L.append([r.mean(),va.mean(),vo.mean(),vo.max(1).mean(),(r+va>vo.max(1)).mean(),vo.std(1).mean()])
    out.append(np.mean(L,0))
o=np.array(out); print("relief of the bite now | what he thinks comes after the bite | after another move (mean, best of 11) | bite wins looking one step ahead | how much the 11 guesses differ from each other")
print(o.round(2).tolist()); print("mean",o.mean(0).round(2).tolist()); print("waiting looks better afterwards by (mean of other moves minus after the bite):",(o[:,2]-o[:,1]).round(2).tolist())
