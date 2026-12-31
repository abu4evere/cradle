"""Is it the bread in his hand or the food he never gets? bob, still, dice, 3 to 13. falls.py"""
import sys; sys.path[:0]=["D:/cradle","D:/cradle/studies/C3"]
import numpy as np, count as K
who=sys.argv[1]; R=[]; keys=set()
for t in range(113,125):
    x,y=K.f(who,t),K.j(who,t); s,h,dow,age=K.clock(who,t); hu=x["hunger"].astype(float); br=x["S"][:,92]>0; st=x["state"]; ok=(st&7)==0; T=int(13*7200)
    m=(age>=3)&(age<13); W=[]; last=-1
    for i in np.flatnonzero(ok&br&(hu>.35)&m):
        if i<=last: continue
        j=i
        while j<len(hu)-1 and br[j] and j-i<2000: j+=1
        W.append((j-i,hu[j]<hu[j-1]-.1)); last=j
    W=np.array(W,float); d=np.r_[0,np.diff(hu)]; bites=((d<-.1)&m).sum()
    fall=np.flatnonzero((st&1)[1:]&~(st&1)[:-1]&m[1:])+1; pre=[]
    for k in fall:
        a=max(0,k-200); q=slice(a,k); f=ok[q]; pre.append((hu[k-1],br[q].any(),f.mean(),(x["place"][q]==1)[f].mean() if f.any() else np.nan,((x["place"][q]==1)&(x["plates"][q]>0))[f].any() if f.any() else 0))
    pre=np.array(pre,float); hung=m&ok&(hu>.5)
    R.append((len(W),100*W[:,1].mean(),np.median(W[:,0]),W[:,0].mean(),bites,len(fall),(pre[:,0]>.9).mean()*100,100*pre[:,1].mean(),100*np.nanmean(pre[:,3]),100*pre[:,4].mean(),100*hung.sum()/(m&ok).sum(),100*br[hung].mean(),100*(x["place"][hung]==1).mean(),100*((x["place"][hung]==1)&(x["plates"][hung]>0)).mean()))
R=np.array(R); names="breads held hungry|eaten of 100|middle wait|mean wait|meals 3-13|falls 3-13|falls with hunger>.9 of 100|bread in hand in the 200 steps before a fall|of that time at home|laid table at home in that time|hungry(>.5) of free time|of it with bread in hand|of it at home|of it at home with a laid table".split("|")
print(who); [print(f"  {n:48s} {R[:,i].mean():7.1f}  ",R[:,i].round(0).astype(int).tolist()) for i,n in enumerate(names)]
r={}
for t in range(113,125):
    for q in K.j(who,t)["rows"][3:13]:
        for k,v in q.items():
            if isinstance(v,(int,float)) and k not in("age",): r[k]=r.get(k,0)+v/120
print("  a year:",{k:round(v,2) for k,v in r.items()})
