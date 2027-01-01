"""draft 13.1: stalks with their switches, ignition lock and lock housing inside the steering column covers of trim parts draft 5.5
(K: x to the driver's right, y up, z along the column to the wheel, wheel at z 286). python3 column13.py"""
import sys,io,contextlib
sys.argv=['column13.py']
with contextlib.redirect_stdout(io.StringIO()): from base import *; import controls
from controls import c0,c1,IG
from surfmesh import fmesh
OUT='work/w/c13/out/'; O='work/w/out/'; B0=(Align.CENTER,Align.CENTER,Align.MIN)
K=Plane(origin=tuple(c0),x_dir=(-1,0,0),z_dir=tuple((c1-c0).normalized())).location
SW=Pos(1.6,18.9,6.4)          # stalks: on the windows of the covers, and on photo IMG_1007
import stalks13,lock13          # the three stalks and the lock, drawn from photos with matched cameras
def _spin():
    z=Vector(0,0,1); import math; t=(lock13.NL.inverse()*(Pos(.52,0,-.85))).position-(lock13.NL.inverse()*Pos(0,0,0)).position; return math.degrees(math.atan2(t.Y,t.X))
LK=lock13.NL*Pos(0,0,-6)*Rot(0,0,_spin())*IG.inverse()          # moves the parts behind the lock with it; the old lock's front stood 6 mm before its zero
T='trim-parts/car/trim_steering_column_cover_'
CV=[max(import_step(T+k+'.step').solids(),key=lambda q:q.volume) for k in('lower','upper')]
def rd(n): return import_step(O+n+'.step').solids()
def inside(p):
    for c in CV: p=one(p-c)
    return one(p)
def save(n,s):
    ss=[q for x in (s if isinstance(s,(list,ShapeList)) else [s]) for q in x.solids()]; c=Compound(children=ss) if len(ss)>1 else ss[0]
    export_step(c,OUT+n+'.step'); fmesh(c,.04,.2).export(OUT+n+'.stl'); b=c.bounding_box(); print(f'{n:26s} n={len(ss)} valid={all((q.is_valid if isinstance(q.is_valid,bool) else q.is_valid()) for q in ss)} vol={sum(q.volume for q in ss)/1e3:.2f} X{b.min.X:.0f}..{b.max.X:.0f} Y{b.min.Y:.0f}..{b.max.Y:.0f} Z{b.min.Z:.0f}..{b.max.Z:.0f}',flush=True)
STX,MKS=stalks13.ALL()
for n,s in STX.items(): save(n,[inside(q) for q in s.solids()] if n=='stalk_window_plates' else s)
save('stalk_markings',MKS)
LOCK,CYL,RING=[lock13.NL*q for q in lock13.LOCKP()]
sw_=lock13.NL.inverse()*LK*rd('ignition_switch')[0]
bb=sw_.bounding_box(); SWI=lock13.NL*Pos(0,0,lock13.BK-.2)*one(scale(Pos(0,0,-bb.max.Z)*one(sw_),.88))          # 26 mm switch on the back end of the lock: the new cover leaves no room for a wider one
save('ignition_lock',LOCK); save('ignition_lock_cylinder',CYL); save('ignition_switch',SWI); save('ignition_ring_antenna',RING)
# carrier, and the two switch blocks, now inside the covers
z0=20.
ca=Pos(0,0,142+z0)*extrude(RectangleRounded(68,60,8),6)+Pos(0,0,148+z0)*Cylinder(24,20,align=B0); ca-=Pos(0,0,150)*Cylinder(17.6,70,align=B0); save('column_switch_carrier',inside(K*one(ca)))
def slab(P,x0,x1,r):
    f=Plane(origin=(x0,0,0),x_dir=(0,1,0),z_dir=(1,0,0)).location*extrude(make_face(Polyline(*P,close=True)),x1-x0); return fil(f,f.edges().filter_by(Axis.X),r)
xi=25.; sw=[]
WL=[(17,156),(17,190),(-8.5,190),(-7.5,180),(-21,178),(-21,156)]                                   # left
WR=[(17,156),(17,190),(-8.5,190),(-7.5,180),(-20,178),(-20,172),(-32,171),(-32,149),(-8,149),(-8,161)]   # right: its lower tongue shows through the opening under the stalk (IMG_1007)
CP=[(-37,161),(-37,179),(-58,178.5),(-60,161)]
for s in(-1,1):
    XO=54.5 if s<0 else 62.          # the left cover wall stands closer to the column than the right one
    b=slab(WL if s<0 else WR,min(s*(XO-8),s*XO),max(s*(XO-8),s*XO),1.6)+Pos(s*(xi+XO-4)/2,2,160)*Box(XO-4-xi,30,30,align=B0)
    if s>0: b+=slab(CP,XO-6,XO+2,4.)+Pos(53,-38,163)*Box(14,40,14,align=B0)
    b-=Pos(0,0,120)*Cylinder(25,90,align=B0)
    for r in range(4): b-=Pos(s*(32+r*6),18,170)*Box(4,6,14,align=B0)
    b=K*one(b)
    for q in STX.values(): b=one(b-q)
    sw.append(inside(b-K*one(ca)))
save('column_switches',sw)
# lock housing: clamp round the tube, longer than before, with the sleeve of the lock on a web
g=K.inverse()*lock13.NL
lh=Pos(0,0,16)*extrude(RectangleRounded(62,58,12),62)+Pos(0,-3,78)*extrude(RectangleRounded(56,46,12),26)
for x in(-26,26):
    for z in(26,68): lh+=Pos(x,24,z)*Rot(-90,0,0)*Cylinder(6.5,8.4,align=B0)
a=Vector(*((g*Pos(0,0,-28)).position)); e=Vector(20,-14,88); web=cyl(tuple(a),tuple(e-a),9.,(e-a).length)
lh=one(lh+web+g*Pos(0,0,lock13.BK+.5)*Cylinder(12.8,10,align=B0))-Pos(0,0,4)*Cylinder(21.3,120,align=B0)-g*Pos(0,0,lock13.BK-20)*Cylinder(lock13.RB+.05,45,align=B0)
lh=lh-Pos(0,60,84)*Box(200,100.4,60,align=B0)          # below the sunken front panel of the upper cover
lh=max((K*lh-LOCK-SWI).solids(),key=lambda q:q.volume); save('steering_lock_housing',inside(lh))
save('steering_column_bracket',one(rd('steering_column_bracket')[0]-import_step(OUT+'steering_lock_housing.step').solids()[0]))
# spring nut on top of the one screw pocket of the lower cover (draft 5.5): the screw comes from below through the 6.5 x 7.5 mm hole
M=np.load('trim-parts/source/draft-5/covers55_place.npy'); L=Plane(origin=tuple(M[:3,3]),x_dir=tuple(M[:3,0]),z_dir=tuple(M[:3,2])).location
n_=extrude(RectangleRounded(12,17,1.5),.8); n_=n_+Pos(0,0,.8)*Cone(4.2,3.2,1.2,align=B0)-Cylinder(2.1,30)+Pos(0,8.1,0)*Box(10,.8,4.4,align=B0); n_=one(n_)-Pos(0,-6.2,0)*Box(3,2,5)
save('column_cover_clips',L*Pos(-34.75,-6.75,-48.45)*one(n_))
