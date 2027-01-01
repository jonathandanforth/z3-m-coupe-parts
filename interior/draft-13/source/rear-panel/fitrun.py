from fitp import *; from raw import S as H,X,U
from scipy.optimize import least_squares
from shapely.geometry import Polygon; import shapely,json
OUT=[(338,238),(338,-22),(262,-22),(225,-23),(205,-26),(180,-32),(158,-41),(140,-51),(125,-64),(112,-80),(103,-96),(96,-112),(90,-130),(86,-146),(83,-160),(81,-172),(78,-180),(0,-180),(0,238)]
OP=Polygon([(0,19),(80,19),(119,37),(122,44),(122,130),(112,144),(0,144)])
x,u=np.meshgrid(X[X>=0],U); h=H[:,X>=0]; A=Polygon(OUT).buffer(-5)
ok=shapely.contains_xy(A,x,u)&~shapely.contains_xy(OP.buffer(8),x,u)&np.isfinite(h)&(u<224)&(u>-170)&(np.hypot(x-301,u)>14); xx,uu,hh=x[ok],u[ok],h[ok]; print(ok.sum())
K=list(P0); v0=np.array([P0[k] for k in K]); sc=np.maximum(np.abs(v0),.05)
f=lambda q:surf(xx,uu,dict(zip(K,q*sc)))-hh
r=f(v0/sc); print('start rms',np.sqrt((r**2).mean()),'p90',np.percentile(abs(r),90))
FX=dict(us=209.,rv=9.); BD=dict(s=(.85,1.35),rc=(8.,48.),rt=(8.,14.),RT=(30.,60.),xe0=(74,84),xe1=(0,.12),st=(4.,8.),xe2=(-.01,.3),sk=(1.,2.5)); fr=[i for i,k in enumerate(K) if k not in FX]
for k,v in FX.items(): v0[K.index(k)]=v
z0=(v0/sc)[fr]; lo=np.array([BD.get(K[i],(-np.inf,0))[0]/sc[i] for i in fr]); hi=np.array([BD.get(K[i],(0,np.inf))[1]/sc[i] for i in fr])
def full(z): q=v0/sc; q[fr]=z; return q
s=least_squares(lambda z:f(full(z)),np.clip(z0,lo+1e-6,hi-1e-6),bounds=(lo,hi),loss="soft_l1",f_scale=1.,x_scale=.05,max_nfev=60); s.x=full(s.x); p=dict(zip(K,s.x*sc)); r=f(s.x); print('fit rms',np.sqrt((r**2).mean()),'p50 p90 p98',np.percentile(abs(r),[50,90,98])); print({k:round(float(v),5) for k,v in p.items()}); json.dump({k:float(v) for k,v in p.items()},open('fit.json','w'))
R=np.full(h.shape,np.nan); R[ok]=r
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as q
g,a=q.subplots(figsize=(13,9)); c=a.pcolormesh(x,u,R,cmap='RdBu',vmin=-5,vmax=5); g.colorbar(c); a.set_aspect('equal'); g.tight_layout(); g.savefig('res.png',dpi=60)
