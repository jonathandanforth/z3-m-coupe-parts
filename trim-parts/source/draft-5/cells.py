"""Solid from a block grid: every block is a cell of (v,t,d); the outside is the set of block faces that belong to one filled cell only.
Each face is one exact spline surface through the analytic shape (or a true plane), so nothing ripples."""
import numpy as np, cadquery as cq
from scipy.interpolate import make_interp_spline as MI
from OCP.TColgp import TColgp_Array2OfPnt; from OCP.TColStd import TColStd_Array1OfReal,TColStd_Array1OfInteger
from OCP.Geom import Geom_BSplineSurface; from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace as MF,BRepBuilderAPI_Sewing as SW,BRepBuilderAPI_MakeSolid as MS
from OCP.TopoDS import TopoDS; from OCP.BRepLib import BRepLib; from OCP.gp import gp_Pnt,gp_Pln,gp_Dir; from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain
def kd(n): return min(3,n-1)
def face(X,a,b): # X[i,j] points, parameters a (rows) and b (columns)
    ka,kb=kd(len(a)),kd(len(b)); s=MI(a,X,k=ka); C=s.c; r=MI(b,np.swapaxes(C,0,1),k=kb); C=np.swapaxes(r.c,0,1); A=TColgp_Array2OfPnt(1,C.shape[0],1,C.shape[1])
    for i in range(C.shape[0]):
        for j in range(C.shape[1]): A.SetValue(i+1,j+1,gp_Pnt(*map(float,C[i,j])))
    def kn(t):
        u,m=np.unique(t,return_counts=True); K=TColStd_Array1OfReal(1,len(u)); M=TColStd_Array1OfInteger(1,len(u)); [K.SetValue(i+1,float(x)) for i,x in enumerate(u)]; [M.SetValue(i+1,int(x)) for i,x in enumerate(m)]; return K,M
    ku,mu=kn(s.t); kv,mv=kn(r.t); g=Geom_BSplineSurface(A,ku,kv,mu,mv,ka,kb,False,False); f=MF(g,1e-6).Face()
    Q=X.reshape(-1,3); c=Q.mean(0); _,sv,vt=np.linalg.svd(Q-c,full_matrices=False)
    if abs((Q-c)@vt[2]).max()<2e-6: # flat: a true plane with the same four edges
        w=cq.Shape.cast(f).outerWire(); m=MF(gp_Pln(gp_Pnt(*map(float,c)),gp_Dir(*map(float,vt[2]))),w.wrapped,True)
        if m.IsDone(): return m.Face()
    return f
def build(P,cells,V,T,D,nv,nt,tol=2e-3):
    """P(v,t,d) -> points; cells = set of (i,j,k); V,T,D = grid lines; nv,nt = samples per interval"""
    fs={}
    for i,j,k in cells:
        for key in(('v',i,j,k),('v',i+1,j,k),('t',j,i,k),('t',j+1,i,k),('d',k,i,j),('d',k+1,i,j)): fs[key]=fs.get(key,0)+1
    lv=lambda i:np.linspace(V[i],V[i+1],nv[i]); lt=lambda j:np.linspace(T[j],T[j+1],nt[j]); ld=lambda k:np.array([D[k],D[k+1]],float); sew=SW(tol); n=0
    for (ax,q,a,b),c in fs.items():
        if c!=1: continue
        if ax=='v': s,t=lt(a),ld(b); A,B=np.meshgrid(s,t,indexing='ij'); X=P(np.full(A.shape,float(V[q])),A,B,(V[q],'v'))
        elif ax=='t': s,t=lv(a),ld(b); A,B=np.meshgrid(s,t,indexing='ij'); X=P(A,np.full(A.shape,float(T[q])),B,None)
        else: s,t=lv(a),lt(b); A,B=np.meshgrid(s,t,indexing='ij'); X=P(A,B,np.full(A.shape,float(D[q])),None)
        sew.Add(face(X,s,t)); n+=1
    sew.Perform(); q=sew.SewedShape(); sh=[TopoDS.Shell_s(s.wrapped) for s in cq.Shape.cast(q).Shells()]; assert len(sh)==1 and sew.NbFreeEdges()==0,('shells',len(sh),'free edges',sew.NbFreeEdges(),'faces',n)
    w=MS(sh[0]).Solid(); BRepLib.OrientClosedSolid_s(w); u=ShapeUpgrade_UnifySameDomain(w,True,True,True); u.SetLinearTolerance(1e-4); u.Build(); r=cq.Shape.cast(u.Shape()); s=r.Solids()[0]; return s
