import numpy as np,scipy.sparse as sp,scipy.sparse.linalg as sl
from scipy.interpolate import BSpline
S=.98; D=np.load('work/w/s10/al.npz'); U=D['v'];F=D['f']
rng=np.random.default_rng(1); T=U[F]; ar=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1)/2; N=3500000; i=rng.choice(len(F),N,p=ar/ar.sum()); a=rng.random((N,2)); a[a.sum(1)>1]=1-a[a.sum(1)>1]; P=T[i,0]+a[:,:1]*(T[i,1]-T[i,0])+a[:,1:]*(T[i,2]-T[i,0])
m=(np.abs(P[:,0]-10.5)>240)&(np.abs(P[:,0]-10.5)<325)&(P[:,1]>-150)&(P[:,1]<15); W=P[m]; W=W[W[:,2]>50]; k=np.array([0,-.69,83.])
for t in(12,6,4,3): r=W[:,2]-(W[:,:2]@k[:2]+k[2]); w=W[np.abs(r)<t]; k=np.linalg.lstsq(np.c_[w[:,:2],np.ones(len(w))],w[:,2],rcond=None)[0]
print('plane',k,'angle',np.degrees(np.arctan(-k[1])),'n',len(w),'rms',np.std(w[:,2]-w[:,:2]@k[:2]-k[2]))
n=np.array([-k[0],-k[1],1]);n/=np.linalg.norm(n); xd=np.array([1,0,-n[0]/n[2]]);xd/=np.linalg.norm(xd); dn=np.cross(n,xd); dn*=np.sign(dn[1]); R=np.c_[xd,dn,n]; o=np.array([11.,16.,k@[11.,16.,1]]); np.savez('work/w/s10/frame.npz',R=R,o=o,S=S)
Q=(P-o)@R*S; Q=Q[P[:,2]>6]; g=2.; X=np.arange(-346,347,g);Y=np.arange(-260,200,g); ix=np.round((Q[:,0]+346)/g).astype(int);iy=np.round((Q[:,1]+260)/g).astype(int);ok=(ix>=0)&(ix<len(X))&(iy>=0)&(iy<len(Y)); H=np.full(len(Y)*len(X),np.nan); q=iy[ok]*len(X)+ix[ok]; z=Q[ok,2]; oo=np.argsort(z); H[q[oo]]=z[oo]; H=H.reshape(len(Y),len(X)); H=np.nanmean(np.stack([H,H[:,::-1]]),axis=0)
np.savez('work/w/s10/wing.npz',H=H,X=X,Y=Y)
xs=[0,40,70,90,105,115,125,140,160,185,210,240,280,330]; print('d\\x',xs)
for d in list(range(-256,-120,8))+list(range(-60,200,8)):
    j=int((d+260)/2); print(d,[None if np.isnan(v:=np.nanmedian(Hs:=H[j-1:j+2,int((x+346)/2)-1:int((x+346)/2)+2])) else round(float(v),1) for x in xs])
for nm,u,v in(('seamA',-131.5,-4.6),('seamB',-131.5,46),('seamC',-104.6,61),('seamD',-70,90),('seamE',11,91),('lipmid',11,31),('open_top',11,-67)):
    s=P[np.hypot(P[:,0]-u,P[:,1]-v)<2.5]; s=s[s[:,2]>np.percentile(s[:,2],60)].mean(0); print(nm,((s-o)@R*S).round(1))
