"""Closed thin-walled solid between two point grids with a few smooth B-spline faces: cubic along the part, and across it cubic inside each given zone and straight where a zone has two columns.
Neighbors share the same edge curves exactly, so the shell closes. Replaces solids made of thousands of flat facets."""
import numpy as np
from scipy.interpolate import make_interp_spline
from nanocct.Geom import Geom_BSplineSurface
from nanocct.gp import gp_Pnt
import nanocct.NCollection as NC
from nanocct.BRepBuilderAPI import BRepBuilderAPI_MakeFace,BRepBuilderAPI_Sewing
from build123d import Face,Shell,Solid
def face(c,ku,kv,pu,pv):
    P=NC.NCollection_Array2[gp_Pnt](1,c.shape[0],1,c.shape[1])
    for i in range(c.shape[0]):
        for j in range(c.shape[1]): P.SetValue(i+1,j+1,gp_Pnt(*map(float,c[i,j])))
    def kn(k):
        q,m=np.unique(k,return_counts=True); K=NC.NCollection_Array1[float](1,len(q)); M=NC.NCollection_Array1[int](1,len(q))
        for i in range(len(q)): K.SetValue(i+1,float(q[i])); M.SetValue(i+1,int(m[i]))
        return K,M
    a,b=kn(ku); d,e=kn(kv); return Face(BRepBuilderAPI_MakeFace(Geom_BSplineSurface(P,a,d,b,e,pu,pv,False,False),1e-7).Face())
chord=lambda L:np.r_[0,np.cumsum(np.maximum(L,1e-4))]/np.maximum(L,1e-4).sum()
def interp(G,u,v):      # tensor product: every row and column of points is met exactly
    n,m=G.shape[:2]; pu,pv=min(3,n-1),min(3,m-1); a=make_interp_spline(u,G.reshape(n,-1),pu); c=a.c.reshape(-1,m,3); b=make_interp_spline(v,c.transpose(1,0,2).reshape(m,-1),pv)
    return face(b.c.reshape(-1,c.shape[0],3).transpose(1,0,2),a.t,b.t,pu,pv)
def thin(A,B,zones,say=True):
    A,B=np.asarray(A,float),np.asarray(B,float); n,m=A.shape[:2]; u=chord(np.linalg.norm(np.diff(A,axis=0),axis=2).mean(1)); F=[]; two=np.array([0.,1.])
    for a,b in zones:
        v=chord(np.linalg.norm(np.diff(A[:,a:b+1],axis=1),axis=2).mean(0))
        F+=[interp(A[:,a:b+1],u,v),interp(B[:,a:b+1],u,v)]
        for i in(0,n-1): F.append(interp(np.stack([A[i,a:b+1],B[i,a:b+1]]),two,v))      # ends
    for j in(0,m-1): F.append(interp(np.stack([A[:,j],B[:,j]],1),u,two))               # long edges
    w=BRepBuilderAPI_Sewing(1e-4); [w.Add(f.wrapped) for f in F]; w.Perform()
    q=Shell.cast(w.SewedShape()); q=q.shells() if hasattr(q,'shells') else [q]
    s=Solid(q[0])
    if s.volume<0: s=Solid(s.wrapped.Reversed())
    if say: print('  strips',len(F),'faces, shells',len(q),'free edges',w.NbFreeEdges(),'valid',s.is_valid,'volume',round(s.volume),flush=True)
    return s
