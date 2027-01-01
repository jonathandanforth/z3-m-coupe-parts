"""Heating wire of the seat cushion rebuilt from the path it already had: straight pieces with round joints, because the swept wire's STEP file held no closed body."""
import sys; sys.path.insert(0,'work/w/build')
from base import *
from build123d import import_step
import trimesh as T,numpy as np
s=import_step('work/w/out/seat_heating_cushion.step'); P={}
for e in s.edges():
    if e.geom_type.name in('CIRCLE','ELLIPSE'): c=e.arc_center; P[tuple(round(v,1) for v in c)]=1
P=np.array(list(P)); W=[]
for i in range(12):
    q=P[np.round((P[:,0]-232)/18)==i]; q=q[np.argsort(q[:,1])]; q[:,0]=232+18*i; W+=list(q if i%2==0 else q[::-1])
r=.9; B=None; ms=[]
for a,b in zip(W,W[1:]):
    L=float(np.linalg.norm(b-a)); c=Plane(origin=tuple(a),z_dir=tuple((b-a)/L)).location*Cylinder(r,L,align=(Align.CENTER,Align.CENTER,Align.MIN)); B=c if B is None else B+c; ms.append(T.creation.cylinder(r*1.01,segment=[a,b],sections=14))
for p in W[1:-1]: B=B+Pos(*p)*Sphere(r); q=T.creation.icosphere(2,r*1.02); q.apply_translation(p); ms.append(q)
D='work/w/c13/new/'; export_step(one(B),D+'seat_heating_cushion.step'); m=T.boolean.union(ms,engine='manifold'); m.export(D+'seat_heating_cushion.stl')
q=import_step(D+'seat_heating_cushion.step'); print(len(W),q.is_valid,len(q.solids()),round(q.volume),m.is_watertight,round(m.volume),m.bounds.round(1).tolist(),T.load('work/w/out/seat_heating_cushion.stl').bounds.round(1).tolist())
