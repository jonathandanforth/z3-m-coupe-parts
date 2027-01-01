"""Steering column covers, the owner's version (BMW 32311091698 upper, 32311093274 lower), draft 5.3.
Shape solved from five photos (cf.py); drawn in the covers' own frame: x car left, y toward the driver, z up from the joint."""
import sys; from cf import *
import cadquery as cq
from OCP.gp import gp_Pnt,gp_Trsf,gp_Ax3,gp_Dir
from OCP.TColgp import TColgp_HArray2OfPnt
from OCP.GeomAPI import GeomAPI_PointsToBSplineSurface
from OCP.GeomAbs import GeomAbs_C2
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace,BRepBuilderAPI_Sewing,BRepBuilderAPI_MakeSolid,BRepBuilderAPI_Transform
from OCP.ShapeFix import ShapeFix_Shape
from OCP.BRepLib import BRepLib
from OCP.TopoDS import TopoDS
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_SHELL
S=split(np.load('u5.npy'))[0]; TH=2.5
S.n3=2.2; S.nn=TB(PchipInterpolator(S.xs,[S.n0,S.n1,S.n2,S.n3],extrapolate=True),S.uFu-12,S.uR+5)
# clean values where both sides of the car must meet
a_=lambda u: np.interp(u,[S.uF,(S.uF+S.uC)/2,S.uC,S.uR],[S.a0,S.a1,0,0]); SL=(-14.5,8.0)
def smooth(t): t=np.clip(t,0,1); return t*t*(3-2*t)
TT=np.linspace(0,np.pi,73)
DU=7.5; DV=4.8  # features were read on the solution before the last one; it moved by this much
def bulge(u,z): r=np.clip((u-60-DU)/26,0,1); A=6.5*r*r*(3-2*r)*(1-smooth((u-92-DU)/(S.uC-1-92-DU))); return A*np.exp(-((z+37)/11.5)**2)
def low_pts(u,t=TT):
    c,a=np.cos(t),np.sin(t); g=np.sign(c); n=float(S.nn(u)); ca=np.abs(c); sa=np.abs(a)
    x=np.where(g<0,S.WR(u),S.W(u))*g*ca**(2/n); d=S.dd(u)-a_(u)*smooth((SL[1]-x)/(SL[1]-SL[0])); z=-d*sa**(2/n); return np.c_[np.where(x<0,x-bulge(u,z),x),np.full(len(t),u),z]
def up_pts(u,t=TT):
    c,a=np.cos(t),np.sin(t); g=np.sign(c); f=max(0,(u-S.uC)/(S.uR-S.uC)); n=max(1.9,S.mm(u) if u<=S.uC else S.m2+(S.m3-S.m2)*f); h=S.hh(u) if u<=S.uC else S.h2+(S.h3-S.h2)*f
    return np.c_[np.where(g<0,S.WR(u),S.W(u))*g*np.abs(c)**(2/n),np.full(len(t),u),h*np.abs(a)**(2/n)]
def top_pts(u,t=TT): # upper cover with its sunken panel, edges rolled the way the photos show
    P=up_pts(u,t); x,z=P[:,0],P[:,2]; rho=(np.abs(x/(S.xP+12))**S.mU+(max(u-S.uP,0)/S.bU)**S.mU)**(1/S.mU); w=1-smooth((rho-.955)/.10); p=S.panel(u,x); d=z-p; e=2.4; r=.5*(d+np.sqrt(d*d+e*e)); P[:,2]=np.where(z>3,z-w*r*smooth(z/14),z); return P
def even(P,k=41): # even spacing along the curve: no bunched control points
    L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; i=PchipInterpolator(L,P,axis=0); return i(np.linspace(0,L[-1],k))
FINE=np.linspace(0,np.pi,721)
def grid(f,us,k=49): return np.array([even(f(u,FINE),k) for u in us])
def shear(P,kf): Q=P.copy(); Q[...,1]+=kf(P[...,1])*P[...,2]; return Q
def normals(G):
    a=np.gradient(G,axis=0); b=np.gradient(G,axis=1); n=np.cross(a,b); return n/np.linalg.norm(n,axis=2)[...,None]
def inset(G,t,out): # parallel surface; the edges stay in the joint and in their own end planes
    n=normals(G); n*=np.sign((n*(G-np.array([0,0,0])*1.)*np.array([1,0,1])).sum(2))[...,None]; q=np.linalg.norm(n[...,(0,2)],axis=2); n[...,1]=0; n/=np.linalg.norm(n,axis=2)[...,None]; n[:,(0,-1),2]=0; n/=np.linalg.norm(n,axis=2)[...,None]; return G-(t/np.maximum(q,.62))[...,None]*n
def solid(G,e,kf,ruled=False): # loft through closed sections; e: how far the walls run past the joint
    from OCP.BRepOffsetAPI import BRepOffsetAPI_ThruSections
    L=BRepOffsetAPI_ThruSections(True,ruled,1e-5); L.CheckCompatibility(False)
    for P in G:
        P=np.array(P); P[(0,-1),2]=0; k=(P[len(P)//2][1]-P[0][1])/P[len(P)//2][2]; P[:,1]=P[0][1]+k*P[:,2]; up=np.array([0,k*e,e]); v=lambda p:cq.Vector(*map(float,p)); a,b=P[0],P[-1]
        w=cq.Wire.assembleEdges([cq.Edge.makeSpline([v(p) for p in P[::2]],tol=1e-5),cq.Edge.makeLine(v(b),v(b+up)),cq.Edge.makeLine(v(b+up),v(a+up)),cq.Edge.makeLine(v(a+up),v(a))]); L.AddWire(w.wrapped)
    L.Build(); F=ShapeFix_Shape(L.Shape()); F.Perform(); r=cq.Shape.cast(F.Shape()); r=r if isinstance(r,cq.Solid) else r.Solids()[0]; assert r.isValid(); return cq.Workplane(obj=r if r.Volume()>0 else cq.Shape.cast(r.wrapped.Reversed()))
def body(G1,G2,e,ov=.0): return solid(G1,e,None).union(solid(G2,e,None,True))
def pair(f,us,kf,ext=0):
    G1=shear(grid(f,us),kf); G2=shear(grid(f,[S.uC,S.uR]),kf); I1,I2=inset(G1,TH,1),inset(G2,TH,1)
    m=.5*(I1[-1]+I2[0]); I1[-1]=m; I2[0]=m  # one shared corner line inside
    I1[0]+=(I1[0]-I1[1])*.15 if 0 else 0
    return (G1,G2),(I1,I2)
def longer(G,a): # inner body runs past both ends so the cut is clean
    G1,G2=[x.copy() for x in G]; G1=np.concatenate([(G1[0]-[0,a,0])[None],G1]); d=(G2[-1]-G2[0]); G2=np.stack([G2[0],G2[-1]+d*(a/13.)]); return G1,G2
