# draft 13.2: gas pedal longer and with more lean, its foot on the flat floor beside the tunnel. Top from the car's own scan, foot from the photo of the driver's footwell (camera solved again), 1 to 1.5 cm at the foot.
import os,sys; sys.path.insert(0,'work/w/build')
from base import *
from surfmesh import fmesh
D='work/w/c13/new/'
import numpy as np
T,F_=np.array([237.,686.,403.]),np.array([302.,757.,198.]); c=(T+F_)/2; L=float(np.hypot(*(F_-T)[1:])); tilt=float(np.degrees(np.arctan2(T[2]-F_[2],F_[1]-T[1]))); k=(F_-T)[0]/L; print('length',round(L,1),'tilt',round(tilt,1),'lean',round(k,3))
H=L/2; gt=lambda y:22.25+(7.5/L)*y; gm=lambda y:k*y; YT,YB_=-H,H
g=extrude(make_face(Polyline((gm(YB_)-gt(YB_),YB_),(gm(YB_)+gt(YB_),YB_),(gm(YT)+gt(YT),YT),(gm(YT)-gt(YT),YT),close=True)),12); g=one(Pos(0,0,-6)*g)
g=fil(g,g.edges().filter_by(Axis.X)+g.faces().sort_by(Axis.Z)[-1].edges().filter_by(Axis.X,reverse=True),2.6)
for i in range(5): g+=polyloft([[(gm(yy)+gt(yy)/24*(-17.6+i*8.8+u),yy,z_) for u,z_ in((-3.1,5.5),(3.1,5.5),(2.7,7.7),(-2.7,7.7))] for yy in(YB_-4,YT+4)])
g-=polyloft([[(gm(yy)+a*(gt(yy)-2.6),yy,z_) for a,z_ in((-1,-7),(1,-7),(1,2.4),(-1,2.4))] for yy in(YT+12,YB_-44)])
for yy in(56,20,-16,-52): g+=Pos(gm(yy),yy,-1.6)*Box(2*gt(yy)-3.4,1.8,8.6)
LOC=Location(tuple(c),(-tilt,0,0)); g=LOC*one(g)
HX=float(F_[0]); z0=192.; dz=z0-204.; dy=float(F_[1])-744.8; ax_=(752.4+dy,216.4+dz)
hg=extrude(make_face(Polyline((HX-26,731+dy),(HX+26,731+dy),(HX+26,761+dy),(HX+20,763+dy),(HX-20,763+dy),(HX-26,761+dy),close=True)),3.2); hg=Pos(0,0,z0)*hg
for x in(HX-26.6,HX+22.9): hg+=prx([(743+dy,z0+.5),(762+dy,z0+.5),(758.4+dy,z0+14.4),(752.4+dy,z0+18.1),(746.4+dy,z0+14.4)],x,x+3.7)
hg+=Pos(HX,*ax_)*Rot(0,90,0)*Cylinder(4.2,52)
for x in(HX-10,HX+10): hg-=Pos(x,738+dy,z0)*Cylinder(2.3,12); hg-=Pos(x,738+dy,z0+3.4)*Cylinder(4.2,2.)
hg=one(hg)
g=one(g-Pos(HX,*ax_)*Rot(0,90,0)*Cylinder(4.6,80)-bx(HX-28,HX-22.4,734+dy,772+dy,z0-8,z0+22)-bx(HX+22.4,HX+28,734+dy,772+dy,z0-8,z0+22)-bx(200,360,728,785,z0-19,z0+4.4))
# throttle lever: from the cross shaft down to a pad that lies against the back of the pedal near its top
back=lambda z,off:(lambda t:np.array([T[0]+(F_-T)[0]*t,T[1]+(F_-T)[1]*t,T[2]+(F_-T)[2]*t])-np.array([0,np.sin(np.radians(tilt)),np.cos(np.radians(tilt))])*off)((T[2]-z)/(T[2]-F_[2]))
e=back(374.,9.5); print('lever end',e.round(1))
th=tube([(305,652,508),(304,656,478),(299,660,446),(285,666,412),tuple(e+[6,-3.,14]),tuple(e)],4.2)+cyl((244,650,512),(1,0,0),5,88)+cyl((300,650,512),(1,0,0),8,10)
p=LOC.inverse() if callable(getattr(LOC,'inverse',None)) else LOC.inverse
th=one(th)+Location(tuple(e),(-tilt,0,0))*Pos(0,0,1.)*Box(17,13,4); hull=LOC*Pos(0,0,2.5)*extrude(make_face(Polyline((gm(YB_)-gt(YB_),YB_),(gm(YB_)+gt(YB_),YB_),(gm(YT)+gt(YT),YT),(gm(YT)-gt(YT),YT),close=True)),12); hull=LOC*Pos(0,0,-6.3)*extrude(make_face(Polyline((gm(YB_)-gt(YB_),YB_),(gm(YB_)+gt(YB_),YB_),(gm(YT)+gt(YT),YT),(gm(YT)-gt(YT),YT),close=True)),15)
th=one(one(th)-hull)
st=import_step(os.path.realpath('work/w/c13/all/gas_pedal_floor_stop.step')); st=[Pos(-30,0,0)*q for q in st.solids()]
for n,S in(('gas_pedal',[g]),('gas_pedal_hinge',[hg]),('throttle_lever',[th]),('gas_pedal_floor_stop',st)):
    q=S[0] if len(S)==1 else Compound(S); m=fmesh(q,.05,.35); export_step(q,D+n+'.step'); m.export(D+n+'.stl'); b=q.bounding_box(); print(n,[(x.is_valid if isinstance(x.is_valid,bool) else x.is_valid()) for x in S],m.is_watertight,len(m.faces),round(m.volume),[round(v) for v in(b.min.X,b.max.X,b.min.Y,b.max.Y,b.min.Z,b.max.Z)])
