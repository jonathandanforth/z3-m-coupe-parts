"""Dial faces of the three center gauges: thin black plates inside the white housings, on the planes the markings already lie on."""
from gauges13 import *
def face(r,z,holes):
    f=disc(r,z-.8,.8)
    for x,y,q in holes: f-=Pos(x,y,z-2)*Cylinder(q,4,align=UPM)
    return one(f)
F=[TC*GF_[0]*face(23.2,ZC,[(0,0,1.6)])]+[TC*GF_[i]*face(23.8,ZF,[(0,PV,1.5)]) for i in(1,2)]
c=Compound(F); export_step(c,'work/w/c13/out/gauge_faces.step'); m=fmesh(c,.03,.15); m.export('work/w/c13/out/gauge_faces.stl'); print([(round(q.volume),q.is_valid) for q in F],m.is_watertight,m.bounds.round(1).tolist())
