"""Draft 13.1: hidden parts at the top of the steering column that stood in the column covers of trim parts draft 5.5: slip ring 83 mm across instead of 90, jacket tube ends under the covers' sunken panel, upper bearing inside it. Display only: never print."""
import sys,io,contextlib; sys.argv=['x']; sys.path[:0]=['work/w/build']
with contextlib.redirect_stdout(io.StringIO()): from base import *; import controls
from controls import c0,c1
from surfmesh import fmesh
OUT='work/w/c13/out/'; O='work/w/out/'; B0=(Align.CENTER,Align.CENTER,Align.MIN); K=Plane(origin=tuple(c0),x_dir=(-1,0,0),z_dir=tuple((c1-c0).normalized())).location
def rev(P): return Solid.revolve(Face(Wire.make_polygon([Vector(r,0,z) for r,z in P],close=True)),360,Axis.Z)
def save(n,ss):
    c=Compound(children=ss) if len(ss)>1 else ss[0]; export_step(c,OUT+n+'.step'); m=fmesh(c,.04,.2); m.export(OUT+n+'.stl'); print(n,[q.is_valid for q in ss],m.is_watertight,round(sum(q.volume for q in ss)/1e3,2))
s=rev([(26,0),(40.5,0),(41.5,1),(41.5,10),(39.5,11.5),(27,11.5),(26,10)])
for a in range(0,360,40): s-=Rot(0,0,a)*Pos(36.5,0,11.5)*Box(4,13,2)
s+=Rot(0,0,200)*Pos(33.5,0,-7)*Box(12,16,8,align=B0)
for a in(90,210,330): s+=Rot(0,0,a)*Pos(30.4,0,11.5)*Cylinder(2.4,2.2,align=B0)
save('steering_contact_ring',[K*Pos(0,0,199)*one(s)])
t=import_step(O+'steering_column_tube.step').solids(); t=K.inverse()*max(t,key=lambda q:q.volume); t=max((t-Pos(0,0,86)*Box(200,200,200,align=B0)).solids(),key=lambda q:q.volume); save('steering_column_tube',[K*t])
save('steering_spindle_bearings',[K*Pos(0,0,z)*one(rev([(9.8,0),(18.3,0),(18.3,11),(9.8,11)])-Pos(0,0,9.6)*rev([(12,0),(16.2,0),(16.2,3),(12,3)])) for z in(-405,74)])
