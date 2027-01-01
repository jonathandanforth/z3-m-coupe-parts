"""Draft 13.10: panel with the storage box behind the seats, drawn from true planes, arcs and round edges (fitp.py) instead of the smoothed scan.
Local axes: x across, y up the panel (u), z toward the cabin (n). Needs partition.py's helpers and sizes; only the three parts that follow the panel's face are new."""
import sys,time; sys.path[:0]=['work/w/b1310','work/w/build']; T0=time.time()
from base import *
import psurf,ccad
W=sys.argv[1:]; TH=math.radians(32); YS,ZS=2095.,620.
LP=Plane(origin=(0,YS,ZS),x_dir=(1,0,0),z_dir=(0,-math.cos(TH),math.sin(TH))).location; I=LP.inverse()
tick=lambda *a:print(f'[{time.time()-T0:5.1f}]',*a,flush=True)
_B={}
def below(t):
    if t not in _B:
        f=psurf.face(t); s=Solid.extrude(f,Vector(0,0,-420)); _B[t]=s if s.volume>0 else Solid.extrude(-f,Vector(0,0,-420))
    return _B[t]
F2=lambda w:(lambda f:f if f.normal_at().Z>0 else -f)(Face(w))
def shp(h,r):      # right half of an outline from the top or bottom middle, mirrored; corners are true arcs
    p=h+[(-a,b) for a,b in h[::-1]]; q=list(r)+list(r)[::-1]; return F2(ccad.rwire(p,q,lambda x,y:(x,y,0)))
def pz(f,z0,z1): return Solid.extrude(Pos(0,0,z0)*f,Vector(0,0,z1-z0))
def buf(f,r):
    o=offset(f,r,kind=Kind.ARC if r>0 else Kind.INTERSECTION); o=o.faces()[0] if not isinstance(o,Face) else o; return o if o.normal_at().Z>0 else -o
def outline():
    c=[(262,-22),(222,-23.2),(180,-32),(140,-51.5),(112,-80),(96.3,-112),(86.3,-146),(79,-180)]; e=Spline(*c,tangents=[(-1,0),(-.17,-1)]); m=Plane.YZ
    L=[Line((0,238),(338,238)),Line((338,238),(338,-22)),Line((338,-22),(262,-22)),e]; L=[x for x in L]; R=[mirror(x,m) for x in L]
    return F2(Wire(Wire.combine([y for x in L+R+[Line((79,-180),(-79,-180))] for y in x.edges()],tol=1e-4)[0].edges()))
OUT=outline(); OPR=shp([(80,19),(122,38.5),(122,144)],[9,7,14]); CV=shp([(79,-50.5),(114,-37.5),(139.5,-31),(139.5,39.5)],[30,60,1.5,1.5])
shell=lambda p,a,b,z0=-60,z1=110:(pz(p,z0,z1)&below(a))-below(b)
op=pz(OPR,-300,200); tick('outlines',OUT.area,OPR.area,CV.area)
if 'panel' in W:
    m=one(shell(OUT,0,3.)-op-pz(buf(CV,.35),-60,120)); tick('shell',m.is_valid)
    hoop=pz(OUT,-14,40)-pz(buf(OUT,-2.6),-20,60); hoop=(hoop&bx(-340,340,20,240,-20,60)&below(0)); m=one(m+hoop); tick('hoop',m.is_valid)
    m=one(m+((pz(buf(OPR,2.6),-60,120)-op)&below(.4)&bx(-140,140,40.5,160,-60,120))-(below(5.3)))                 # wall round the opening, runs back to the box
    lap=shell(buf(CV,7),2.9,5.2)-pz(buf(CV,-8),-60,120)-pz(buf(OPR,3.7),-60,120)-bx(-200,200,37,60,-80,120); m=one(m+one(lap)); tick('lap',m.is_valid)
    for s in(-1,1):
        x=s*301; m=one(m+(Pos(x,0,-7)*Cylinder(10.6,7,align=(Align.CENTER,Align.CENTER,Align.MIN))-Pos(x,0,0)*Cylinder(8.6,8)-Pos(x,0,0)*Cylinder(2.7,40))-Pos(x,0,0)*Cylinder(8.6,8)-Pos(x,0,0)*Cylinder(2.7,40))
        t=bx(s*37-13,s*37+13,-197,-170,39.4,41.8); t=fil(t,t.edges().filter_by(Axis.Z),4); t-=Pos(s*37,-188.5,40)*extrude(SlotOverall(11,5.6),12,both=True); t=one(t+(bx(s*37-13,s*37+13,-173.4,-170,39.4,70)&below(1.))); m=one(m+t)      # screw tongue on a short web behind the foot
    m=one(m-bx(-400,400,226,227.2,-.9,40)); tick('panel',m.is_valid,len(m.faces())); export_step(LP*m,'trim_storage_box.step')
