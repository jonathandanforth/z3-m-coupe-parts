import sys,numpy as np,cadquery as cq,trimesh
from OCP.gp import gp_Trsf,gp_Ax3,gp_Pnt,gp_Dir
M=np.load('place.npy'); T=gp_Trsf(); g=lambda v:gp_Dir(*map(float,v)); T.SetTransformation(gp_Ax3(gp_Pnt(*map(float,M[:3,3])),g(M[:3,2]),g(M[:3,0])),gp_Ax3(gp_Pnt(0,0,0),gp_Dir(0,0,1),gp_Dir(1,0,0))); T.Invert() if 0 else None
import os; os.makedirs('car',exist_ok=True)
for k in('upper','lower'):
    s=cq.importers.importStep(f'loc_{k}.step').val(); q=s.moved(cq.Location(T)); a=np.array(s.Center().toTuple()); want=M[:3,:3]@a+M[:3,3]; got=np.array(q.Center().toTuple())
    if np.linalg.norm(want-got)>.01: q=s.moved(cq.Location(T.Inverted())); got=np.array(q.Center().toTuple())
    assert np.linalg.norm(want-got)<.01,(want,got)
    n=f'car/trim_steering_column_cover_{k}'; cq.exporters.export(cq.Workplane(obj=q),n+'.step'); cq.exporters.export(cq.Workplane(obj=q),n+'.stl',tolerance=.03,angularTolerance=.1)
    m=trimesh.load(n+'.stl'); m.merge_vertices(); r=cq.importers.importStep(n+'.step'); b=m.bounds.round(1); print(k,'closed',m.is_watertight,'mesh',round(m.volume),'step',round(r.val().Volume()),'valid',r.val().isValid(),'solids',r.solids().size(),b.tolist())
