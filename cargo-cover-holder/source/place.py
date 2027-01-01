# Seat the mirrored (left) part on the pillar trim and side rail of the car model
import numpy as np,trimesh
from scipy.optimize import minimize
from scipy.spatial import cKDTree
import cadquery as cq,sys
R=[]
for n in('cargo-area','cargo-area-details'):
  for q in cq.importers.importStep(f'm-coupe-master/step/{n}.step').solids().vals():
    b=q.BoundingBox()
    if b.xmin>380 and b.zmin>700 and b.zmax<920 and b.ymin>2550 and b.ylen>150:
      v,f=q.tessellate(.1,.3);R.append(trimesh.Trimesh([p.toTuple() for p in v],f));print(n,[round(k) for k in(b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax)])
C=trimesh.load('interior/stl/c_pillar_trim.stl');R.append(C)
for m in R: print(m.bounds.round(0).tolist())
trimesh.util.concatenate(R).export('trims.stl')
