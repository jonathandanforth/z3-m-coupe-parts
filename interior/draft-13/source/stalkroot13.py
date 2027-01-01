import sys; sys.path.insert(0,'work/w/build')
from build123d import *; from surfmesh import fmesh
O='work/w/c13/out/'; n='cruise_control_stalk'; import shutil,os
if not os.path.exists('work/w/c13/out130/'+n+'.root.step'): shutil.copy2(O+n+'.step','work/w/c13/out130/'+n+'.root.step')
s=import_step('work/w/c13/out130/'+n+'.root.step').solids()[0]
def sec(x):
    f=(s&Pos(x,1220,695)*Box(.02,200,200)); f=max(f.solids(),key=lambda q:q.volume); return f.center()
for x in(246,250,278,284): print(x,[round(v,1) for v in sec(x)])
head=max((s&Pos(151,1250,695)*Box(200,200,200)).solids(),key=lambda q:q.volume); root=max((s&Pos(379,1200,690)*Box(200,200,200)).solids(),key=lambda q:q.volume)
a,b=sec(246),sec(282); P=[a,Vector(261,1227,697.5),Vector(270.5,1209.5,692),b]
sp=Spline(*P,tangents=[(.6,-.3,-.15),(1,-.02,.0)]); t=sweep(Plane(origin=sp@0,z_dir=sp%0)*Circle(3.65),path=sp).solids()[0]
r=max((head+t+root).solids(),key=lambda q:q.volume); print('solids',len((head+t+root).solids()),r.is_valid,round(s.volume),round(r.volume),r.bounding_box())
export_step(r,O+n+'.step'); f=fmesh(r,.04,.2); f.export(O+n+'.stl'); print('closed',f.is_watertight)
