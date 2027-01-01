"""return hose of the coolant tank on a free way round the engine's front (found by a search round all parts), and the branch of the water pipe it goes to"""
import sys;sys.path[:0]=['project/w/cad3/sheets','work']
import numpy as np,trimesh
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d
from sdfkit import *
from ef2 import W,Fw,Q,H
from pipe5 import sweep
unit=lambda v:np.array(v,float)/np.linalg.norm(v)
C=np.ravel(W(162.,114.,201.));n=unit(np.array((30,-108,526.))-C);n=unit(n-Fw*(n@Fw));E=C+n*40
import sys as _s;_s.path.append('work');from hz import curve,rep   # way over the crank pulley, between pulley and fan: the photo from below shows no hose under the pulley
K=[(-291,-277,425),(-270,-259,415),(-237,-246,427),(-190,-246,436),(-117,-250,436),(-69,-256,436),(-18,-277,437),(24,-278,436),(62,-253,433),(78,-206,431),(92.6,-160,461.5),(73,-134,498.7)]
c=curve(K,30);rep(c)
ext=lambda c,e:np.vstack([c[0]-unit(c[1]-c[0])*e,c,c[-1]+unit(c[-1]-c[-2])*e])
m=unman(man(sweep(c,15.4,48))-man(sweep(ext(c,3),12.7,48)));print(m.is_watertight,m.bounds.round(0).tolist());save(m,'expansion-tank-return-hose',16000,fine=36000)
Z=np.eye(4)[:3]
def rev(p,d,prof):
    T=np.eye(4)[:3];T[:3,:3]=trimesh.geometry.align_vectors((0,0,1),d)[:3,:3];T[:,3]=p;K=M.CrossSection([np.array(prof,float)]);K=K if K.area()>0 else M.CrossSection([np.array(prof[::-1],float)]);return K.revolve(64).transform(T)
pipe=man(trimesh.load('work/n45/fine/heater-return-pipe.stl'))
b=rev(C,n,[(0,0),(12.6,0),(12.6,44),(12.65,60),(13.1,61),(13.1,63),(12.6,64.5),(0,64.5)])-rev(C-n*2,n,[(0,0),(10.8,0),(10.8,80),(0,80)])
b=b-man(trimesh.convex.convex_hull(pipe.to_mesh().vert_properties[:,:3])) if 0 else b-pipe
ax=Fw;b=b-man(trimesh.creation.cylinder(12.2,140,sections=64,transform=trimesh.geometry.align_vectors((0,0,1),ax)).apply_translation(C));m=big(unman(b));print('branch',m.is_watertight,m.bounds.round(0).tolist(),round(m.volume/1e3,1));save(m,'heater-return-pipe-branch',6000,fine=12000)
bs=trimesh.load('project/w/d3/stl/expansion-tank-return-hose-clamps.stl').split();cl=[]
top=lambda b:b.bounds.mean(0)[0]<-200
hx=[b for b in bs if not top(b)];base=[b for b in bs if top(b)]
o=np.array((-34,-190,617.)),np.array((-20,-142,597.)),np.array((-6,-139.5,577.));d0=unit(o[1]-o[2]);p0=o[2]+d0*8;T=trimesh.geometry.align_vectors(d0,n)[:3,:3]
for b in hx:b=b.copy();b.vertices=(b.vertices-p0)@T.T+E+n*9;base.append(b)
z=trimesh.util.concatenate(base);print('clamps',len(bs),z.is_watertight,z.bounds.round(0).tolist());z.export('work/n45/expansion-tank-return-hose-clamps.stl');z.export('work/n45/fine/expansion-tank-return-hose-clamps.stl')
