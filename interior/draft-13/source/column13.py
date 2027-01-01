"""draft 13: stalks with their switches, ignition lock and lock housing moved to the steering column covers of trim parts draft 5.3
(K: x to the driver's right, y up, z along the column to the wheel, wheel at z 286). python3 column13.py"""
import sys,io,contextlib
sys.argv=['column13.py']
with contextlib.redirect_stdout(io.StringIO()): from base import *; import controls
from controls import c0,c1,IG
from surfmesh import fmesh
OUT='work/w/c13/out/'; O='work/w/out/'; B0=(Align.CENTER,Align.CENTER,Align.MIN)
K=Plane(origin=tuple(c0),x_dir=(-1,0,0),z_dir=tuple((c1-c0).normalized())).location
SW=Pos(1.6,18.9,6.4)          # stalks: on the windows of the covers, and on photo IMG_1007
LK=Pos(2.4,29,9)              # lock: reading of the trim parts thread, +-6 mm, not settled
T='trim-parts/car/trim_steering_column_cover_'
CV=[max(import_step(T+k+'.step').solids(),key=lambda q:q.volume) for k in('lower','upper')]
def rd(n): return import_step(O+n+'.step').solids()
def inside(p):
    for c in CV: p=one(p-c)
    return p
def save(n,s):
    ss=[q for x in (s if isinstance(s,(list,ShapeList)) else [s]) for q in x.solids()]; c=Compound(children=ss) if len(ss)>1 else ss[0]
    export_step(c,OUT+n+'.step'); fmesh(c,.04,.2).export(OUT+n+'.stl'); b=c.bounding_box(); print(f'{n:26s} n={len(ss)} valid={all((q.is_valid if isinstance(q.is_valid,bool) else q.is_valid()) for q in ss)} vol={sum(q.volume for q in ss)/1e3:.2f} X{b.min.X:.0f}..{b.max.X:.0f} Y{b.min.Y:.0f}..{b.max.Y:.0f} Z{b.min.Z:.0f}..{b.max.Z:.0f}',flush=True)
STX={n:SW*rd(n)[0] for n in('turn_signal_stalk','wiper_stalk','cruise_control_stalk')}
for n,s in STX.items(): save(n,s)
save('stalk_markings',[SW*s for s in rd('stalk_markings')])
LOCK=LK*rd('ignition_lock')[0]; SWI=LK*rd('ignition_switch')[0]
save('ignition_lock',LOCK); save('ignition_lock_cylinder',LK*rd('ignition_lock_cylinder')[0]); save('ignition_switch',SWI); save('ignition_ring_antenna',LK*rd('ignition_ring_antenna')[0])
# carrier, and the two switch blocks, now inside the covers
z0=20.
ca=Pos(0,0,142+z0)*extrude(RectangleRounded(68,60,8),6)+Pos(0,0,148+z0)*Cylinder(24,20,align=B0); ca-=Pos(0,0,150)*Cylinder(17.6,70,align=B0); save('column_switch_carrier',inside(K*one(ca)))
def slab(P,x0,x1,r):
    f=Plane(origin=(x0,0,0),x_dir=(0,1,0),z_dir=(1,0,0)).location*extrude(make_face(Polyline(*P,close=True)),x1-x0); return fil(f,f.edges().filter_by(Axis.X),r)
XO=62.; xi=25.; sw=[]
WL=[(17,156),(17,190),(-8.5,190),(-7.5,180),(-21,178),(-21,156)]                                   # left
WR=[(17,156),(17,190),(-8.5,190),(-7.5,180),(-20,178),(-20,172),(-32,171),(-32,149),(-8,149),(-8,161)]   # right: its lower tongue shows through the opening under the stalk (IMG_1007)
CP=[(-37,161),(-37,179),(-58,178.5),(-60,161)]
for s in(-1,1):
    b=slab(WL if s<0 else WR,min(s*(XO-8),s*XO),max(s*(XO-8),s*XO),1.6)+Pos(s*(xi+XO-4)/2,2,160)*Box(XO-4-xi,30,30,align=B0)
    if s>0: b+=slab(CP,XO-6,XO+2,4.)+Pos(53,-38,163)*Box(14,40,14,align=B0)
    b-=Pos(0,0,120)*Cylinder(25,90,align=B0)
    for r in range(4): b-=Pos(s*(32+r*6),18,170)*Box(4,6,14,align=B0)
    b=K*one(b)
    for q in STX.values(): b=one(b-q)
    sw.append(inside(b-K*one(ca)))
save('column_switches',sw)
# lock housing: clamp round the tube, longer than before, with the sleeve of the lock on a web
g=K.inverse()*LK*IG
lh=Pos(0,0,16)*extrude(RectangleRounded(62,58,12),62)+Pos(0,-3,78)*extrude(RectangleRounded(56,46,12),26)
for x in(-26,26):
    for z in(26,68): lh+=Pos(x,24,z)*Rot(-90,0,0)*Cylinder(6.5,8.4,align=B0)
a=Vector(*((g*Pos(0,0,-35)).position)); e=Vector(20,-12,92); web=cyl(tuple(a),tuple(e-a),10.5,(e-a).length)
lh=one(lh+web+g*Pos(0,0,-42)*Cylinder(20.5,14,align=B0))-Pos(0,0,4)*Cylinder(21.3,120,align=B0)-g*Pos(0,0,-64)*Cylinder(16.2,22,align=B0)
lh=one(K*one(lh)-LOCK-SWI); save('steering_lock_housing',inside(lh))
save('steering_column_bracket',one(rd('steering_column_bracket')[0]-import_step(OUT+'steering_lock_housing.step').solids()[0]))
# spring nut over the one screw pocket of the lower cover (the older two at the sides are gone: these covers have catches there)
M=np.load('trim-parts/source/draft-5/place.npy'); L=Plane(origin=tuple(M[:3,3]),x_dir=tuple(M[:3,0]),z_dir=tuple(M[:3,2])).location
u=[(-6,0),(6,0),(6,.8),(-5.2,.8),(-5.2,6.2),(6,6.2),(6,7),(-6,7)]; n_=Solid.extrude(Face(Wire.make_polygon([Vector(a,-5.5,b) for a,b in u],close=True)),Vector(0,11,0))-Pos(1.5,0,0)*Cylinder(2.1,30)
save('column_cover_clips',L*Pos(-31.2,-6.1,-38.4)*one(n_))
