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
WALL=2.54; GAP=9.1       # the owner's caliper, 2026-12-29: wall 2.54, pocket 8.90 (0.2 added, printed gaps come out tight)
PW=3.0; LW=2.2         # stronger than BMW's: pocket walls (original about 2.0) and long ribs (original 1.41)
PULL=23.58             # degrees: every rib stands along the mold's pull direction, found from two photos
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
CP_,SP_=np.cos(np.radians(PULL)),np.sin(np.radians(PULL))
def ws(x,v):
    """depth w of the skin's inside at (x, v), measured along the pull direction; w grows away from the skin"""
    lo,hi=-90.,60.; g=lambda w: SP_*v-CP_*w-float(Zi(x,CP_*v+SP_*w))
    for _ in range(40):
        m=(lo+hi)/2
        if g(m)>0: lo=m
        else: hi=m
    return lo
UP=lambda w: w.rotate((0,0,0),(1,0,0),PULL)      # frame (x, v, -w) back to the cover's axes
def wall(prof,vin,t,ro=2.0,ri=0.,step=4.):
    """rib standing on the skin. prof: (x, w of its free edge); vin(x): its flat inner face; t: thickness, minus = towards -v;
    ro, ri: radius at the root on the outer and the inner side"""
    xs=[];px=[p[0] for p in prof];pw=[p[1] for p in prof]
    for a,b in zip(px,px[1:]): xs+=list(np.linspace(a,b,max(2,int(abs(b-a)/step)+1)))[:-1]
    xs.append(px[-1]); s=1 if t>0 else -1; T=abs(t); W_=[]
    for x in xs:
        v0=vin(x); lo=-s*ri; hi=s*(T+ro); sk0=max(ws(x,v0+u) for u in np.linspace(lo,hi,5)); top=max(np.interp(x,px,pw),sk0+.4); h=top-sk0
        def arc(side,v,r):
            if r==0: return [(v,ws(x,v)-1.6)]
            r=min(r,h*.75); q=[(v+side*r,ws(x,v+side*r)-1.6)]
            for k in (0,30,60,90):
                an=np.radians(k); u=v+side*r*(1-np.sin(an)); q.append((u,ws(x,u)-.25+(r+.25)*(1-np.cos(an))))
            return q
        P=arc(-s,v0,ri)+[(v0,top),(v0+s*T,top)]+arc(s,v0+s*T,ro)[::-1]
        W_.append(cq.Wire.makePolygon([V(float(x),float(p[0]),float(-p[1])) for p in P],close=True))
    out=None
    for a,b in zip(W_,W_[1:]):
        q=cq.Workplane(cq.Solid.makeLoft([a,b],True)); out=q if out is None else out.union(q)
    return UP(out)
def block(xw,v0,v1):
    """solid with the side view xw (x, w), from v0 to v1"""
    return UP(cq.Workplane('XZ',origin=(0,v0,0)).polyline([(x,-w) for x,w in xw]).close().extrude(-(v1-v0)))
SK=.034                                                                      # the walls run 2 degrees off the x axis
F_in=lambda x:SK*x-102.75-GAP/2; F_re=lambda x:SK*x-102.75+GAP/2              # front pocket, inner faces
R_in=lambda x:SK*x-60.8-GAP/2; R_re=lambda x:SK*x-60.8+GAP/2                  # rear pocket
def inside():
    """ribs, clip pockets and tab"""
    r=[]
    # front pocket: its front wall runs on as the long stiffener
    r.append(wall([(16.2,-45.0),(33.4,-29.0),(38.9,-33.0)],F_in,-PW))
    r.append(wall([(38.9,-33.0),(51,-34.6),(58.6,-31.0),(59.6,-28.3),(84,-10.4),(91.5,-9.6)],lambda x:-108.0-.045*(x-58),-LW,1.4,1.2))
    r.append(wall([(16.2,-43.2),(21.1,-36.6),(41.5,-37.6),(46.5,-39.6)],F_re,PW))
    r.append(block([(20.4,-41.5),(26.2,-37.1),(27.2,-37.1),(27.8,-45),(20,-48)],F_in(24)-1,F_re(24)+1))        # ramp, the clip hooks behind its edge
    r.append(block([(39.4,-36.2),(41.8,-36.2),(42.6,-46),(38.6,-46)],F_in(40)-1,F_re(40)+1))                  # stop
    # rear pocket: its rear wall runs on as the brace to the outer edge
    r.append(wall([(27.2,-30.6),(37,-21.1),(56,-21.8),(60.5,-24.8)],R_in,-PW))
    r.append(wall([(29.6,-24.6),(36.5,-18.3),(47.6,-9.0),(50.5,-9.0),(56,-13.6)],R_re,PW))
    r.append(wall([(54,-13.0),(64,-13.6),(75,-8.4),(88.6,-2.6)],lambda x:-56.6,LW,1.4,1.2))
    r.append(block([(31.4,-25.0),(40.6,-19.5),(41.6,-19.5),(42.2,-30),(31,-31)],R_in(36)-1,R_re(36)+1))
    # short brace behind the rear pocket
    b=[(50.9,0),(53.1,0),(53.6,0)]
    r.append(UP(cq.Workplane('YZ',origin=(50.8,0,0)).polyline([(-54.5,10.6),(-44,ws(52,-44)*-1-.6),(-44,34),(-54.5,34)]).close().extrude(2.2)))
    return r
