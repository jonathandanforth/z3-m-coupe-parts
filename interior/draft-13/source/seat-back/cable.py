"""Draft 13.8: release cable of the seat back, laid where there is room: under the side cover, between the cushion frame and the cover's pocket, then up into the backrest's lower end. It hung in the open beside the cushion before."""
import sys; sys.path.insert(0,'work/w/build')
src=open('work/w/build/hidden.py').read(); i=src.index("def tube") if "def tube" in src else -1
from base import *; import numpy as np
from build123d import *; from surfmesh import fmesh
P=[(587,1566,292),(584.5,1590,289),(580,1620,285),(578.5,1660,283),(576.5,1700,278.5),(572.5,1740,272),(569.5,1776,269.5),(561,1800,272),(548,1815,287),(541,1824,312)]
c=Edge.make_spline([Vector(*p) for p in P],tangents=[Vector(-.05,1,-.1),Vector(-.1,.25,1)]); t=sweep(Plane(origin=c@0,z_dir=c%0)*Circle(2.4),path=c).solids()[0]
f=Solid.make_cylinder(3.6,11.,Plane(origin=(587,1556,291),z_dir=(0,1,.1))); D='work/w/c13/new/'; n='seat_back_release_cable'; k=Compound(children=[t,f]); k.label=n; export_step(k,D+n+'.step'); b=import_step(D+n+'.step'); m=fmesh(b,.05,.25); m.export(D+n+'.stl'); print(n,[q.is_valid for q in b.solids()],m.is_watertight,round(b.volume),round(m.volume),m.bounds.round(1).tolist())
