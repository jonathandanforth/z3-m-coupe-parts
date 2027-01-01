"""shortest way through free room between given points: A* on a grid of distances to every neighbour, then smoothed"""
import sys;sys.path.insert(0,'work')
import numpy as np,heapq
from clr51 import cloud
def field(lo,hi,h,skip):
    T,L=cloud(np.array(lo)-8.,np.array(hi)+8.,skip=skip);ax=[np.arange(a,b+h/2,h) for a,b in zip(lo,hi)];G=np.stack(np.meshgrid(*ax,indexing='ij'),-1);d,_=T.query(G.reshape(-1,3),workers=4,distance_upper_bound=25);return ax,np.minimum(d,25).reshape(G.shape[:3]),T,L
def astar(ax,F,a,b,h,need=3.1,like=6.):
    lo=np.array([x[0] for x in ax]);I=lambda p:tuple(np.round((np.array(p)-lo)/h).astype(int));s,g=I(a),I(b);S=F.shape;D=[(i,j,k) for i in(-1,0,1) for j in(-1,0,1) for k in(-1,0,1) if (i,j,k)!=(0,0,0)];LN=[np.sqrt(i*i+j*j+k*k) for i,j,k in D]
    best={s:0.};fr={};q=[(0,s)];done=set()
    while q:
        _,c=heapq.heappop(q)
        if c==g:break
        if c in done:continue
        done.add(c)
        for d,l in zip(D,LN):
            n=(c[0]+d[0],c[1]+d[1],c[2]+d[2])
            if min(n)<0 or n[0]>=S[0] or n[1]>=S[1] or n[2]>=S[2]:continue
            f=F[n]
            if f<need and max(abs(n[0]-s[0]),abs(n[1]-s[1]),abs(n[2]-s[2]))*h>9 and max(abs(n[0]-g[0]),abs(n[1]-g[1]),abs(n[2]-g[2]))*h>9:continue
            w=best[c]+l*h*(1+1.5*max(0,(like-f))/like)
            if w<best.get(n,1e9):best[n]=w;fr[n]=c;heapq.heappush(q,(w+h*np.linalg.norm(np.subtract(n,g)),n))
    if g not in fr:return None
    P=[g]
    while P[-1]!=s:P.append(fr[P[-1]])
    return lo+h*np.array(P[::-1],float)
def smooth(P,T,need=2.9,it=400,fix=2):
    """evens the line while it keeps its distance"""
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];n=int(s[-1]/3)+2;Q=np.stack([np.interp(np.linspace(0,s[-1],n),s,P[:,k]) for k in range(3)],1)
    for _ in range(it):
        m=Q.copy();m[1:-1]=.5*Q[1:-1]+.25*(Q[2:]+Q[:-2]);m[:fix]=Q[:fix];m[-fix:]=Q[-fix:];r,i=T.query(m);bad=r<need;v=m-T.data[i];v/=np.maximum(r,1e-6)[:,None];m[bad]+=v[bad]*(need-r[bad])[:,None];m[:fix]=Q[:fix];m[-fix:]=Q[-fix:];Q=m
    return Q
