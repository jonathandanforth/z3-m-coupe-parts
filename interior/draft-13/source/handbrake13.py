"""Handbrake of the center console, drawn with the brake on, as it stood in the owner's photos of 31 December (lever 25.5 degrees up).
Lever axes: origin at the rear end of the lever's top face, u forward along the lever, v up, w toward the passenger. Measured from three photos with solved cameras and two scans (3 mm)."""
import sys; sys.path.insert(0,'work/w/build')
from ccad import *
from build123d import *
import numpy as np,math
from surfmesh import fmesh
O_=Vector(45.4,1749.,469.); TH=math.radians(25.5)
LP=Plane(origin=O_,x_dir=(0,-math.cos(TH),math.sin(TH)),z_dir=(-1,0,0)); LL=LP.location
PIV=(-19.,-52.)          # axle of the lever (u,v)
def car(u,v,w=0.): return LP.from_local_coords(Vector(u,v,w))
def one(s):
    if isinstance(s,(list,ShapeList)): L=list(s)
    else: L=list(s.solids())
    return max(L,key=lambda q:q.volume)
def out(n,parts,tol=.05):
    c=Compound(children=[Solid(p.wrapped) for p in parts]) if len(parts)>1 else parts[0]
    export_step(c,f'work/w/c13/out/{n}.step'); fmesh(c,tol,.25).export(f'work/w/c13/out/{n}.stl')
    say(n,all(p.is_valid for p in parts),len(parts),'solids',round(sum(p.volume for p in parts)/1e3,2),'cm3')
def prism(pts,rad,w0,w1): return Solid.extrude(Face(rwire(pts,rad,lambda x,y:(x,y,w0))),Vector(0,0,w1-w0))      # outline u,v
def plan(pts): return Solid.extrude(Face(Wire.make_polygon([Vector(u,-140,w) for u,w in pts],close=True)),Vector(0,240,0))   # outline u,w
cyl_=lambda u,v,r,w0,w1:Pos(u,v,(w0+w1)/2)*Cylinder(r,w1-w0)
def tcyl(p,d,r,h): return Plane(origin=tuple(p),z_dir=tuple(d)).location*Cylinder(r,h,align=(Align.CENTER,Align.CENTER,Align.MIN))
def thex(p,d,af,h,turn=0.):
    b=Plane(origin=tuple(p),x_dir=tuple(Vector(1,0,0)*math.cos(turn)+Vector(0,0,1).cross(Vector(0,0,1))),z_dir=tuple(d)).location*extrude(RegularPolygon(af/2,6,major_radius=False),h); c=Plane(origin=tuple(p),z_dir=tuple(d)).location*Cone(af*.577+.9,af*.577-.9,1.8+0*h,align=(Align.CENTER,Align.CENTER,Align.MIN))
    return b
def fil(s,es,r,tag=''):
    for k in(1,.8,.6,.4):
        try:
            t=s.fillet(r*k,es)
            if t.is_valid and t.volume>0: return t
        except Exception: pass
    say('fillet skipped',tag); return s
