import sys;sys.argv=['x'];sys.path.insert(0,'project/w/cad3/sheets')
from brk45 import *
import trimesh
for q in((ME,MB,12.,9.6),(ME,(107.6,548.7),12.,9.6),((ME[0]+.7,ME[1]+.3),MB,11.8,9.4),(ME,(106.6,547.5),11.7,9.3)):
    s=strut(q[0],q[1],HM,q[2],q[3]);v=s.val();cq.exporters.export(s,'work/_s.stl',tolerance=.05,angularTolerance=.2);t=trimesh.load('work/_s.stl');print(q,v.isValid(),round(v.Volume()),v.BoundingBox().zmin,v.BoundingBox().zmax,t.is_watertight,len(t.faces))
