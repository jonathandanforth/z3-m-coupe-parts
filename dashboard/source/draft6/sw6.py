"""Console switches redrawn from the owner's close-up (symbols, caps, frames) and the pulled-out switch (housing). Places from the console scan."""
from build123d import *
import numpy as np, trimesh
from math import cos,sin,radians as rd
from OCP.gp import gp_Trsf,gp_Ax3,gp_Pnt,gp_Dir
SRC='m-coupe-master/source/console-switches/'
W,H=22.4,41.2; RS=10.6; K=W/21.6
src=import_step(SRC+'switch_row.step').solids(); sy=import_step(SRC+'switch_symbols.step').solids()
v=lambda p: np.array([p.X,p.Y,p.Z])
yy=v(src[1].center())-v(src[2].center()); yy/=np.linalg.norm(yy)
poses=[]
for i in(0,3,6,8,10):
    f=max([f for f in src[i].faces() if f.geom_type==GeomType.PLANE],key=lambda f:f.area); n=-v(f.normal_at()); n/=np.linalg.norm(n); y=yy-n*(yy@n); y/=np.linalg.norm(y)
    b=[f.position_at(u,w) for u in(0,1) for w in(0,1)]; c=np.mean([v(q) for q in b],0)+n*2.4; poses.append((c,np.cross(y,n),y,n))
RAW=poses; _a,_b=poses[0][0],poses[4][0]; poses=[(_a+(_b-_a)*i/4,)+q[1:] for i,q in enumerate(poses)]   # even pitch, the scan wanders by 0.4 mm
LOC=[Plane(origin=tuple(c),x_dir=tuple(x),z_dir=tuple(n)).location for c,x,y,n in poses]
for c,x,y,n in poses: print(c.round(1),x.round(3),y.round(3),n.round(3))
cyl=lambda r,x,y,a,b: Pos(x,y,(a+b)/2)*Cylinder(r,b-a)
box=lambda x0,x1,y0,y1,z0,z1: Pos((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)*Box(x1-x0,y1-y0,z1-z0)
stad=lambda r,h,a,b: Pos(0,0,a)*extrude(SlotCenterToCenter(2*h,2*r,rotation=90),b-a)
def ball(y,top=2.85,o=0): return Pos(0,y,top-RS)*Sphere(RS-o)
def cap(y,r=7.95,top=2.85):
    c=cyl(r,0,y,-1.25,4)&ball(y,top); return c.solids()[0]
# --- symbols, in mm from the centre of each cap (x right, y up the panel), read off the straightened photo
def poly(*P):
    a=sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P))); return Polygon(*(P if a>0 else P[::-1]),align=None)
def stroke(P,w,closed=False):
    out=None; P=[np.array(p,float) for p in P]; Q=P+[P[0]] if closed else P
    for a,b in zip(Q[:-1],Q[1:]):
        d=np.linalg.norm(b-a); s=Pos(*((a+b)/2))*Rot(0,0,np.degrees(np.arctan2(*(b-a)[::-1])))*Rectangle(d,w); out=s if out is None else out+s
    for p in (Q if closed else Q[1:-1]): out+=Pos(*p)*Circle(w/2)
    return out
def seat(dx,dy,ar,tip):
    w=.34; g=stroke([(-2.68,1.62),(-1.86,-.2),(1.78,-.2),(2.98,4.18),(2.78,4.42),(2.5,4.4),(2.3,4.15),(1.28,1.28),(-2.5,1.72)],w,True)
    for x in ar:
        pts=[(x,-.9),(x+.12,-.2),(x+.27,.35),(x+.33,.9),(x+.27,1.4),(x+.1,1.95),(x+.02,tip-.75)]
        g+=stroke(pts,w)+Pos(0,0)*poly((x-.37,tip-.85),(x+.37,tip-.85),(x+.06,tip-.05),(x-.06,tip-.05))
    return Pos(dx,dy)*g
def snow(cy=.3):
    R_,w=2.83,.5; V=[np.array([R_*cos(rd(90+60*i)),R_*sin(rd(90+60*i))]) for i in range(6)]; g=stroke(V,w,True)
    for i in range(6):
        u=V[i]/R_; g+=stroke([V[i],V[i]+u*2.35],w)
        for j in(1,-1):
            e=V[i]-V[(i+j)%6]; g+=stroke([V[i],V[i]+e/np.linalg.norm(e)*1.25],w)
    return Pos(0,cy)*g