if 'cover' in W:
    c=one(shell(CV,0,2.8)-op); lip=(pz(CV,-60,120)&(pz(buf(OPR,3.),-60,120)-op)&below(.3))-below(13); c=one(c+one(lip)); tick('cover',c.is_valid)
    for s in(-1,1):
        t=bx(s*58-13,s*58+13,-4,-1.6,28,57.5); t=fil(t,t.edges().filter_by(Axis.Y),3); t-=Pos(s*58,0,39)*Rot(90,0,0)*Cylinder(2.7,20); c=one(c+t)
        t=bx(s*126-1.2,s*126+1.2,-10,22,2,16); c=one(c+(t&below(1)))
    ZF=632.; L=I*Pos(0,21,0)
    fl_=lambda o:make_face(Polyline((-124,2086+o),(-124,2100),(124,2100),(124,2086+o),(78,2044+o),(-78,2044+o),close=True))
    fw=extrude(Pos(0,0,ZF+.6)*(fl_(-2.6)-fl_(0)),60)&bx(-121.9,121.9,2000,2120,600,700)
    for s in(-1,1): fw-=bx(s*58-8.5,s*58+8.5,2036,2050,625,641)+bx(s*58-13.5,s*58+13.5,2036,2050,625,635)        # room for the sheet metal nuts
    c=one(c+one(((L*fw)-op)&below(.3)&pz(buf(CV,-.5),-300,200)))
    for s in(-1,1): c=one(c-L*bx(min(s*122.05,s*124.7),max(s*122.05,s*124.7),2074,2090,655,666))   # end of the lip stops at the box wall
    tick('cover done',c.is_valid,len(c.faces())); export_step(LP*c,'trim_storage_box_cover.step')
if 'rear' in W:      # back plate with the box: as in partition.py, trimmed by the new face
    ZF=632.; YB=2184.; ZB=ZF+5.; L=I*Pos(0,21,0)
    wedge=lambda o:prx([(1995,ZF-2.8*o),(YB+2.8*o,ZF-2.8*o),(YB+8+2.8*o,747+2.8*o),(2106,768+2.8*o),(2096,784+2.8*o),(1995,784+2.8*o)],-122.2-2.7*o,122.2+2.7*o)
    rn=lambda s,r:fil(s,[q for q in s.edges() if q.center().Y>YB-6],r)
    BO,BI=L*rn(wedge(1),15),L*rn(wedge(0),12.3); pl=pz(shp([(334,24),(334,222)],[2,2]),-16.4,-14)
    r=one((BO&below(5.4))+pl); r=one(r-(BI&bx(-130,130,-400,400,-500,300))); tick('tub',r.is_valid)
    ri=shell(buf(OPR,13),3.15,5.6)-pz(buf(OPR,3.2),-90,120)-bx(-200,200,-100,44,-90,150); r=one(r+(ri-BI)); tick('ring',r.is_valid)
    T_=L.inverse()*r; T_=one(T_+bx(-19,19,YB-14,YB+22,ZF-2.8,ZF)-Pos(0,YB+13,ZF)*Cylinder(2.8,20))
    for s in(-1,1): T_-=bx(s*58-14.5,s*58+14.5,2018,2050,ZF-6,ZF+3)
    def ledge(x0,x1,y0,y1,h): return bx(x0,x1,y0,y1,ZF-1,ZF+h)-bx(x0+2.4,x1-2.4,y0+2.4,y1-2.4,ZF-5,ZF+h-2.4)
    LG=[(-98,-29,2066,2112),(29,98,2066,2112),(-98,98,2167,YB+1)]
    for l in LG: T_=T_+ledge(*l,ZB-ZF)
    for x0,x1,y0,y1 in LG[:2]: T_-=bx(x0+2.4,x1-2.4,y0+2.4,y1-2.4,ZF-5,ZF+.5)
    for s in(-1,1): T_-=Pos(s*54,2089,ZF)*extrude(SlotOverall(16,8),12,both=True)
    T_-=Pos(0,2068,ZB)*Cylinder(4.3,20); T_=one(T_); LQ=L.inverse()
    for s in(-1,1):
        for u in(30,107): T_=one(T_-LQ*Pos(s*290,u,-15)*Cylinder(2.7,12))
        T_=one(T_-LQ*bx(s*126-1.5,s*126+1.5,-10.3,22.3,-20,16.3)-bx(min(s*124.65,s*130),max(s*124.65,s*130),2056,2087,ZF-6,648))
    T_=Pos(0,21,0)*T_; tick('rear done',T_.is_valid,len(T_.faces())); export_step(T_,'trim_storage_box_rear.step')
