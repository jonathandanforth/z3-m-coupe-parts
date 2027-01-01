"""End cover of the roller case, rebuilt from the owner's five broken pieces (photo and scan on the sizing sheet, caliper).
Local axes (mm): x from the inner edge outward, y rearward (0 = rear point), z up; all heights are the INSIDE of the skin."""
from lib import *
import numpy as np
from scipy.spatial.transform import Rotation as Ro
from OCP.gp import gp_Trsf
P_=[1.27,.79,-.85,.08,-4.27,-3.13,22.64,-69.36,15.35,-3.73,1.55,62.4,-40.42,21.27,-9.5,-30.56,68.36,8.46,-72.09,-1.16,48.56,40.03,21.67,-42.07,14.73]
import os
if os.path.exists(os.path.dirname(os.path.abspath(__file__))+'/soft.npy'): P_=list(np.load(os.path.dirname(os.path.abspath(__file__))+'/soft.npy'))
POSE=(532.5,2296.4,834.3,-16.8,-1.9,-.4)     # place in the car: matched to the silver and the black car's photos and to the case
WALL=2.54; RIB=1.41; PRIB=2.0; GAP=8.9       # the owner's caliper, 2026-12-29
def smin(a,b,r): h=np.maximum(r-abs(a-b),0)/r; return np.minimum(a,b)-h**3*r/6.
def Zi(x,y):
    p=P_;u=(x-50)/50;v=(y+70)/60
    roof=p[0]+p[1]*u+p[2]*v+p[3]*u*u+p[4]*v*v+p[5]*u*v
    side=p[6]+p[7]*u+p[8]*v+p[9]*u*v+p[10]*v*v+p[24]*u*u
    fr=p[11]+p[12]*u+p[13]*v+p[14]*u*u+p[15]*u*v+p[23]*v*v
    re=p[16]+p[17]*u+p[18]*v+p[19]*u*u
    return smin(smin(smin(roof,side,abs(p[20])),re,abs(p[22])),fr,abs(p[21]))
def under(off,down=0.):
    """everything below the skin's inside moved outward by off (square to the skin) and down by down"""
    xs=np.linspace(-14,112,29); ys=np.linspace(-182,14,43); g=[]
    for x in xs:
        r=[]
        for y in ys:
            e=.05; z=Zi(x,y); n=np.array([-(Zi(x+e,y)-Zi(x-e,y))/(2*e),-(Zi(x,y+e)-Zi(x,y-e))/(2*e),1.]); n/=np.linalg.norm(n)
            q=np.array([x,y,z])+n*off; r.append(V(float(q[0]),float(q[1]),float(q[2]-down)))
        g.append(r)
    f=cq.Face.makeSplineApprox(g,tol=.02,minDeg=3,maxDeg=5)
    return cq.Workplane(cq.Solid.extrudeLinear(f,V(0,0,-230)))
# outline seen square to the roof, measured on the pieces; inner edge, rear edge, rounded tip, outer edge, bottom edge of the front, inner edge of the front
def outline(z0=-200,h=260):
    w=cq.Workplane('XY',origin=(0,0,z0)).moveTo(0,-137).lineTo(0,-14.5).spline([(1.1,-10.6),(4.2,-7.9),(9.5,-6.7)],tangents=[(0,1),(1,.06)],includeCurrent=True).lineTo(21,-5.5)
    w=w.spline([(27.4,-3.0),(33.5,0)],tangents=[(1,.05),(1,.35)],includeCurrent=True).lineTo(66,-6.2).spline([(72.5,-8.2),(78.6,-11.9),(83.2,-17.2),(85.8,-24.5)],tangents=[(1,-.19),(.12,-1)],includeCurrent=True)
    w=w.lineTo(97.2,-127).lineTo(97.6,-141).spline([(94,-150.6),(87,-154.4),(70,-158.6),(52,-163),(43,-165.6),(35.2,-167.2)],includeCurrent=True)
    w=w.spline([(33.6,-164),(30.6,-159.5),(25.8,-154.5),(15.1,-148.2),(3.6,-142.3),(0,-140.5)],includeCurrent=True).close()
    return w.extrude(h)
def strip(a,b,t,z0=-140,z1=20,ea=0,eb=0):
    a,b=np.array(a,float),np.array(b,float); d=(b-a)/np.linalg.norm(b-a); n=np.array([-d[1],d[0]])*t/2; a=a-d*ea; b=b+d*eb
    return xy([tuple(a+n),tuple(b+n),tuple(b-n),tuple(a-n)],z0,z1)