def recirc(R_=4.2,w=.5):
    g=None; P=lambda r,a: (r*cos(rd(a)),r*sin(rd(a)))
    for k in range(3):
        a0,a1=200-120*k,117-120*k; n=14; A=np.linspace(a0,a1,n); s=poly(*[P(R_-w/2,a) for a in A],*[P(R_+w/2,a) for a in A[::-1]])+poly(P(R_+.56,a1+1),P(R_-.56,a1+1),P(R_+.12,a1-20)); L_=(L_ if k else [])+[s]
    return Sketch()+L_
def big(s):
    from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
    t=gp_Trsf(); t.SetScale(gp_Pnt(0,0,0),K); return Solid(BRepBuilderAPI_Transform(s.wrapped,t,True).Shape())
FACE,SYM,BODY,YEL,BULB,PLUG,CLIP,GREY=[[] for _ in range(8)]
def inlay(c,y,g,top=2.85):
    p=Pos(0,y,-.5)*extrude(g,4.5); skin=ball(y,top)-ball(y,top,.4); m=(p&skin)&c; m=[s for s in m.solids() if s.volume>.002]; r=c
    for s in m: r=r-s
    return r.solids()[0],m
def plate():
    b=(Pos(0,0,-2.4)*extrude(RectangleRounded(W,H,1.5),2.4)).solids()[0]; return b.fillet(.5,b.faces().sort_by(Axis.Z)[-1].edges())
