import sys; sys.path.insert(0,'work/w/b1311')
from col1311 import *
import numpy as np,trimesh
PF=''
u=np.array(tuple((K2*Pos(0,0,1)).position))-np.array(tuple(K2.position)); P0=np.array(tuple(K2.position))
s0=import_step(ALL+'steering_shaft.step').solids()[0]
# the shaft in hand: its old low end and joint, then set on the new line; both ends as the rack and column want them (rack pinion in the car's axes, brought to this file's axes)
old=np.array(tuple((c1-c0).normalized())); p0=np.array(tuple(c0)); lo0=np.array([157.,-86.,346.]); a0=np.array([330.,113.,296.]); a1=np.array([374.,646.,537.]); L=np.linalg.norm(a1-a0)*307/337
def hit(lo,P,d): t=np.linspace(-900,0,90001); X=P+np.outer(t,d); k=np.abs(np.linalg.norm(X-lo,axis=1)-L).argmin(); return X[k],t[k]
hi0,t0=hit(lo0,p0,old); lo1=lo0+[10.8,0,-25]; hi1,t1=hit(lo1,P0,u); print('L',L.round(1),'old joint z',t0.round(1),hi0.round(1),'new',t1.round(1),hi1.round(1),'bend at joint old %.1f new %.1f deg'%tuple(np.degrees(np.arccos(a@b/np.linalg.norm(a))) for a,b in((hi0-lo0,old),(hi1-lo1,u))))
def fr(p,v): v=v/np.linalg.norm(v); x=np.cross([0,0,1.],v); x/=np.linalg.norm(x); return Plane(origin=tuple(p),x_dir=tuple(x),z_dir=tuple(v)).location
M=fr(lo1,hi1-lo1)*fr(lo0,hi0-lo0).inverse(); ss=M*s0; save('steering_shaft',ss)
z1=t1-33; top=-6+286-15-DZ*0                                     # spline end sits in the hub, hub front at wheel z -12
sp=Pos(0,0,z1)*Cylinder(9.5,205-z1,align=B0)+Pos(0,0,205)*Cylinder(11,20,align=B0)+Pos(0,0,225)*Cylinder(8.6,15,align=B0)
DZs=30.
sp=Pos(0,0,z1)*Cylinder(9.5,205+DZs-z1,align=B0)+Pos(0,0,205+DZs)*Cylinder(11,20,align=B0)+Pos(0,0,225+DZs)*Cylinder(8.6,15,align=B0)
for i in range(36): a=i*10; sp-=Pos(11*math.cos(math.radians(a)),11*math.sin(math.radians(a)),209+DZs)*Rot(0,0,a+45)*Box(1.1,1.1,18,align=B0)
sp-=Pos(0,0,226+DZs)*Cylinder(6,20,align=B0); sp=K2*one(sp)-ss; save('steering_spindle',max(sp.solids(),key=lambda q:q.volume))
