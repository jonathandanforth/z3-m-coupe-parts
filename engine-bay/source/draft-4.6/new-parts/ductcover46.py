"""front-duct-cover: 7 % narrower on its outer side and 4 mm higher, clear of the bumper's lower outer edge (3 mm)"""
import trimesh,cadquery as cq
from OCP.gp import gp_GTrsf
from OCP.BRepBuilderAPI import BRepBuilderAPI_GTransform as GT
D='project/w/d3/';B='work/before_turn/'
for d in('stl','light'):
    t=trimesh.load(B+d+'/front-duct-cover.stl');v=t.vertices.copy();v[:,0]=456+(v[:,0]-456)*.93;v[:,2]+=4;t.vertices=v;t.export(D+d+'/front-duct-cover.stl');print(d,t.is_watertight,t.bounds.round(1).tolist(),round(t.volume))
w=cq.importers.importStep(B+'step/front-duct-cover.step');g=gp_GTrsf();g.SetValue(1,1,.93);g.SetValue(1,4,456*.07);g.SetValue(3,4,4.)
o=[]
for s in w.solids().vals():o+=cq.Shape.cast(GT(s.wrapped,g,True).Shape()).Solids()
cq.exporters.export(cq.Workplane(obj=o[0] if len(o)==1 else cq.Compound.makeCompound(o)),D+'step/front-duct-cover.step');print(len(o),[s.isValid() for s in o],sum(s.Volume() for s in o))