hi,lo=seat(0,-3.0,(-1.38,-.38,.62),3.25),seat(0,-.17,(-.33,),3.25)
for i,k in enumerate(['seat','ac','defrost','asc','seat']):
    L=LOC[i]; P=plate(); parts=[]; sm=[]
    if k in('seat','ac'):
        if k=='seat': P=P-stad(8.2,8.6,-1.3,1)
        for y,g in((8.6,hi if k=='seat' else snow()),(-8.6,lo if k=='seat' else recirc())):
            if k=='ac': P=P-cyl(8.05,0,y,-1.3,1)
            c,m=inlay(cap(y,7.95 if k=='seat' else 7.8),y,g); parts.append(c); sm+=m
        if k=='seat': q=stad(7.6,8.6,-1.3,-.35)+parts[0]+parts[1]; parts=q.solids(); print('rocker',len(parts),[round(t.volume) for t in parts])
    else:   # rear defrost and ASC: caps and symbols from the console scan, brought to the frame size of the photo
        P=P-stad(8.79,8.6,-1.3,1)
        j={'defrost':7,'asc':9}[k]; c=v(src[j].center()); near=[s for s in sy if abs(s.center().X-src[(0,3,6,8,10)[i]].center().X)<9]
        loc=lambda s: big(Plane(origin=tuple(RAW[i][0]),x_dir=tuple(RAW[i][1]),z_dir=tuple(RAW[i][3])).location.inverse()*s)
        parts=[loc(src[j])]; sm=[loc(s) for s in near]
    FACE+= [L*q for s in [P]+parts for q in s.solids()]; SYM+=[L*s for s in sm]
    # --- housing behind the frame, sizes from the switch lying pulled out in the stripped console
    n=box(-9.3,9.3,-18.4,18.4,-9.6,-2.4)
    for sx in(1,-1):
        n-=box(*sorted((sx*8.1,sx*9.4)),-17.4,-9.6,-9.0,-3.2); n-=box(*sorted((sx*8.1,sx*9.4)),8.8,17.4,-9.0,-3.2)
        for y in(-16.3,-10.7,10.7,16.3): n+=box(*sorted((sx*8.1,sx*9.3)),y-.3,y+.3,-9.0,-3.2)
        n-=Pos(sx*9.3,0,-4.4)*Rot(0,90,0)*Cylinder(1.15,3); n-=box(*sorted((sx*8.9,sx*9.4)),-2.2,2.2,-9.61,-7.4)
    b=box(-9.7,9.7,-18.1,18.1,-23.8,-9.6); b=b.solids()[0].chamfer(.5,None,b.edges().filter_by(Axis.Z))
    LUG=[(sx,y) for sx in(1,-1) for y in(9.0,-9.0)]
    for sx,y in LUG: b-=box(*sorted((sx*8.7,sx*9.8)),y-2.6,y+2.6,-21.7,-19.0)
    b-=box(-8.5,8.5,-16.2,16.2,-24,-14)
    BODY+=[L*q for q in (n+b).solids()]
    yb=box(-9.2,9.2,-16,5.2,-39.3,-23.9)+box(-9.2,9.2,5.2,16,-32.2,-23.9)+box(-8.3,8.3,-16,16,-23.9,-14.2)
    yb-=box(-8.0,8.0,-14.8,14.8,-38.1,-14.0)     # hollow, open to the front
    yb-=box(-6.4,6.4,6.6,14.0,-33,-28)          # plug window
    for sx in(1,-1):
        for y in(1.0,-5.0,-11.0): yb-=Pos(sx*9,y,-31.2)*Rot(0,90,0)*extrude(SlotOverall(12,3.3),1.5,both=True)
        yb-=box(*sorted((sx*7.9,sx*9.3)),9.7,11.9,-28.6,-27.2)
        yb+=box(*sorted((sx*8.2,sx*9.95)),6.7,11.3,-21.5,-19.2)+box(*sorted((sx*8.2,sx*9.95)),-11.3,-6.7,-21.5,-19.2)
    for y in(1,-1): yb+=box(-3,3,*sorted((y*15.9,y*18.3)),-25.2,-23.9)
    YEL+=[L*q for q in yb.solids()]
    for y in(1.0,-5.0,-11.0):
        q=Pos(0,y,-29.5)*Cylinder(1.45,7.4)+Pos(0,y,-25.8)*Sphere(1.45); BULB.append(L*q.solids()[0])
        GREY.append(L*box(-1.8,1.8,y-1.6,y+1.6,-37.9,-33.25))
    p=box(-6.2,6.2,6.9,13.7,-39.4,-24.6); p=p.solids()[0].chamfer(.5,None,p.edges().filter_by(Axis.Z)); p+=box(-4.2,4.2,5.5,6.9,-39.2,-33.0)
    for sx in(1,-1):
        for z in(-34.6,-36.9): p+=Pos(sx*6.2,10.3,z)*Sphere(1.05)
    PINS=[(x,y) for x in(-4.5,-1.5,1.5,4.5) for y in(8.7,11.9)]
    for x,y in PINS: p-=cyl(.85,x,y,-39.6,-36.5)
    PLUG+=[L*q for q in p.solids()]
    for s in(1,-1):   # flat spring at each end, holds the switch in the trim
        pts=[(-9.4,18.45),(-5.2,21.0),(-2.7,20.6)]; pl=[(0,s*y,z) for z,y in pts]
        ln=[(np.array(a),np.array(b_)) for a,b_ in zip(pl[:-1],pl[1:])]; q=None
        for a,b_ in ln:
            d=b_-a; m=(a+b_)/2; r=Plane(origin=tuple(m),x_dir=(1,0,0),z_dir=tuple(np.cross([1,0,0],d)))*Box(5,np.linalg.norm(d)+.25,.35); q=r if q is None else q+r
        CLIP+=[L*t for t in q.solids()]
FACE.append(src[13])
def save(L_,n):
    c=Compound(children=[]) if not L_ else Compound(L_); export_step(c,f'sw6/{n}.step'); export_stl(c,f'sw6/{n}.stl',tolerance=.03,angular_tolerance=.2)
    m=trimesh.load(f'sw6/{n}.stl'); print(n,len(L_),'solids valid',all(s.is_valid for s in L_),'faces',len(m.faces),'watertight',m.is_watertight,m.bounds.round(0).tolist())
if __name__=='__main__':
    for l,n in((FACE,'switch_row'),(SYM,'switch_symbols'),(BODY,'switch_housings'),(YEL,'switch_rear_housings'),(BULB,'switch_bulbs'),(GREY,'switch_bulb_sockets'),(PLUG,'switch_plugs'),(CLIP,'switch_springs')): save(l,n)
    import json; json.dump(dict(switch_row='2b2c2e',switch_symbols='e6e4d6',switch_housings='3b3e40',switch_rear_housings='e8bb12',switch_bulbs='eceae4',switch_bulb_sockets='6d6656',switch_plugs='b8407a',switch_springs='b0a48c'),open('sw6/col.json','w'))
