import cadquery as cq,numpy as np,math
from matplotlib.path import Path
from scipy.interpolate import LinearNDInterpolator,NearestNDInterpolator
from scipy.ndimage import gaussian_filter
from OCP.TColgp import TColgp_HArray2OfPnt
from OCP.gp import gp_Pnt,gp_Trsf,gp_Ax2,gp_Dir
from OCP.GeomAPI import GeomAPI_PointsToBSplineSurface
from OCP.GeomAbs import GeomAbs_C2
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace,BRepBuilderAPI_Sewing,BRepBuilderAPI_MakeSolid
from OCP.BRepFill import BRepFill
from OCP.TopoDS import TopoDS
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_EDGE,TopAbs_SHELL
from OCP.BRepLib import BRepLib
V=cq.Vector
def surf(P):
    n,m=P.shape[:2];A=TColgp_HArray2OfPnt(1,n,1,m)
    for i in range(n):
        for j in range(m):A.SetValue(i+1,j+1,gp_Pnt(*map(float,P[i,j])))
    return GeomAPI_PointsToBSplineSurface(A,3,5,GeomAbs_C2,.35).Surface()
def thick(P,t):
    """closed solid between grid surface P and its offset by t along -normal"""
    du=np.gradient(P,axis=0);dv=np.gradient(P,axis=1);n=np.cross(du,dv);n/=np.linalg.norm(n,axis=2)[:,:,None];n*=np.sign(n[...,2:3]+1e-9)
    n=np.stack([gaussian_filter(n[...,k],1) for k in range(3)],-1);n/=np.linalg.norm(n,axis=2)[:,:,None]
    S1,S2=surf(P),surf(P-n*t);f1=BRepBuilderAPI_MakeFace(S1,1e-6).Face();f2=BRepBuilderAPI_MakeFace(S2,1e-6).Face()
    def iso(S,k):
        u0,u1,v0,v1=S.Bounds();return [S.UIso(u0),S.UIso(u1),S.VIso(v0),S.VIso(v1)][k]
    from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeEdge
    sw=BRepBuilderAPI_Sewing(.05);sw.Add(f1);sw.Add(f2)
    for k in range(4):sw.Add(BRepFill.Face_s(BRepBuilderAPI_MakeEdge(iso(S1,k)).Edge(),BRepBuilderAPI_MakeEdge(iso(S2,k)).Edge()))
    sw.Perform();e=TopExp_Explorer(sw.SewedShape(),TopAbs_SHELL);s=BRepBuilderAPI_MakeSolid(TopoDS.Shell_s(e.Current())).Solid();BRepLib.OrientClosedSolid_s(s);return cq.Workplane(obj=cq.Solid(s))
def polyprism(pts,z0,z1,fillet=0):
    w=cq.Workplane('XY',origin=(0,0,z0)).polyline([tuple(p) for p in pts]).close().extrude(z1-z0);return w.edges('|Z').fillet(fillet) if fillet else w
def cyl(p,d,h,r,r2=None):
    p=V(*p);d=V(*d).normalized();return cq.Workplane(obj=cq.Solid.makeCylinder(r,h,p,d) if r2 is None else cq.Solid.makeCone(r,r2,h,p,d))
def plane(p,z,x=(1,0,0)):return cq.Workplane(cq.Plane(origin=tuple(p),xDir=tuple(x),normal=tuple(z)))
def rev(p,d,prof,x=None):
    """revolve (r,h) profile about axis d through p"""
    d=np.array(d,float);d/=np.linalg.norm(d);x=np.array(x if x is not None else ([1,0,0] if abs(d[0])<.9 else [0,1,0]),float);x-=x@d*d;x/=np.linalg.norm(x)
    pl=cq.Plane(origin=tuple(p),xDir=tuple(x),normal=tuple(np.cross(x,d)));return cq.Workplane(pl).polyline(prof).close().revolve(360,(0,0,0),(0,1,0))
def tube(pts,r,ri=None,spline=True):
    pts=[V(*p) for p in pts];path=cq.Wire.assembleEdges([cq.Edge.makeSpline(pts)]) if spline and len(pts)>2 else cq.Wire.assembleEdges([cq.Edge.makeLine(a,b) for a,b in zip(pts,pts[1:])])
    t=path.edges().vals()[0].tangentAt(0) if hasattr(path.edges(),'vals') else cq.Workplane(obj=path).edges().vals()[0].tangentAt(0)
    pl=cq.Plane(origin=pts[0].toTuple(),normal=t.toTuple());w=cq.Workplane(pl).circle(r)
    if ri:w=w.circle(ri)
    return w.sweep(cq.Workplane(obj=path),isFrenet=False,transition='round')
def vtube(pts,rs):
    """loft through circles of varying radius along spline"""
    P=np.array(pts,float);T=np.gradient(P,axis=0);w=None;ws=[]
    for p,t,r in zip(P,T,rs):ws.append(cq.Wire.makeCircle(r,V(*p),V(*t)))
    return cq.Workplane(obj=cq.Solid.makeLoft(ws,False))
def hexa(p,d,af,h):
    d=np.array(d,float);x=[1,0,0] if abs(d[0])<.9 else [0,1,0];return plane(p,d,np.cross(np.cross(d,x),d)).polygon(6,af/math.cos(math.pi/6)).extrude(h)
def nut(p,d,af=13,h=11,fl=24,stud=0,sr=4):
    r=cyl(p,d,2.5,fl/2).union(hexa(p,d,af,h));return r.union(cyl(p,d,h+stud,sr)) if stud else r
def fil(w,r,sel=None):
    for k in(r,r*.6,r*.3):
        try:
            q=(w.edges(sel) if sel else w.edges()).fillet(k)
            if q.val().isValid() and q.val().Volume()>0:return q
        except Exception:pass
    return w
