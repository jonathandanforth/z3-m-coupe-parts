"""Exact B-spline solids from the height fields."""
import numpy as np
from scipy.interpolate import RectBivariateSpline,make_lsq_spline,splprep
from shapely.geometry import Polygon,MultiPolygon,LineString
from OCP.gp import *
from OCP.TColgp import TColgp_Array2OfPnt,TColgp_Array1OfPnt
from OCP.TColStd import TColStd_Array1OfReal,TColStd_Array1OfInteger
from OCP.Geom import Geom_BSplineSurface,Geom_BSplineCurve
from OCP.GeomFill import GeomFill
from OCP.GeomAPI import GeomAPI_PointsToBSpline
from OCP.GeomAbs import GeomAbs_C2
from OCP.BRepBuilderAPI import *
from OCP.BRepPrimAPI import *
from OCP.BRepAlgoAPI import *
from OCP.BRepOffsetAPI import BRepOffsetAPI_ThruSections
from OCP.TopoDS import TopoDS,TopoDS_Shape,TopoDS_Compound
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import *
from OCP.TopTools import TopTools_ListOfShape
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.ShapeFix import ShapeFix_Solid,ShapeFix_Shape
from OCP.BRep import BRep_Builder
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
P3=lambda p:gp_Pnt(*map(float,p))
def knots(t):
    k,m=np.unique(t,return_counts=True); K=TColStd_Array1OfReal(1,len(k));M=TColStd_Array1OfInteger(1,len(k))
    for i,(a,c) in enumerate(zip(k,m)): K.SetValue(i+1,float(a));M.SetValue(i+1,int(c))
    return K,M
def graph(g,off,step=1,cap=2.2,ax=None):
    """surface of field g, lowered by |off| measured square to the skin (capped where steep) or along D when ax='D'"""
    x,q=g.x[::step],g.q[::step]; h=g.f(x,q)
    if off:
        if ax=='D': h=h+off
        else: a,b=g.f(x,q,dx=1),g.f(x,q,dy=1); h=h+off*np.minimum(np.sqrt(1+a*a+b*b),cap)
    s=RectBivariateSpline(x,q,h,s=0); tu,tv=s.get_knots(); c=s.get_coeffs().reshape(len(tu)-4,len(tv)-4)
    gu=np.array([tu[i+1:i+4].mean() for i in range(c.shape[0])]);gv=np.array([tv[i+1:i+4].mean() for i in range(c.shape[1])])
    A=TColgp_Array2OfPnt(1,len(gu),1,len(gv)); poles=np.zeros(c.shape+(3,))
    poles=np.array([1,0,0])*gu[:,None,None]+g.Q*gv[None,:,None]+g.D*c[...,None]
    for i in range(len(gu)):
        for j in range(len(gv)): A.SetValue(i+1,j+1,P3(poles[i,j]))
    ku,mu=knots(tu);kv,mv=knots(tv); return Geom_BSplineSurface(A,ku,kv,mu,mv,3,3),poles,tu,tv
def crv(c,t):
    A=TColgp_Array1OfPnt(1,len(c)); [A.SetValue(i+1,P3(q)) for i,q in enumerate(c)]; k,m=knots(t); return Geom_BSplineCurve(A,k,m,3)
def vol(s): g=GProp_GProps(); BRepGProp.VolumeProperties_s(s,g); return g.Mass()
def pos(s): return s if vol(s)>0 else s.Reversed()
def layer(g,o0,o1,step=1,ax=None,cap=2.2):
    a,b=graph(g,o0,step,cap,ax),graph(g,o1,step,cap,ax); f=lambda s:BRepBuilderAPI_MakeFace(s,1e-6).Face(); S=BRepBuilderAPI_Sewing(.01); S.Add(f(a[0]));S.Add(f(b[0]))
    for sl,t in(((0,slice(None)),3),((-1,slice(None)),3),((slice(None),0),2),((slice(None),-1),2)): S.Add(f(GeomFill.Surface_s(crv(a[1][sl],a[t]),crv(b[1][sl],b[t]))))
    S.Perform(); e=TopExp_Explorer(S.SewedShape(),TopAbs_SHELL); return pos(BRepBuilderAPI_MakeSolid(TopoDS.Shell_s(e.Current())).Solid())
def layer2(g0,o0,s0,g1,o1,s1):   # skins from two different fields over the same rectangle
    a,b=graph(g0,o0,s0),graph(g1,o1,s1); f=lambda s:BRepBuilderAPI_MakeFace(s,1e-6).Face(); S=BRepBuilderAPI_Sewing(.05); S.Add(f(a[0]));S.Add(f(b[0]))
    for sl,k in(((0,slice(None)),3),((-1,slice(None)),3),((slice(None),0),2),((slice(None),-1),2)): S.Add(f(GeomFill.Surface_s(crv(a[1][sl],a[k]),crv(b[1][sl],b[k]))))
    S.Perform(); e=TopExp_Explorer(S.SewedShape(),TopAbs_SHELL); return pos(BRepBuilderAPI_MakeSolid(TopoDS.Shell_s(e.Current())).Solid())
def edge(P):
    P=np.asarray(P,float)
    if len(P)==2: return BRepBuilderAPI_MakeEdge(P3(P[0]),P3(P[1])).Edge()
    A=TColgp_Array1OfPnt(1,len(P)); [A.SetValue(i+1,P3(q)) for i,q in enumerate(P)]; return BRepBuilderAPI_MakeEdge(GeomAPI_PointsToBSpline(A,3,8,GeomAbs_C2,.03).Curve()).Edge()
