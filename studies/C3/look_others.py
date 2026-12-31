import sys; src=open("D:/cradle/studies/C3/look_why.py").read(); exec(src[:src.index("for t in map(int,sys.argv[1:])")])
R={}
for t in range(113,125):
    x=K.f("bob",t); s,h,dow,age=K.clock("bob",t); al=np.load(f"D:/cradle/studies/C3/out/bob_{t}_album.npz")
    S,A,hu,ti=x["S"].astype(np.float32),x["act"].astype(int),x["hunger"].astype(float),x["tired"].astype(float); N=np.c_[hu,ti]; dN=np.r_[np.zeros((1,2)),np.diff(N,axis=0)]
    ok=(x["state"]&7)==0; br=S[:,92]>0; rng=np.random.default_rng(0)
    for yr in (4,8,11):
        w={k.split("/",1)[1]:al[k].astype(float) for k in al.files if k.startswith(f"{yr}/")}; I=np.flatnonzero(ok&br&(hu>.35)&(age>=yr)&(age<13)); I=rng.choice(I,min(150,len(I)),False)
        z=code(w,I,S,dN,A); E=np.array([both(w,z,a) for a in range(12)])            # act, moment, need
        F=np.array([[10*(felt(N[i])-felt(np.clip(N[i]+E[a,k],0,1))) for k,i in enumerate(I)] for a in range(12)])
        R.setdefault(yr,[]).append(np.r_[E[:,:,0].mean(1),F.mean(1),E[4,:,0].mean()<np.delete(E[:,:,0],4,0).mean(1).min(),(F.argmax(0)==4).mean()])
for yr,v in R.items():
    v=np.array(v); print(yr,"expected change of hunger with bread in hand:",{NAMES[a]:round(float(v[:,a].mean()),3) for a in range(12)}); print("    relief he expects from this one move:",{NAMES[a]:round(float(v[:,12+a].mean()),2) for a in range(12)},"| bite is the best single move in %.0f of 100 moments"%(100*v[:,25].mean()),"by town",(100*v[:,25]).round().astype(int).tolist())
# what each move really does with bread in hand
import collections
G=collections.defaultdict(list)
for t in range(113,125):
    x=K.f("bob",t); s,h,dow,age=K.clock("bob",t); hu=x["hunger"].astype(float); d=np.r_[np.diff(hu),0]; ti=x["tired"].astype(float); dt=np.r_[np.diff(ti),0]; m=((x["state"]&7)==0)&(x["S"][:,92]>0)&(hu>.35)&(age>=3)&(age<13)
    for a in range(12): G[a]+=list(np.c_[d,dt][m&(x["act"]==a)])
print("really:",{NAMES[a]:(round(float(np.mean(np.array(G[a])[:,0])),3),round(float(np.mean(np.array(G[a])[:,1])),3),len(G[a])) for a in range(12)})