# ---------------------------------------------------------------- lever: pressed steel, open below
Pw=[(-80,12.),(-5,5.8),(112,3.7),(222,-5.)]; Dw=[(-80,4.),(-19,-2.9),(112,-17.5),(222,-26.2)]
UV=[(-8,0),(2,1.2),(8,4.5),(106,4.5),(126,15.),(215,12.),(215,-5.),(128,-1.5),(112,-19.),(82,-28),(66,-36),(41,-60),(4,-66),(-19,-73),(-46,-66),(-66,-54),(-69,-43),(-60,-29)]
RV=[1,2,0,18,18,0,0,10,10,14,8,8,30,22,20,8,5,6]
def lever():
    wedge=plan(Pw+Dw[::-1]); B=one(prism(UV,RV,-40,20)&wedge)
    top=[e for e in B.edges() if e.length>3 and min((e@.5).Y,(e@.1).Y)>3.5 and abs((e%.5).Z)<.3 and 7<(e@.5).X<216]
    B=fil(B,top,4.2,'top of the lever'); say('lever body',B.is_valid,len(B.faces()))
    t=1.5; pi=[(u,w-t) for u,w in Pw]; di=[(u,w+t) for u,w in Dw]; wi=plan(pi+di[::-1])
    I=one(prism([(8.,3.),(106.,3.),(126.,13.5),(222.,10.4),(222.,-120),(8.,-120)],[0,18,18,0,0,0],-40,20)&wi)
    I=fil(I,[e for e in I.edges() if e.length>3 and (e@.5).Y>2. and abs((e%.5).Z)<.3 and 9<(e@.5).X<220],2.7,'inside')
    J=one(prism([(-100,60),(8.1,60),(8.1,-120),(-100,-120)],[0]*4,-40,20)&wi)
    L=one(B-I-J); say('hollow',L.is_valid,round(L.volume/1e3,1))
    C=[cyl_(*PIV,14.05,-20,20),cyl_(36,-17,5.,0,12),prism([(50,-23),(69,-23),(69,-14),(50,-14)],[4.49]*4,0,12),cyl_(16.6,-50,4.05,-20,20),cyl_(65,-31,3.05,-20,20)]
    L=one(L-C)
    # small crimp through both sides in front of the cable plate
    for s in(1,-1):
        w=float(np.interp(83,*zip(*(Pw if s>0 else Dw)))); L=one(L-cyl_(83,-12,6.,*((w-.7,w+5) if s>0 else (w-5,w+.7))))
    return L
def holes_ok(L): return L.is_valid
PWW=lambda u:float(np.interp(u,*zip(*Pw))); DWW=lambda u:float(np.interp(u,*zip(*Dw)))
def pins():
    u,v=PIV; a,b=DWW(u),PWW(u); R=[]
    bush=one([one(cyl_(u,v,14.,a-.2,b+4.2)+cyl_(u,v,15.6,b,b+1.3)+cyl_(u,v,15.,b+4.,b+5.2)+cyl_(u,v,15.6,a-1.3,a))-cyl_(u,v,12.3,-30,40)]); R.append(bush)
    u,v=16.6,-50; a,b=DWW(u),PWW(u); p=one(cyl_(u,v,4.,a-1,b+1)+cyl_(u,v,6.5,b,b+1.2)+prism([(u+5*math.cos(t),v+5*math.sin(t)) for t in np.radians(np.arange(0,360,60))],[.0]*6,b+1,b+6.4)+cyl_(u,v,5.5,a-1.8,a)); R.append(p)
    u,v=65,-31; a,b=DWW(u),PWW(u); p=one(cyl_(u,v,3.,a-.5,b+.5)+cyl_(u,v,4.4,b,b+1.5)+cyl_(u,v,4.4,a-1.5,a)); R.append(fil(p,[e for e in p.edges() if e.geom_type==GeomType.CIRCLE and abs(abs((e@0).Z-(a+b)/2)-(b-a)/2-1.5)<.05],.9,'rivet'))
    return R
# ---------------------------------------------------------------- cables: car axes
TA=math.radians(43.); TD=Vector(0,-math.cos(TA),math.sin(TA)); TIP={'P':Vector(36.6,1659.,440.6),'D':Vector(56.7,1658.9,440.5)}
at=lambda k,d:TIP[k]-TD*d          # d mm behind the tip
def plate():
    a,b=at('P',25.),at('D',25.); pl=Plane(origin=tuple((a+b)/2),x_dir=(1,0,0),z_dir=tuple(TD)); h=(b-a).length/2; yy=9.4
    f=pl.location*extrude(SlotCenterToCenter(2*h,2*yy),-2.5); f=one(f)
    for k in('P','D'): f=one(f-tcyl(at(k,40),TD,3.3,40))
    return f
