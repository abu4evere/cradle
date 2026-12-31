"""Can he tell a laid table from an empty one by his senses, when he faces it? And what else is different? A straight line, learned on half of the moments, tried on the other."""
import sys; sys.path[:0]=["D:/cradle","D:/cradle/studies/C3"]
import numpy as np, count as K
from cradle.ground import Ground, GO
g=Ground(); H={h["name"]:h for h in g.homes}
for t in (113,115,122,124):
    x,y=K.f("bob",t),K.j("bob",t); s,h,dow,age=K.clock("bob",t); S=x["S"].astype(float); br=S[:,92]>0; ok=(x["state"]&7)==0; pl=x["plates"]>0
    T=H[y["rows"][8]["home"]]["table"]; front=(x["c"].astype(int)+np.array(GO)[x["face"]])==T; m=np.flatnonzero(ok&~br&front&(age>=5)&(age<13)); a,b=m[pl[m]],m[~pl[m]]
    if len(a)<30 or len(b)<30: print(t,"too few",len(a),len(b)); continue
    d=(S[a].mean(0)-S[b].mean(0))/(S[m].std(0)+1e-6); k=np.argsort(-abs(d))[:6]
    o=m.copy(); np.random.default_rng(0).shuffle(o); tr,te=o[::2],o[1::2]; X=np.c_[S,np.ones(len(S))]; w=np.linalg.solve(X[tr].T@X[tr]+1.*np.eye(X.shape[1]),X[tr].T@(pl[tr]*2.-1)); z=X[te]@w; P,Q=z[pl[te]],z[~pl[te]]
    print(t,"facing the table: laid",len(a),"empty",len(b),"| told apart by the senses %.2f"%((P[:,None]>Q[None]).mean()),"| most different senses",[(int(i),round(float(d[i]),2)) for i in k])
