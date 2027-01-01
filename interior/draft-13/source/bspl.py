"""One smooth (bicubic, C2) face through a grid of points: least squares with chosen knots, built straight as a B-spline surface."""
import numpy as np
from scipy.interpolate import make_lsq_spline,BSpline
from nanocct.Geom import Geom_BSplineSurface
from nanocct.gp import gp_Pnt
import nanocct.NCollection as NC
from nanocct.BRepBuilderAPI import BRepBuilderAPI_MakeFace
from build123d import Face
def knots(n,pos=None):      # clamped cubic knot vector on 0..1 with interior knots at pos, or n even spans
    i=np.linspace(0,1,n+1)[1:-1] if pos is None else np.asarray(pos,float); return np.r_[[0]*4,i,[1]*4]
def fit(G,ku,kv,wend=60.):
    G=np.asarray(G,float); n,m=G.shape[:2]; u=np.linspace(0,1,n); v=np.linspace(0,1,m); wu=np.ones(n); wu[[0,-1]]=wend; wv=np.ones(m); wv[[0,-1]]=wend
    a=make_lsq_spline(u,G.reshape(n,-1),ku,3,w=wu*1.).c.reshape(-1,m,3); a[0]=G[0]; a[-1]=G[-1]; c=make_lsq_spline(v,a.transpose(1,0,2).reshape(m,-1),kv,3,w=wv).c.reshape(-1,a.shape[0],3).transpose(1,0,2)
    c[:,0]=a[:,0]; c[:,-1]=a[:,-1]; c[0],c[-1]=[lsq_exact(v,G[i],kv) for i in(0,-1)]; return c      # edges depend only on their own row, so that neighbors meet exactly
def lsq_exact(v,g,kv): w=np.ones(len(v)); w[[0,-1]]=1e4; q=make_lsq_spline(v,g,kv,3,w=w).c; q[0],q[-1]=g[0],g[-1]; return q
def ev(c,ku,kv,u,v):
    a=BSpline(ku,c.reshape(len(c),-1),3)(u).reshape(len(u),-1,3); return BSpline(kv,a.transpose(1,0,2).reshape(a.shape[1],-1),3)(v).reshape(len(v),len(u),3).transpose(1,0,2)
def face(c,ku,kv):
    P=NC.NCollection_Array2[gp_Pnt](1,c.shape[0],1,c.shape[1])
    for i in range(c.shape[0]):
        for j in range(c.shape[1]): P.SetValue(i+1,j+1,gp_Pnt(*map(float,c[i,j])))
    def kn(k):
        q,m=np.unique(k,return_counts=True); K=NC.NCollection_Array1[float](1,len(q)); M=NC.NCollection_Array1[int](1,len(q))
        for i in range(len(q)): K.SetValue(i+1,float(q[i])); M.SetValue(i+1,int(m[i]))
        return K,M
    a,b=kn(ku); d,e=kn(kv); s=Geom_BSplineSurface(P,a,d,b,e,3,3,False,False); return Face(BRepBuilderAPI_MakeFace(s,1e-7).Face())
def surf(G,nu,nv,say=True):
    ku=nu if np.ndim(nu) else knots(nu); kv=nv if np.ndim(nv) else knots(nv); c=fit(G,ku,kv); n,m=np.asarray(G).shape[:2]; E=np.linalg.norm(ev(c,ku,kv,np.linspace(0,1,n),np.linspace(0,1,m))-G,axis=2)
    if say: print('  fit: mean',E.mean().round(3),'max',E.max().round(2),'at',np.asarray(G)[np.unravel_index(E.argmax(),E.shape)].round().tolist(),c.shape,flush=True)
    return face(c,ku,kv)
def smoothgrid(A,du=3,dv=5):      # denser grid on the cubic surface through the given points
    from scipy.interpolate import CubicSpline as CS
    A=np.asarray(A,float); n,m=A.shape[:2]; f=lambda L:np.r_[0,np.cumsum(np.maximum(L,1e-3))]/np.maximum(L,1e-3).sum()
    u=f(np.linalg.norm(np.diff(A,axis=0),axis=2).mean(1)); v=f(np.linalg.norm(np.diff(A,axis=1),axis=2).mean(0)); x=lambda t,k:np.interp(np.arange((len(t)-1)*k+1)/k,np.arange(len(t)),t)
    U,V=x(u,du),x(v,dv); q=CS(u,A.reshape(n,-1))(U).reshape(len(U),m,3); return CS(v,q.transpose(1,0,2).reshape(m,-1))(V).reshape(len(V),len(U),3).transpose(1,0,2),n,m
def smoothsolid(A,B,rev_=False):
    """closed solid between two point grids: one smooth face on each, straight sides. Falls back to flat facets if it does not close."""
    from build123d import Solid,Shell
    import sill
    try:
        f=[]; 
        for G in(A,B):
            g,n,m=smoothgrid(G); f.append(surf(g,max(4,n-1),max(3,(m-1)*2)))
        S=list(f)
        for e in f[0].edges():
            k=min(f[1].edges(),key=lambda q:min((q@0-e@0).length+(q@1-e@1).length,(q@0-e@1).length+(q@1-e@0).length)+((q@.5)-(e@.5)).length); S.append(Face.make_surface_from_curves(e,k if (k@0-e@0).length<(k@0-e@1).length else k.reversed()))
        s=Solid(Shell(S)); s=s if s.volume>0 else -s; v=s.is_valid; v=v if isinstance(v,bool) else v(); w=abs(sill._grid0(A,B).volume); print('  smooth solid',v,round(s.volume/1e3,1),'facets',round(w/1e3,1),flush=True)
        if v and abs(s.volume-w)<.12*w: return s
    except Exception as x: print('  smooth failed',type(x).__name__,str(x)[:120],flush=True)
    return sill._grid0(A,B,rev_)