def nuts():
    R=[]
    for k in('P','D'):
        j=one(tcyl(at(k,24.95),TD,8.9,1.8)+thex(at(k,23.3),TD,13.,8.)-tcyl(at(k,40),TD,3.02,60)); q=one(thex(at(k,15.2),TD,10.,5.)-tcyl(at(k,40),TD,3.02,60)); R+=[j,q]
    return R
def threads():
    R=[]
    for k in('P','D'):
        s=tcyl(at(k,34.),TD,3.,34.-.6); c=Plane(origin=tuple(at(k,.6)),z_dir=tuple(TD)).location*Cone(3.,2.4,.6,align=(Align.CENTER,Align.CENTER,Align.MIN)); s=one(s+c)
        for i in range(11): s=one(s-(tcyl(at(k,1.6+i),TD,4.,.5)-tcyl(at(k,2.6+i),TD,2.5,3.)))
        R.append(s)
    return R
AX={'P':[at('P',27.6),(33.4,1696.,407.5),(29.,1735.,381.5),(26.,1762.,367.5),(23.5,1788.,360.)],'D':[at('D',27.6),(57.6,1696.,407.),(56.6,1718.,388.5),(54.4,1750.,371.5),(51.,1788.,360.)]}
def tubes():
    R=[]
    for k,P in AX.items():
        p=[Vector(*q) if not isinstance(q,Vector) else q for q in P]; e=Edge.make_spline(p,tangents=[-TD,(p[-1]-p[-2]).normalized()]); w=Wire([e]); o=sweep(Plane(origin=e@0,z_dir=e%0)*Circle(6.2),path=w); i=sweep(Plane(origin=e@0,z_dir=e%0)*Circle(3.1),path=w); R.append(one(one(o)-one(i)))
    return R
# ---------------------------------------------------------------- base: web between the sides of the lever, two feet, two bolts. Web runs 6.2 degrees out of line
YW=.108; WX=lambda y:45.-YW*(y-1744.)      # face toward the driver
WPL=Plane(origin=(45.,1744.,414.),x_dir=tuple(Vector(-YW,1,0).normalized()),z_dir=tuple(Vector(-1,-YW,0).normalized()))     # x rearward, y = up or down, z toward the passenger
SG=1. if WPL.y_dir.Z>0 else -1.
def web():
    k=math.sqrt(1+YW*YW); R_=58.; arc=[(-R_*math.cos(a),R_*math.sin(a)) for a in np.radians(np.linspace(26,80,13))]; teeth=[]
    for i,(y,z) in enumerate(arc):
        teeth.append((y,z))
        if i<12: a=math.radians(26+54/12*(i+.28)); r=R_-3.4; teeth.append((-r*math.cos(a),r*math.sin(a)))
    P=[(-69,-31),(-59,-21)]+teeth+[(26,24),(60,-12),(88,-20),(109,-32),(109,-68),(70,-68),(46,-62),(0,-44),(-44,-33)]; rad=[3,8]+[0]*len(teeth)+[12,10,12,6,0,14,20,30,8]
    f=Face(rwire([(y*k,z*SG) for y,z in P],rad,lambda x,y:tuple(WPL.from_local_coords(Vector(x,y,0))))); w=Solid.extrude(f,WPL.z_dir*3.)
    w=one(w-WPL.location*Pos(0,0,1.5)*Cylinder(14.5,8)); 
    sl=[(r*-math.cos(a)*1.,r*math.sin(a)*SG) for r,q in((31.,(8,48)),(40.4,(48,8))) for a in np.radians(np.linspace(*q,9))]; w=one(w-Solid.extrude(Face(Wire.make_polygon([WPL.from_local_coords(Vector(x,y,-1)) for x,y in sl],close=True)),WPL.z_dir*5.))      # the pawl's pin moves with the lever in this slot (not visible, needed for the movement)
    return w
