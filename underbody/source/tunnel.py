"""Transmission tunnel as the owner's two console scans of 27 December show it (passenger side, Y 1000 to 1340): 796 points on the carpet beside the console, both scans within 2 mm (rms).
The flank slopes and the tunnel narrows evenly toward the rear. Driver's side mirrored (not scanned). Top height from the underbody's floor pan (Z 411 at the shifter, also from a scan).
Ahead of Y 960 and behind Y 1345 the width stays as it is there (no scan)."""
import math,numpy as np
C_=(146.76,-34.69,-36.26,7.30,12.13,.57,-1.3); CARPET=5.; GAP=2.
DY=26.     # whole tunnel moved rearward 26 mm, solved in four photos by the interior set, 29 December
_sp=lambda a,s:s*math.log(1+math.exp(max(-60.,min(60.,a/s))))
def _ye(y): y=y-DY; return 962+_sp(y-962,16)-_sp(y-1345,16)
def W(y,z):                              # half width of the carpet's outer face at height Z
    u=(_ye(y)-1160)/150; v=(min(z,440)-320)/100; w=max(0,(262-z)/50); return C_[0]+C_[1]*u+C_[2]*v+C_[3]*u*v+C_[4]*v*v+C_[5]*u*u+C_[6]*w*w
def H(y):                                # top of the carpet: floor pan's top + 7, in soft bends
    r=lambda q:_sp(q-1012,14)-_sp(q-1186,14); return 458-51.*(r(y-DY-6)/174.)+GAP+CARPET
def half(y,g=0.,zb=210.,n=(7,7,6)):      # outline of one half from the foot up to the middle; g in mm inward (5: inside of the carpet, 7: steel)
    r=26.; h=H(y); zc=h-r; s=-(W(y,zc+1)-W(y,zc-1))/2; xc=W(y,zc)-r*math.sqrt(1+s*s); a0=math.atan(s); P=[]
    z1=zc+r*math.sin(a0)
    for z in np.linspace(zb,z1-6,n[0]):
        d=-(W(y,z+1)-W(y,z-1))/2; k=math.sqrt(1+d*d); P.append((W(y,z)-g/k,z-g*d/k))
    P[0]=(W(y,zb)-g*math.sqrt(1+((W(y,zb+1)-W(y,zb-1))/2)**2),zb)
    for a in np.linspace(a0,math.pi/2,n[1]): P.append((xc+(r-g)*math.cos(a),zc+(r-g)*math.sin(a)))
    for x in np.linspace(xc,0,n[2])[1:]: P.append((x,h-g))
    return P
def outline(y,g=0.,zb=210.): q=half(y,g,zb); return [(-x,z) for x,z in q[:-1]]+q[::-1]
# ---- underbody: the shape above comes from the interior set (source/tunnel3.py); here it becomes the floor pan's sheet
import cadquery as cq
from cadquery import Vector as V,Edge,Wire,Solid
def RS(y): y=y-DY; return 7+37-16*min(1.,max(0.,(y-1140)/100.))      # corner radius from the interior set's table: steel 37 mm ahead of Y 1140, 21 mm from Y 1240 back
# ---- 1 January 2027: behind Y 1150 the sheet follows the interior's tunnel from the scan with the console out (interior draft 13), 7 mm under the carpet;
# the driver's side stands further in beside the console (the car model's tunnelsteel.py). Worked out in polar form about (0, Z 300).
from scipy.interpolate import PchipInterpolator as _PI
import tunnel3d13 as T3
_HY=[500,612,1000,1045,1090,1120,1150,1180,1210,1240,1270,1300,1330,1370,1420,1480,1507,1530,1556,1640,1790,1814,1840,1860,1878,1950]; _HZ=[465,465,465,464,455,446,437.5,432,428,424,420,416,413,410,409,408,405,399,394.5,394,394,403,419,426,433,441]
_h=_PI(_HY,_HZ); _r=_PI([500,612,800,1000,1100,1200,1300,1450,1560,1700,1800,1878,1950],[44,44,50,64,66,52,44,42,54,60,60,52,50])
T3.H=lambda y:float(-3*np.logaddexp(-_h(y)/3,-414./3)); T3.RC=lambda y:float(_r(y))
_S=lambda u:np.clip(u,0,1)**2*(3-2*np.clip(u,0,1)); ZC=300.
SHY=[960,1000,1020,1040,1060,1080,1100,1120,1140,1160,1180,1200,1220,1250,1280]; SHX=[6,7.7,8.8,10.3,11.2,11.4,11,10.4,9.5,7.5,5,2.8,1.3,.3,0]      # driver's side, mm further in
def _pol(P): P=np.array(P); a=np.arctan2(P[:,1]-ZC,P[:,0]); a=np.where(a<-np.pi/2,a+2*np.pi,a); o=np.argsort(a); return a[o],np.hypot(P[:,0],P[:,1]-ZC)[o]
def _dens(P,n=12): P=np.array(P,float); return np.vstack([P[:-1]+(P[1:]-P[:-1])*u for u in np.linspace(0,1,n,endpoint=False)]+[P[-1:]])
def _old(y):
    r=RS(y); h=H(y); zc=h-r; k=-(W(y,zc+1)-W(y,zc-1))/2; xc=W(y,zc)-r*math.sqrt(1+k*k); a0=math.atan(k); z1=zc+r*math.sin(a0); g=7.; P=[]
    for z in np.linspace(130,z1,70):
        d=-(W(y,z+1)-W(y,z-1))/2; q=math.sqrt(1+d*d); P.append((W(y,z)-g/q,z-g*d/q))
    P+=[(xc+(r-g)*math.cos(a),zc+(r-g)*math.sin(a)) for a in np.linspace(a0,math.pi/2,30)[1:]]
    R=np.array(P); return _pol(np.vstack([R,R*[-1,1],_dens([R[-1],R[-1]*[-1,1]],40)]))