def build():
    out=under(WALL); inn=under(0); mid=under(1.0); ol=outline()
    s=out.cut(inn).intersect(ol)
    # thin rim along the inner edge, 2.5 wide, stepped from the inside
    s=s.cut(box(-5,2.5,-118,-9,-60,20).intersect(under(1.0).cut(under(-3))))
    body=mid.intersect(ol)
    deep={}
    def rib(a,b,t,ha,hb,ea=0,eb=0):
        """rib with a straight top: ha, hb = height above the skin at each end"""
        a,b=np.array(a,float),np.array(b,float); L=np.linalg.norm(b-a); d=(b-a)/L; a=a-d*ea; b=b+d*eb; L=np.linalg.norm(b-a)
        za,zb=Zi(*a)-ha,Zi(*b)-hb
        pl=cq.Plane(origin=(a[0],a[1],0),xDir=(d[0],d[1],0),normal=(d[1],-d[0],0))
        w=cq.Workplane(pl).polyline([(0,za),(L,zb),(L,20),(0,20)]).close().extrude(t/2,both=True)
        return w.intersect(body)
    R_=[]
    # stiffener along the front, tall outboard half and low neck beside the front clip pocket
    R_+=[rib((44,-111.6),(46,-114.4),RIB,4,4,eb=.5),rib((46,-114.4),(61.5,-113.7),RIB,4,4,eb=.5),rib((61.5,-113.7),(63.4,-112),RIB,4,10,eb=.5),rib((62.7,-112),(85.6,-106.7),RIB,10,10),rib((85.6,-106.7),(92.5,-105.1),RIB,10,1.2)]
    # clip pockets: two side ribs 8.9 apart, a web between them and a stop bar
    def pocket(o,ang,x0,x1,web,bar,h0,h1,open_=False):
        c,s_=np.cos(np.radians(ang)),np.sin(np.radians(ang)); T=lambda u,v:(o[0]+u*c-v*s_,o[1]+u*s_+v*c); g=GAP/2+PRIB/2
        r=[rib(T(x0,-g),T(x1,-g),PRIB,h0,h1)]
        r+=[rib(T(x0,g),T(x0+7,g),PRIB,h0,h0),rib(T(x0+6,g),T(x1,g),PRIB,4,4)] if open_ else [rib(T(x0,g),T(x1,g),PRIB,h0,h1)]
        r.append(rib(T(web[0],0),T(web[1],0),GAP+.6,1.0,5.0)); r.append(rib(T(bar,-g),T(bar,g),1.6,4.5,4.5)); return r
    R_+=pocket((29.5,-109.2),6,-12.5,13.5,(-10,0),13.0,6,13,True)
    R_+=pocket((43.0,-64.6),16,-14,16.4,(-12,1.6),15.9,7,13)
    # brace from the rear pocket to the outer edge, it crosses the break between the clip piece and the triangle
    R_+=[rib((55,-60.6),(88.6,-52.5),1.8,8,2.5),rib((55,-51.6),(55,-46.0),1.4,6,1)]
    # brace from the front pocket down to the front wall
    R_+=[rib((43.3,-114.5),(45.6,-131.5),1.8,7,3)]
    # tab at the outer edge: hollow block with a tongue; the tongue is broken off, its length is an estimate
    R_+=[rib((82.6,-91),(80.9,-71.4),1.8,5.5,5.5),rib((82.6,-90.2),(91.4,-87.2),1.6,5.5,5.5),rib((80.9,-72.2),(90.5,-72.6),1.6,5.5,5.5)]
    for r in R_: s=s.union(r)
    # turned-in flange along the inner lower edge of the front wall
    base=[(35.1,-167.4,-81.7),(33.6,-164,-74.6),(30.6,-159.5,-65.2),(25.8,-154.5,-54.8),(15.1,-148.2,-41.9),(3.6,-142.5,-30.2)]; tp=[(32,-158.4,-85.1),(30.2,-155,-77.9),(27.1,-150.7,-69),(21.9,-147.1,-59.2),(12.7,-141.6,-45.7),(2.1,-136.5,-33)]
    t=np.array(tp)-np.array(base); base=np.array(base)-t*.12; k=2.0
    side=np.gradient(np.array(base),axis=0); nn=np.cross(side,t); nn/=np.linalg.norm(nn,axis=1)[:,None]
    if nn[:,0].mean()<0: nn=-nn
    tp=np.array(base)+t*1.12
    def sp(a): return cq.Edge.makeSpline([V(*map(float,q)) for q in a])
    A=[sp(base),sp(tp),sp(tp+nn*k),sp(base+nn*k)]
    fs=[cq.Face.makeRuledSurface(A[i],A[(i+1)%4]) for i in range(4)]
    for e in (0,-1): fs.append(cq.Face.makeFromWires(cq.Wire.makePolygon([V(*map(float,q)) for q in (base[e],tp[e],(tp+nn*k)[e],(base+nn*k)[e])],close=True)))
    fl=cq.Solid.makeSolid(cq.Shell.makeShell(fs)); fl=cq.Workplane(fl.fix() if hasattr(fl,'fix') else fl)
    if fl.val().Volume()<0: fl=cq.Workplane(cq.Solid(fl.val().wrapped.Reversed()))
    s=s.union(fl.intersect(under(1.2)))
    # tongue of the tab
    tg=rib((85.6,-90.2),(84.2,-73),1.8,4.4,4.4)
    s=s.union(tg)
    return s
def place(w,extra=0.):
    R=Ro.from_euler('xyz',POSE[3:],degrees=True).as_matrix(); t=gp_Trsf(); t.SetValues(*[float(v) for i in range(3) for v in (*R[i],POSE[i]+(extra if i==0 else 0))])
    L=cq.Location(t); return cq.Workplane(cq.Compound.makeCompound([s.moved(L) for s in w.solids().vals()])) 
if __name__=='__main__':
    import time;t=time.time();s=build();v=s.solids().vals();print(len(v),[round(q.Volume()/1000,2) for q in v],[q.isValid() for q in v],round(time.time()-t))
    cq.exporters.export(s,'project/w/ec/cover_local.stl',tolerance=.04,angularTolerance=.1); p=place(s);cq.exporters.export(p,'project/w/ec/cover_car.stl',tolerance=.04,angularTolerance=.1); b=p.vals()[0].BoundingBox();print([round(q,1) for q in (b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax)])
    m=trimesh.load('project/w/ec/cover_local.stl');print('watertight',m.is_watertight,len(m.faces))