def mir(w):return cq.Workplane(obj=w.val().mirror('YZ'))
def box(x0,x1,y0,y1,z0,z1):return cq.Workplane('XY').box(x1-x0,y1-y0,z1-z0,centered=False).translate((x0,y0,z0))
# --- scan sheet
_h=np.load('/home/user/w/hf.npz');Ha,Hy=_h['Ha'],_h['Hy'];X0,X1,Y0,Y1=_h['ext'];gx=X0+(np.arange(Ha.shape[1])+.5)*2;gy=Y0+(np.arange(Ha.shape[0])+.5)*2;GX,GY=np.meshgrid(gx,gy)
def field(x0,x1,y0,y1,use,step=5,sig=1.2,syn=None,yellow=False):
    """smooth height grid; use(X,Y)->bool mask of trusted scan cells; syn: extra [x,y,z]"""
    H=Hy if yellow else Ha;m=use(GX,GY)&np.isfinite(H);
    from scipy.ndimage import median_filter
    Hm=np.where(np.isfinite(H),H,np.nan);med=median_filter(np.nan_to_num(Hm,nan=0),5);m&=abs(H-med)<6
    Q=np.c_[GX[m],GY[m],H[m]]
    # average into step cells
    k=np.round(Q[:,:2]/step).astype(int);u,i=np.unique(k,axis=0,return_inverse=True);i=i.ravel();n=np.bincount(i);Q=np.c_[[np.bincount(i,Q[:,a])/n for a in range(3)]].T
    if syn is not None:Q=np.r_[Q,np.array(syn,float)]
    xs=np.arange(x0,x1+step/2,step);ys=np.arange(y0,y1+step/2,step);X,Y=np.meshgrid(xs,ys)
    from scipy.interpolate import RBFInterpolator
    Zz=RBFInterpolator(Q[:,:2],Q[:,2],neighbors=40,smoothing=1.,kernel='linear')(np.c_[X.ravel(),Y.ravel()]).reshape(X.shape)
    Zz=gaussian_filter(Zz,sig,mode='nearest');return np.stack([X,Y,Zz],-1)
def inp(poly):
    p=Path(poly);return lambda X,Y:p.contains_points(np.c_[X.ravel(),Y.ravel()]).reshape(X.shape)
def heightsheet(P,outer,holes,t):
    """solid sheet from height grid P (uniform X,Y): outline and holes are cut in the surface's own X,Y parameters"""
    from OCP.TColStd import TColStd_HArray2OfReal
    from OCP.TColgp import TColgp_Array2OfPnt
    from OCP.Geom import Geom_BSplineSurface
    from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeEdge,BRepBuilderAPI_MakeWire
    from OCP.Geom2d import Geom2d_Line,Geom2d_Circle
    from OCP.GCE2d import GCE2d_MakeSegment
    from OCP.gp import gp_Pnt2d,gp_Ax22d,gp_Dir2d,gp_Vec,gp_Ax2d
    from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism
    from OCP.ShapeFix import ShapeFix_Face
    xs,ys=P[0,:,0],P[:,0,1];A=TColStd_HArray2OfReal(1,len(xs),1,len(ys))
    for i in range(len(xs)):
        for j in range(len(ys)):A.SetValue(i+1,j+1,float(P[j,i,2]))
    g=GeomAPI_PointsToBSplineSurface();g.Interpolate(A,float(xs[0]),float(xs[1]-xs[0]),float(ys[0]),float(ys[1]-ys[0]));S=g.Surface();u0,u1,v0,v1=S.Bounds()
    a=S.Value(u0,v0);b=S.Value(u1,v1);sx=(u1-u0)/(b.X()-a.X());sy=(v1-v0)/(b.Y()-a.Y());m=lambda x,y:gp_Pnt2d(u0+(x-a.X())*sx,v0+(y-a.Y())*sy)
    q=S.Value(m(33,-501).X(),m(33,-501).Y());assert abs(q.X()-33)<.01 and abs(q.Y()+501)<.01
    def wire(p):
        w=BRepBuilderAPI_MakeWire();p=list(p)
        ar=sum(p[i-1][0]*p[i][1]-p[i][0]*p[i-1][1] for i in range(len(p)))
        if ar<0:p=p[::-1]
        for c,d in zip(p,p[1:]+p[:1]):w.Add(BRepBuilderAPI_MakeEdge(GCE2d_MakeSegment(m(*c),m(*d)).Value(),S).Edge())
        return w.Wire()
    f=BRepBuilderAPI_MakeFace(S,wire(outer),True)
    for h in holes:
        if len(h)==3 and not hasattr(h[0],'__len__'):h=[(h[0]+h[2]*math.cos(k),h[1]+h[2]*math.sin(k)) for k in np.arange(0,2*math.pi-.01,math.pi/12)]
        f.Add(TopoDS.Wire_s(wire(h).Reversed()))
    fx=ShapeFix_Face(f.Face());fx.Perform();F=fx.Face()
    from OCP.BRepLib import BRepLib as BL;BL.BuildCurves3d_s(F)
    return cq.Workplane(obj=cq.Shape.cast(BRepPrimAPI_MakePrism(F,gp_Vec(0,0,-t)).Shape()))
def rnd(p,r):
    o=[];n=len(p)
    for i in range(n):
        a,b,c=np.array(p[i-1],float),np.array(p[i],float),np.array(p[(i+1)%n],float);d1,d2=np.linalg.norm(a-b),np.linalg.norm(c-b);k=min(r,d1/2.6,d2/2.6);A=b+(a-b)/d1*k;B=b+(c-b)/d2*k
        for t in(0,.33,.67,1):o.append(tuple((1-t)**2*A+2*t*(1-t)*b+t*t*B))
    return o