_c={}
def outer(y):
    """dense outline of the sheet's outside at Y, 1 degree steps"""
    y=float(y)
    if y in _c: return _c[y]
    th=np.radians(np.arange(-50,231,1.)); a,r=_old(y); ro=np.interp(th,a,r); k=float(_S((y-1150)/50)) if y>1150 else 0.      # the same shape runs on to the slanted wall behind the seats (scan of 31 December: no step there)
    if k>0:
        q=T3.outline(min(y,1940.),7.,205.,(40,40,20)); a,r=_pol(_dens(q,4)); rt=np.interp(th,a,r); w=k*_S((ZC+ro*np.sin(th)-208)/25); ro=ro+(rt-ro)*w
    x=ro*np.cos(th); z=ZC+ro*np.sin(th); s=float(np.interp(y,SHY,SHX))
    x=x-s*_S((x-83)/36)*_S((z-225)/90)*_S((y-965)/35)*_S((1844-y)/30); _c[y]=(x,z); return x,z
NS=23
AN=[-28,-20,-12,-4,4,11,18,24,29,34,39,44,49,54,59,64,69,75,82,90]; AN=AN+[180-a for a in AN[-2::-1]]
def section(y,g,zb,AN=AN):
    x,z=outer(y); P=np.c_[x,z]; t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; Q=P+(g-7.)*np.c_[-t[:,1],t[:,0]]; a,r=_pol(Q); an=np.radians(AN); R=np.interp(an,a,r); L=[(R[i]*math.cos(b),ZC+R[i]*math.sin(b)) for i,b in enumerate(an)]
    f=Q[Q[:,0]>0]; f=f[f[:,1]<300]; o=np.argsort(f[:,1]); xr=float(np.interp(zb,f[o,1],f[o,0])); f=Q[Q[:,0]<0]; f=f[f[:,1]<300]; o=np.argsort(f[:,1]); xl=float(np.interp(zb,f[o,1],f[o,0]))
    return [(xr,zb)]+L+[(xl,zb)]
NP_=57; NS=20
def even(y,g,zb,n=NP_):
    """points of one section at even distances along the outline, from the left foot over the roof to the right one"""
    x,z=outer(y); P=np.c_[x,z]; t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; P=P+(g-7.)*np.c_[-t[:,1],t[:,0]]; k=np.where(P[:,1]>zb)[0]; a,b=k[0],k[-1]
    f=lambda p,q:p+(q-p)*(zb-p[1])/(q[1]-p[1]); P=np.vstack([f(P[a-1],P[a]),P[a:b+1],f(P[b],P[b+1])])
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; t=np.linspace(0,d[-1],n); return np.c_[np.interp(t,d,P[:,0]),np.full(n,float(y)),np.interp(t,d,P[:,1])]
import cabin_height as CH
def rise(P):
    """the cabin above the floor stands higher than first drawn (car model, 1 January): 25 mm at Y 1150, 17 at Y 1450, nothing at the floor and at the tunnel's end"""
    P=np.asarray(P,float); return CH.field(P,'f')*_S((1846-P[:,1])/60)
def _sec(y,g,zb,y0,n=NP_):      # straight ahead of Y 926, before the rise
    P=even(y,g,zb,n) if y>=926 or y0>=926 else even(y0,g,zb,n)+(even(926.,g,zb,n)-even(y0,g,zb,n))*(y-y0)/(926.-y0)
    P=P.copy(); P[:,2]+=rise(P); P[[0,-1],2]=zb; return P
