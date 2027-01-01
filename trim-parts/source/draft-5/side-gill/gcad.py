# M Coupe side fender gill (left, 51132492949): clean CAD from the solved photo shape. Axes: the master car's, mm.
import numpy as np, sys, time
from scipy.interpolate import CubicSpline, BSpline, make_interp_spline, PchipInterpolator
import cadquery as cq
from OCP.Geom import Geom_BSplineSurface
from OCP.TColgp import TColgp_Array2OfPnt
from OCP.TColStd import TColStd_Array1OfReal, TColStd_Array1OfInteger
from OCP.gp import gp_Pnt
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace
d=np.load('gillshape.npz'); U0,U1=300.,832.; W0,W1=598.,718.
ref=lambda y:779.5+(np.asarray(y)-330)*(816-779.5)/480
V=lambda *a:cq.Vector(*[float(t) for t in a])
def knots(a,b,seg):
    t=[a]; 
    for end,h in seg:
        n=max(1,int(round((end-t[-1])/h))); t+=list(np.linspace(t[-1],end,n+1)[1:])
    return np.r_[[a]*3,t,[b]*3]
KY=knots(U0,U1,[(375,9),(385,5),(450,3.2),(480,6),(660,12),(U1,14)]); KZ=knots(W0,W1,[(618,5),(650,2.2),(682,5),(708,1.6),(W1,3.3)])
gr=lambda t:np.array([t[i+1:i+4].mean() for i in range(len(t)-4)])
GY,GZ=gr(KY),gr(KZ)
def hsurf(X):
    "X sampled at the Greville points, interpolated by a bicubic spline; y and z stay exactly linear"
    c=make_interp_spline(GY,X,k=3,t=KY).c; c=make_interp_spline(GZ,c.T,k=3,t=KZ).c.T
    P=TColgp_Array2OfPnt(1,len(GY),1,len(GZ))
    for i,y in enumerate(GY):
        for j,z in enumerate(GZ): P.SetValue(i+1,j+1,gp_Pnt(float(c[i,j]),float(y),float(z)))
    def km(t):
        u=np.unique(t); a=TColStd_Array1OfReal(1,len(u)); m=TColStd_Array1OfInteger(1,len(u))
        for i,v in enumerate(u): a.SetValue(i+1,float(v)); m.SetValue(i+1,int((t==v).sum()))
        return a,m
    a,m=km(KY); b,n=km(KZ)
    return cq.Face(BRepBuilderAPI_MakeFace(Geom_BSplineSurface(P,a,b,m,n,3,3),1e-6).Face()),c
def ev(c,y,z): 
    t=BSpline(KY,c,3)(y); return np.array([BSpline(KZ,t[i],3)(z[i]) for i in range(len(y))])
def slab(Xa,Xb):
    "solid between two height surfaces (Xa outside, Xb inside) over the whole grid"
    fa,ca=hsurf(Xa); fb,cb=hsurf(Xb); 
    def edge(c,k,side):
        # boundary curves as exact edges come from the faces
        return None
    ea={tuple(np.round([e.Center().y,e.Center().z],0)):e for e in fa.Edges()}; eb={tuple(np.round([e.Center().y,e.Center().z],0)):e for e in fb.Edges()}
    sides=[cq.Face.makeRuledSurface(ea[k],min(eb.items(),key=lambda q:np.hypot(q[0][0]-k[0],q[0][1]-k[1]))[1]) for k in ea]
    sh=cq.Shell.makeShell([fa,fb]+sides); s=cq.Solid.makeSolid(sh)
    if s.Volume()<0: s=cq.Solid(s.wrapped.Reversed())
    return s,ca,cb
def outline(P,x0,x1):
    "prism along x from a closed list of (y,z) curves"
    es=[]
    for q in P: 
        q=np.asarray(q); es.append(cq.Edge.makeLine(V(x0,*q[0]),V(x0,*q[1])) if len(q)==2 else cq.Edge.makeSpline([V(x0,*p) for p in q]))
    w=cq.Wire.assembleEdges(es); return cq.Solid.extrudeLinear(w,[],V(x1-x0,0,0))
def box(x0,x1,y0,y1,z0,z1): return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
