import numpy as np,trimesh,pickle
from ovl import *
from shapely.geometry import Polygon,Point,MultiPoint
C,X,R=pickle.load(open('work/ov/ba.pkl','rb')); I='interior/stl/'; p=C['dv']
rim=trimesh.load(I+'steering_wheel_rim.stl'); rng=np.random.default_rng(1); V=rim.vertices[rng.choice(len(rim.vertices),15000)]
c0=rim.bounds.mean(0); u,s,vt=np.linalg.svd(V-V.mean(0),full_matrices=False); ax=vt[2]*np.sign(vt[2][1]); print('centre',c0,'axis',ax,'rake',np.degrees(np.arcsin(ax[2])))
q=(V-c0)-((V-c0)@ax)[:,None]*ax; print('outer dia',2*np.linalg.norm(q,axis=1).max())
B=trimesh.load(I+'steering_wheel_badge.stl').bounds.mean(0); M=trimesh.load(I+'steering_wheel_m_plate.stl').bounds.mean(0)
P=np.array([(233,469),(1017,469),(633,94),(622,869),(300,291),(400,180),(500,116),(783,122),(900,199),(978,313),(261,613),(350,755),(461,830),(800,836),(900,763),(978,636)],float)
uu=np.cross([0,0,1.],ax); uu/=np.linalg.norm(uu)
def T(v,Y): R_=Ro.from_rotvec(uu*v[4])*Ro.from_rotvec(ax*v[3]); return R_.apply(Y-c0)+c0+v[:3]
def res(v,full=False):
    h=MultiPoint(proj(p,T(v,V))).convex_hull.exterior; a=Polygon(h); d=np.array([h.distance(Point(x))*(1 if a.contains(Point(x)) else -1) for x in P])
    b=proj(p,T(v,B[None]))[0]-(629,499); m=proj(p,T(v,M[None]))[0]-(609,772)
    return (d,b,m) if full else np.r_[d/2,b/2,m/2,v[4]*30]
for k in range(1):
    s=least_squares(res,[0,0,-10,0,0],x_scale=[10,20,10,.05,.05],diff_step=1e-3); v=s.x; print('move',v[:3].round(1),'turned',np.degrees(v[3]).round(1),'tilt',np.degrees(v[4]).round(1)); print([x.round(1).tolist() for x in res(v,True)])
    J=s.jac; print('sd',np.sqrt(np.diag(np.linalg.inv(J.T@J))[:3]).round(1))