def rib(a,b,t,ha,hb,ea=0,eb=0):
    """rib square to the roof with a straight top: ha, hb = height above the skin at each end"""
    a,b=np.array(a,float),np.array(b,float); L=np.linalg.norm(b-a); d=(b-a)/L; a=a-d*ea; b=b+d*eb; L=np.linalg.norm(b-a)
    za,zb=Zi(*a)-ha,Zi(*b)-hb; pl=cq.Plane(origin=(a[0],a[1],0),xDir=(d[0],d[1],0),normal=(d[1],-d[0],0))
    return cq.Workplane(pl).polyline([(0,za),(L,zb),(L,20),(0,20)]).close().extrude(t/2,both=True)
def tab():
    """hooks under the edge of the side trim. The original's tongue is broken off below w = -10: the rest is an estimate"""
    r=[]; P=[]
    for v,x0,w0,x1,w1 in ((-92.3,83.2,-16.5,87.0,-10),(-72.6,81.2,-12.2,85.3,-9.6)):
        P.append(cq.Wire.makePolygon([V(x,v,-w) for x,w in ((x0-1.6,w0-5),(x0,w0),(x1,w1),(x1+.2,TON-1.2),(x1+.8,TON),(x1+1.8,TON),(x1+2.6,TON-1.2),(x1+2.6,w1+1),(x1+1.6,w1-7))],close=True))
    r.append(UP(cq.Workplane(cq.Solid.makeLoft(P,True))))
    r.append(block([(84.5,-24),(98,-24),(98,-3.6),(92,-6.2),(86,-7.2)],-92.3,-90.1))
    r.append(block([(83,-24),(98,-24),(98,.8),(92,-1.9),(84,-5.6)],-74.8,-72.6))
    return r
TON=0.5
def build(parts=False):
    out=under(WALL); inn=under(0); mid=under(1.0); ol=outline()
    s=out.cut(inn).intersect(ol)
    # thin rim along the inner edge, 2.5 wide, stepped from the inside
    s=s.cut(box(-5,2.5,-118,-9,-60,20).intersect(under(1.0).cut(under(-3))))
    body=mid.intersect(ol)
    R_=inside()+tab()
    # brace from the front pocket down to the front wall
    R_.append(rib((43.3,-114.5),(45.6,-131.5),2.2,7,3))
    for r in R_: s=s.union(r.intersect(body))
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
    return s
def test():
    """fit test piece: the patch of the cover that holds both pockets, with a notch in its front edge"""
    c=box(13,63,-124.5,-46.5,-60,30).edges('|Z').fillet(4).cut(cq.Workplane('XY',origin=(38,-125,-60)).polyline([(-4,0),(4,0),(0,5)]).close().extrude(90))
    w=build().intersect(c); return cq.Workplane(max(w.solids().vals(),key=lambda q:q.Volume()))
def place(w,extra=0.):
    R=Ro.from_euler('xyz',POSE[3:],degrees=True).as_matrix(); t=gp_Trsf(); t.SetValues(*[float(v) for i in range(3) for v in (*R[i],POSE[i]+(extra if i==0 else 0))])
    L=cq.Location(t); return cq.Workplane(cq.Compound.makeCompound([s.moved(L) for s in w.solids().vals()])) 
if __name__=='__main__':
    import time;t=time.time();s=build();v=s.solids().vals();print(len(v),[round(q.Volume()/1000,2) for q in v],[q.isValid() for q in v],round(time.time()-t))
    cq.exporters.export(s,'project/w/ec/cover_local.stl',tolerance=.04,angularTolerance=.1); p=place(s);cq.exporters.export(p,'project/w/ec/cover_car.stl',tolerance=.04,angularTolerance=.1); b=p.vals()[0].BoundingBox();print([round(q,1) for q in (b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax)])
    m=trimesh.load('project/w/ec/cover_local.stl');print('watertight',m.is_watertight,len(m.faces))