def corners(c,deg=24):
    d=np.diff(np.r_[c,c[:1]],axis=0); a=np.arctan2(d[:,1],d[:,0]); t=np.abs((a-np.roll(a,1)+np.pi)%(2*np.pi)-np.pi); return np.where(t>np.radians(deg))[0]
def rs(p):
    if len(p)<3: return p
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
    if np.abs(np.cross(np.r_[p[-1]-p[0],0],np.c_[p-p[0],np.zeros(len(p))])[:,2]).max()<.01*np.hypot(*(p[-1]-p[0])): return p[[0,-1]]
    from scipy.interpolate import PchipInterpolator,CubicSpline
    n=int(np.clip(s[-1]/2.5,6,160)); f=(CubicSpline if np.diff(s).max()<4*np.median(np.diff(s)) else PchipInterpolator)(s,p); return f(np.linspace(0,s[-1],n))
def wire2(ring,to3):
    """closed 2D ring -> wire of smooth runs split at its corners"""
    c=np.asarray(ring,float); c=c[:-1] if np.allclose(c[0],c[-1]) else c
    while True:   # drop crowded points
        d=np.hypot(*(np.roll(c,-1,0)-c).T); m=d.argmin()
        if d[m]>.35 or len(c)<5: break
        k=corners(c); c=np.delete(c,m if m not in k else (m+1)%len(c),0)
    k=corners(c)
    if len(k)<2:  # smooth loop: split in four
        n=len(c); k=np.array([0,n//4,n//2,3*n//4])
    m=BRepBuilderAPI_MakeWire(); c2=np.r_[c,c]
    for a,b in zip(k,np.r_[k[1:],k[0]+len(c)]): m.Add(edge(to3(rs(c2[a:b+1]))))
    return m.Wire()
def prism(g,poly,h0,h1):
    """columns along g.D over 2D polygons (x,q), heights h0..h1"""
    out=[]
    for p in(poly.geoms if hasattr(poly,'geoms') else [poly]):
        f=lambda c:np.array([1,0,0])*c[:,:1]+g.Q*c[:,1:2]+g.D*h0
        w=wire2(p.exterior.coords,f); mf=BRepBuilderAPI_MakeFace(gp_Pln(P3(g.D*h0),gp_Dir(*map(float,g.D))),w,True)
        for r in p.interiors: mf.Add(TopoDS.Wire_s(wire2(r.coords,f).Reversed()))
        from OCP.ShapeFix import ShapeFix_Face
        x=ShapeFix_Face(mf.Face()); x.FixOrientation(); x.Perform(); out.append(pos(BRepPrimAPI_MakePrism(x.Face(),gp_Vec(*map(float,g.D*(h1-h0)))).Shape()))
    return out
def lst(a): l=TopTools_ListOfShape(); [l.Append(x) for x in a]; return l
def bop(kind,A,B,fz=0):
    o=kind(); o.SetArguments(lst(A)); o.SetTools(lst(B)); o.SetFuzzyValue(fz) if fz else None; o.SetRunParallel(True); o.Build(); return o.Shape()
common=lambda a,b:bop(BRepAlgoAPI_Common,[a],b)
cut=lambda a,b:bop(BRepAlgoAPI_Cut,[a],b)
fuse=lambda a,b:bop(BRepAlgoAPI_Fuse,[a],b)
def solids(s):
    e=TopExp_Explorer(s,TopAbs_SOLID); o=[]
    while e.More(): o.append(TopoDS.Solid_s(e.Current())); e.Next()
    return o
def main(s,frac=.02):
    q=[pos(x) for x in solids(s)]; v=[vol(x) for x in q]; q=[x for x,y in zip(q,v) if y>frac*max(v)]; return q
def frame(o,u,v): # local frame: origin, width dir, height dir -> gp_Trsf
    u=np.array(u,float);u/=np.linalg.norm(u);n=np.cross(u,v);n/=np.linalg.norm(n); t=gp_Trsf(); t.SetTransformation(gp_Ax3(P3(o),gp_Dir(*map(float,n)),gp_Dir(*map(float,u))),gp_Ax3()); return t
def box(x0,y0,z0,x1,y1,z1): return BRepPrimAPI_MakeBox(gp_Pnt(x0,y0,z0),gp_Pnt(x1,y1,z1)).Shape()
def mv(s,t): return BRepBuilderAPI_Transform(s,t,True).Shape()
def cyl(o,d,r,h): return BRepPrimAPI_MakeCylinder(gp_Ax2(P3(o),gp_Dir(*map(float,d))),r,h).Shape()
def loft(rings,ruled=True):
    t=BRepOffsetAPI_ThruSections(True,ruled,1e-4)
    for r in rings: t.AddWire(ring3(r))
    t.Build(); return pos(t.Shape())
def ring3(P):
    n=len(P); k=[0,n//4,n//2,3*n//4,n]; c=np.r_[P,P[:1]]; m=BRepBuilderAPI_MakeWire()
    for a,b in zip(k[:-1],k[1:]): m.Add(edge(c[a:b+1]))
    return m.Wire()
def rbox(w,h,r,z0,z1):  # rounded rectangle block centred in local axes
    from shapely.geometry import box as sb
    g=type('G',(),{'Q':np.array([0,1.,0]),'D':np.array([0,0,1.])}); return prism(g,sb(-w/2+r,-h/2+r,w/2-r,h/2-r).buffer(r,quad_segs=8),z0,z1)[0]
