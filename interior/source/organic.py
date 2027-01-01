from base import *
from scipy.interpolate import CubicSpline
import trimesh
from build123d import Shell
def halfcurve(ctrl,cx,n):
    """ctrl: control points (x,y,z) from the centre of one side to the centre of the other, x>=cx. Smooth, symmetric."""
    c=np.array(ctrl,float); m=c[-2:0:-1].copy(); m[:,0]=2*cx-m[:,0]; full=np.r_[c,m]; k=len(full); cs=CubicSpline(np.arange(k+1),np.r_[full,full[:1]],bc_type='periodic')
    return cs(np.linspace(0,len(c)-1,n))
def organic(rows,cx,srows=None,tol=.02,mxd=5):
    """rows: list of (n,3) half curves. Returns a watertight mesh and a B-spline solid."""
    G=np.array(rows); G[:,0,0]=cx; G[:,-1,0]=cx; r,n,_=G.shape
    H=G[:,-2:0:-1].copy(); H[...,0]=2*cx-H[...,0]; full=np.concatenate([G,H],1); k=full.shape[1]; V=full.reshape(-1,3); F=[]
    idx=np.arange(r*k).reshape(r,k); a=idx[:-1]; b=idx[1:]; a2=np.roll(a,-1,1); b2=np.roll(b,-1,1); F=np.r_[np.c_[a.ravel(),a2.ravel(),b.ravel()],np.c_[a2.ravel(),b2.ravel(),b.ravel()]]
    c0,c1=len(V),len(V)+1; V=np.r_[V,full[0].mean(0)[None],full[-1].mean(0)[None]]; i0=idx[0]; i1=idx[-1]
    def cap(ix):      # flat end, triangulated inside its own outline (a fan from the middle runs outside a curved outline)
        import shapely; P=V[ix]; q=P-P.mean(0); _,_,A_=np.linalg.svd(q,full_matrices=False); uv=q@A_[:2].T; pg=shapely.Polygon(uv); T=[]
        if not pg.is_valid: return None
        for t in shapely.constrained_delaunay_triangles(pg).geoms: T.append([int(np.linalg.norm(uv-np.array(p),axis=1).argmin()) for p in t.exterior.coords[:3]])
        T=np.array(T); a_=uv[T]; w_=np.cross(a_[:,1]-a_[:,0],a_[:,2]-a_[:,0]) if False else (a_[:,1,0]-a_[:,0,0])*(a_[:,2,1]-a_[:,0,1])-(a_[:,1,1]-a_[:,0,1])*(a_[:,2,0]-a_[:,0,0])
        T[w_<0]=T[w_<0][:,::-1]; T=T if pg.exterior.is_ccw else T[:,::-1]; return ix[T]
    k0,k1=cap(i0),cap(i1); print('end caps',k0 is not None,k1 is not None)
    F=np.r_[F,np.c_[np.roll(i0,-1),i0,np.full(k,c0)] if k0 is None else k0[:,::-1],np.c_[i1,np.roll(i1,-1),np.full(k,c1)] if k1 is None else k1]; m=trimesh.Trimesh(V,F); 
    if m.volume<0: m.invert()
    if srows is not None: G=np.array(srows); G[:,0,0]=cx; G[:,-1,0]=cx; n=G.shape[1]
    def half(g):
        from nanocct.GeomAPI import GeomAPI_PointsToBSplineSurface
        from nanocct.gp import gp_Pnt
        from nanocct.BRepBuilderAPI import BRepBuilderAPI_MakeFace
        from nanocct.NCollection import NCollection_Array2; a=NCollection_Array2[gp_Pnt](1,g.shape[0],1,g.shape[1])
        for i_ in range(g.shape[0]):
            for j_ in range(g.shape[1]): a.SetValue(i_+1,j_+1,gp_Pnt(*map(float,g[i_,j_])))
        q=GeomAPI_PointsToBSplineSurface(); q.Interpolate(a); return Face(BRepBuilderAPI_MakeFace(q.Surface(),1e-6).Face())
    M=G.copy(); M[...,0]=2*cx-M[...,0]; f1=half(G); f2=half(M[:,::-1]); fs=[f1,f2]
    def endcap(z_i):
        es=[]
        for f,g in((f1,G),(f2,M)):
            A,B=Vector(*g[z_i,0]),Vector(*g[z_i,-1]); es.append(min(f.edges(),key=lambda e:min((e@0-A).length+(e@1-B).length,(e@1-A).length+(e@0-B).length)))
        from nanocct.BRepBuilderAPI import BRepBuilderAPI_MakeWire,BRepBuilderAPI_MakeFace
        from nanocct.gp import gp_Pln,gp_Pnt,gp_Dir
        mw=BRepBuilderAPI_MakeWire(); [mw.Add(e.wrapped) for e in es]; A,B,Cc=G[z_i,0],G[z_i,-1],G[z_i,n//3]; N=np.cross(B-A,Cc-A); N/=np.linalg.norm(N)
        mf=BRepBuilderAPI_MakeFace(gp_Pln(gp_Pnt(*map(float,A)),gp_Dir(*map(float,N))),mw.Wire(),True); return Face(mf.Face())
    fs+=[endcap(0),endcap(-1)]
    s=None
    try:
        from nanocct.BRepBuilderAPI import BRepBuilderAPI_Sewing
        sw=BRepBuilderAPI_Sewing(.1); [sw.Add(f.wrapped) for f in fs]; sw.Perform(); from build123d import Shape
        cc=Compound(sw.SewedShape()) if 0 else Shape.cast(sw.SewedShape()); s=Solid(cc.shells()[0] if hasattr(cc,'shells') else cc); 
        if s.volume<0: s=Solid(s.wrapped.Reversed()) if hasattr(s.wrapped,'Reversed') else s
    except Exception as e: print('solid failed',repr(e))
    return m,s
def organic2(full,h,sfull=None,sh=None,vp=None):
    """full: rings (r,k,3), not mirrored; index 0 and index h are where the surface is split in two. Returns a watertight mesh and a B-spline solid."""
    full=np.array(full,float); r,k,_=full.shape; V=full.reshape(-1,3); F=[]
    idx=np.arange(r*k).reshape(r,k); a=idx[:-1]; b=idx[1:]; a2=np.roll(a,-1,1); b2=np.roll(b,-1,1); F=np.r_[np.c_[a.ravel(),a2.ravel(),b.ravel()],np.c_[a2.ravel(),b2.ravel(),b.ravel()]]
    c0,c1=len(V),len(V)+1; V=np.r_[V,full[0].mean(0)[None],full[-1].mean(0)[None]]; i0=idx[0]; i1=idx[-1]
    def cap(ix):      # flat end, triangulated inside its own outline (a fan from the middle runs outside a curved outline)
        import shapely; P=V[ix]; q=P-P.mean(0); _,_,A_=np.linalg.svd(q,full_matrices=False); uv=q@A_[:2].T; pg=shapely.Polygon(uv); T=[]
        if not pg.is_valid: return None
        for t in shapely.constrained_delaunay_triangles(pg).geoms: T.append([int(np.linalg.norm(uv-np.array(p),axis=1).argmin()) for p in t.exterior.coords[:3]])
        T=np.array(T); a_=uv[T]; w_=np.cross(a_[:,1]-a_[:,0],a_[:,2]-a_[:,0]) if False else (a_[:,1,0]-a_[:,0,0])*(a_[:,2,1]-a_[:,0,1])-(a_[:,1,1]-a_[:,0,1])*(a_[:,2,0]-a_[:,0,0])
        T[w_<0]=T[w_<0][:,::-1]; T=T if pg.exterior.is_ccw else T[:,::-1]; return ix[T]
    k0,k1=cap(i0),cap(i1); print('end caps',k0 is not None,k1 is not None)
    F=np.r_[F,np.c_[np.roll(i0,-1),i0,np.full(k,c0)] if k0 is None else k0[:,::-1],np.c_[i1,np.roll(i1,-1),np.full(k,c1)] if k1 is None else k1]; m=trimesh.Trimesh(V,F); 
    if m.volume<0: m.invert()
    sf=np.array(full if sfull is None else sfull,float); sh=h if sh is None else sh; G=sf[:,:sh+1].copy(); M=np.concatenate([sf[:,sh:],sf[:,:1]],1).copy(); n=G.shape[1]
    if vp is None: d_=np.linalg.norm(np.diff(sf,axis=0),axis=2).mean(1); vp=np.r_[0,np.cumsum(d_)]
    d_=np.linalg.norm(np.diff(np.concatenate([sf,sf[:,:1]],1),axis=1),axis=2).mean(0); up=np.r_[0,np.cumsum(d_)]
    def half(g,u_):                             # spline surface with one shared set of parameters, so that neighbouring patches meet exactly
        from scipy.interpolate import make_interp_spline as mis
        from nanocct.Geom import Geom_BSplineSurface
        from nanocct.gp import gp_Pnt
        from nanocct.BRepBuilderAPI import BRepBuilderAPI_MakeFace
        from nanocct.NCollection import NCollection_Array2,NCollection_Array1
        a_=mis(vp,g,k=3,axis=0); b_=mis(u_,a_.c,k=3,axis=1); c_=b_.c
        if c_.shape[0]!=g.shape[0]: c_=np.moveaxis(c_,0,1)
        P=NCollection_Array2[gp_Pnt](1,c_.shape[0],1,c_.shape[1])
        for i_ in range(c_.shape[0]):
            for j_ in range(c_.shape[1]): P.SetValue(i_+1,j_+1,gp_Pnt(*map(float,c_[i_,j_])))
        def kn(t_):
            q,m_=np.unique(t_,return_counts=True); A1=NCollection_Array1[float](1,len(q)); A2=NCollection_Array1[int](1,len(q))
            for i_,(x_,y_) in enumerate(zip(q,m_)): A1.SetValue(i_+1,float(x_)); A2.SetValue(i_+1,int(y_))
            return A1,A2
        k1,m1=kn(a_.t); k2,m2=kn(b_.t); return Face(BRepBuilderAPI_MakeFace(Geom_BSplineSurface(P,k1,k2,m1,m2,3,3),1e-6).Face())
    f1=half(G,up[:sh+1]); f2=half(M,up[sh:]); fs=[f1,f2]
    def endcap(z_i):
        es=[]
        for f,g in((f1,G),(f2,M)):
            A,B=Vector(*g[z_i,0]),Vector(*g[z_i,-1]); es.append(min(f.edges(),key=lambda e:min((e@0-A).length+(e@1-B).length,(e@1-A).length+(e@0-B).length)))
        from nanocct.BRepBuilderAPI import BRepBuilderAPI_MakeWire,BRepBuilderAPI_MakeFace
        from nanocct.gp import gp_Pln,gp_Pnt,gp_Dir
        mw=BRepBuilderAPI_MakeWire(); [mw.Add(e.wrapped) for e in es]; A,B,Cc=G[z_i,0],G[z_i,-1],G[z_i,n//3]; N=np.cross(B-A,Cc-A); N/=np.linalg.norm(N)
        mf=BRepBuilderAPI_MakeFace(gp_Pln(gp_Pnt(*map(float,A)),gp_Dir(*map(float,N))),mw.Wire(),True); return Face(mf.Face())
    fs+=[endcap(0),endcap(-1)]
    s=None
    try:
        from nanocct.BRepBuilderAPI import BRepBuilderAPI_Sewing
        sw=BRepBuilderAPI_Sewing(.1); [sw.Add(f.wrapped) for f in fs]; sw.Perform(); from build123d import Shape
        cc=Compound(sw.SewedShape()) if 0 else Shape.cast(sw.SewedShape()); s=Solid(cc.shells()[0] if hasattr(cc,'shells') else cc); 
        if s.volume<0: s=Solid(s.wrapped.Reversed()) if hasattr(s.wrapped,'Reversed') else s
        if not s.is_valid: s=s.fix() or s
    except Exception as e: print('solid failed',repr(e))
    return m,s
def facet(m):
    """Closed mesh to a faceted solid."""
    P=[Vector(*p) for p in m.vertices]; f=[Face(Wire.make_polygon([P[i] for i in t],close=True)) for t in m.faces]
    from nanocct.BRepBuilderAPI import BRepBuilderAPI_Sewing
    from build123d import Shape
    sw=BRepBuilderAPI_Sewing(1e-4); [sw.Add(q.wrapped) for q in f]; sw.Perform(); c=Shape.cast(sw.SewedShape()); return Solid(c.shells()[0])