def strip(path,wd,t,yc,dirn):   # bent strip: path in (x,z), width along the web direction
    a=Vector(-YW,1,0).normalized()*(wd/2); L=[Vector(x,yc,z) for x,z in path]; n=[]
    for i in range(len(L)):
        d=(L[min(i+1,len(L)-1)]-L[max(i-1,0)]).normalized(); n.append(Vector(-d.Z,0,d.X)*t)
    lo=[p-a for p in L]; up=[p+q-a for p,q in zip(L,n)]; f=Face(Wire.make_polygon(lo+up[::-1],close=True)); return one(Solid.extrude(f,a*2))
BF,BR=Vector(-4.,1686.5,361.5),Vector(-15.,1849.,343.5)
def foot(y0,c,zweb,wd,sq=None):
    x0=WX(y0)-3.; pts=[(x0+.5,zweb),(x0+.5,c.Z+14),(x0-9,c.Z+2.5),(x0-16,c.Z),(c.X,c.Z)]; s=strip(pts,wd,3.,y0,1)
    e=Pos(c.X,c.Y,c.Z+1.5)*Cylinder(wd/2,3.) if 1 else None
    s=fil(s,[q for q in s.edges() if abs(abs((q%.5).Y)-1)<.02 and q.length>wd*.8 and (q@.5).Z<zweb-2 and (q@.5).X<x0-1 and (q@.5).X>c.X+2],3.,'foot bend')
    s=one(s+e); s=one(s-Pos(c.X,c.Y,c.Z)*Cylinder(4.3,20))
    if sq: s=one(s-Pos(sq[0],sq[1],c.Z)*Rot(0,0,-6.2)*Box(8,8,20))
    return s
def base():
    w=web(); f1=foot(1686.5,BF,386.,22.); f2=foot(1849.,BR,372.,26.,(1.,1849.)); s=one(w+[f1,f2]); say('base',s.is_valid,len(s.faces())); return s
def bolts():
    R=[]
    for c in(BF,BR):
        p=Vector(c.X,c.Y,c.Z+3.); b=one(tcyl(p,(0,0,1),8.8,1.6)+thex(p+Vector(0,0,1.5),(0,0,1),13.,6.)+tcyl(p-Vector(0,0,19),(0,0,1),4.,20)); R.append(b)
    return R
# ---------------------------------------------------------------- warning light switch on the driver's side of the web
def switch():
    a=-math.atan(YW); L=Location((WX(1818.5)+.1,1818.5,402.),(0,0,-math.degrees(a))); B=Pos(8.,0,-6.5)*Box(15.8,23,13.); B=one(L*B); B=fil(B,B.edges().filter_by(Axis.Z),1.6,'switch'); B=fil(B,[e for e in B.edges() if (e@.5).Z>401.9],.8,'switch top')
    pl=one(L*(Pos(8.,-15.5,-6.)*Box(4.,7.,4.))); sc=one(L*(Pos(11.,6.,1.)*Cylinder(3.3,2.))); blade=one(L*(Pos(14.,-2.,6.)*Box(.8,6.3,12.))); return [one(B+pl)],[sc,blade]
if __name__=='__main__':
    w=sys.argv[1:] or ['lever','pins','cable','base','switch']
    if 'lever' in w or 'pins' in w: LV=LL*lever(); out('handbrake_lever',[LV]); out('handbrake_pins',[one(LL*p-LV) for p in pins()])
    if 'cable' in w: out('handbrake_cable_plate',[plate()]); out('handbrake_cable_nuts',nuts()); out('handbrake_cable_ends',threads()); out('handbrake_cable_tubes',tubes())
    if 'base' in w: out('handbrake_base',[base()]); out('handbrake_base_bolts',bolts())
    if 'switch' in w: a,b=switch(); out('handbrake_switch',a); out('handbrake_switch_contacts',b)