def _surf(R):
    """smooth face through a grid of points"""
    from OCP.TColgp import TColgp_Array2OfPnt; from OCP.gp import gp_Pnt; from OCP.GeomAPI import GeomAPI_PointsToBSplineSurface as G; from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace
    A=TColgp_Array2OfPnt(1,len(R),1,len(R[0]))
    for a,r in enumerate(R):
        for b,p in enumerate(r): A.SetValue(a+1,b+1,gp_Pnt(*map(float,p)))
    g=G(); g.Interpolate(A); return cq.Face(BRepBuilderAPI_MakeFace(g.Surface(),1e-6).Face())
def _close(F):
    """solid from faces that share their edges"""
    from OCP.BRepBuilderAPI import BRepBuilderAPI_Sewing; w=BRepBuilderAPI_Sewing(.02)
    for f in F: w.Add(f.wrapped)
    w.Perform(); s=cq.Shape.cast(w.SewedShape()); s=s if s.ShapeType()=='Shell' else s.Shells()[0]; assert w.NbFreeEdges()==0,(w.NbFreeEdges(),s.ShapeType()); s=Solid.makeSolid(s); return s if s.Volume()>0 else Solid(s.wrapped.Reversed())
def _edge(f,i):      # the face's edge at its first or last section
    ys=[(e.Center().y,e) for e in f.Edges()]; ys=[q for q in ys if abs(q[1].BoundingBox().ymax-q[1].BoundingBox().ymin)<1e-3]; return sorted(ys,key=lambda q:q[0])[i][1]
def _stations(y0,y1):
    L=[y0]+[y for y in(1806.,1846.) if y0<y<y1]+[y1]; return [np.linspace(a,b,max(4,round((b-a)/(NS if b<=1806 else 5.7))+1)) for a,b in zip(L,L[1:])]
def body(g,y0,y1,zb=195.):
    """space inside the tunnel's face that lies g inside the carpet: 7 is the outside of the steel, 9 its inside"""
    F=[]; fs=[_surf([_sec(float(y),g,zb,y0) for y in Y]) for Y in _stations(y0,y1)]; A,B=_sec(y0,g,zb,y0),_sec(y1,g,zb,y0); v=lambda p:V(*map(float,p))
    for f,i,P in((fs[0],0,A),(fs[-1],-1,B)): F.append(cq.Face.makeFromWires(Wire.assembleEdges([_edge(f,i),Edge.makeLine(v(P[-1]),v(P[0]))]),[]))
    feet=[[sorted([e for e in f.Edges() if abs(e.BoundingBox().ymax-e.BoundingBox().ymin)>1],key=lambda e:e.Center().x)[k] for f in fs] for k in(0,-1)]
    def ends(e): return sorted([e.startPoint(),e.endPoint()],key=lambda q:q.y)
    for a,b in zip(*feet): (a0,a1),(b0,b1)=ends(a),ends(b); F.append(cq.Face.makeFromWires(Wire.assembleEdges([a,Edge.makeLine(a1,b1),b,Edge.makeLine(b0,a0)]),[]))
    return _close(fs+F)
def shell(g0,g1,y0,y1,zb):
    """the layer between two faces of the tunnel"""
    return body(g0,y0,y1,zb).cut(body(g1,y0-5,y1+5,zb-8))
def grid(g,y0,y1,zb):
    """the same body as a closed mesh, in even steps"""
    Y=np.linspace(y0,y1,max(2,round((y1-y0)/3)+1)); R=np.array([_sec(float(y),g,zb,y0,171) for y in Y]); a,b=R.shape[:2]; I=np.arange(a*b).reshape(a,b); F=[]      # straight ahead of Y 926, like the solid
    for j in range(b): k=(j+1)%b; p,q,r,t=I[:-1,j],I[:-1,k],I[1:,k],I[1:,j]; F+=[np.c_[p,q,r],np.c_[p,r,t]]
    import trimesh; c=np.array([[0,y0,260.],[0,y1,260.]]); F=np.vstack(F+[np.array([(a*b,I[0,(j+1)%b],I[0,j]) for j in range(b)]),np.array([(a*b+1,I[-1,j],I[-1,(j+1)%b]) for j in range(b)])])
    m=trimesh.Trimesh(np.vstack([R.reshape(-1,3),c]),F,process=False)
    if m.volume<0: m.invert()
    return m
def WS(y,z):
    """half width like W, but of the tunnel as drawn: the narrower side at that height, for shields and lines inside it"""
    x,h=outer(y); o=[]
    for q in(1,-1): k=(q*x>40)&(h<380); i=np.argsort(h[k]); o.append(float(np.interp(z,h[k][i],(q*x[k])[i])))
    return min(o)+7.
