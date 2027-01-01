"""Smooth height field as a surface: a uniform cubic B-spline whose control points are the sampled depths, so it can't ring or wave between points."""
from base import *
import numpy as np
from nanocct.Geom import Geom_BSplineSurface
from nanocct.NCollection import NCollection_Array1,NCollection_Array2
from nanocct.gp import gp_Pnt
from nanocct.BRepBuilderAPI import BRepBuilderAPI_MakeFace
def grev(a0,a1,n):          # positions that belong to the control points (Greville), so the field is reproduced without shift
    k=np.linspace(a0,a1,n-2); K=np.r_[[k[0]]*3,k,[k[-1]]*3]; return np.array([K[i+1:i+4].mean() for i in range(n)])
def surf(X,ys,zs):
    """X[i,j] at ys[i], zs[j]; ys and zs from grev()"""
    n,m=X.shape; P=NCollection_Array2[gp_Pnt](1,n,1,m)
    for i in range(n):
        for j in range(m): P.SetValue(i+1,j+1,gp_Pnt(float(X[i,j]),float(ys[i]),float(zs[j])))
    def kn(a0,a1,n):
        k=np.linspace(a0,a1,n-2); K=NCollection_Array1[float](1,len(k)); M=NCollection_Array1[int](1,len(k))
        for i,q in enumerate(k): K.SetValue(i+1,float(q)); M.SetValue(i+1,4 if i in(0,len(k)-1) else 1)
        return K,M
    a,b=kn(ys[0],ys[-1],n); c,d=kn(zs[0],zs[-1],m)
    s=Geom_BSplineSurface(P,a,c,b,d,3,3); return Face(BRepBuilderAPI_MakeFace(s,1e-6).Face())
def behind(X,ys,zs,depth=140):     # solid from the surface outward (+X)
    f=surf(X,ys,zs); s=Solid.extrude(f,Vector(depth,0,0)); return s if s.volume>0 else Solid.extrude(-f,Vector(depth,0,0))
def off(X,ys,zs,t,cap=2.4):         # depth of the surface moved outward (+X) by t, measured square to it
    a=np.gradient(X,ys,axis=0); b=np.gradient(X,zs,axis=1); return X+t*np.minimum(np.sqrt(1+a*a+b*b),cap)
