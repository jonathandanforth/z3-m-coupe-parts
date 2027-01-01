import sys; sys.path.insert(0,'work/w')
import numpy as np,trimesh,math,os,json
import manifold3d as m3
import cadquery as cq
from shapely.geometry import Polygon,Point,box as sbox,LineString,MultiPolygon
from shapely.ops import unary_union
from shapely import affinity
from shapely.geometry.polygon import orient
from OCP.GeomAPI import GeomAPI_PointsToBSplineSurface
from OCP.TColgp import TColgp_Array2OfPnt
from OCP.gp import gp_Pnt
from OCP.GeomAbs import GeomAbs_C2
from surf import HL,TL
V=cq.Vector
# ---------- meshes (lens optics)
def M(m): return m3.Manifold(m3.Mesh(np.asarray(m.vertices,'f4'),np.asarray(m.faces,'u4')))
def T(k,merge=True):
    a=k.to_mesh(); m=trimesh.Trimesh(np.asarray(a.vert_properties)[:,:3],np.asarray(a.tri_verts),process=False); m.update_faces(m.nondegenerate_faces(height=0)) if 0 else None; return m
def geoms(p): return [g for g in getattr(p,'geoms',[p]) if g.geom_type=='Polygon' and g.area>.05]
def prism(p,y0,y1):   # polygon in x,z pushed along y
    o=[]
    for g in geoms(p):
        g=orient(Polygon(g.exterior,g.interiors)); cs=m3.CrossSection([np.asarray(r.coords)[:-1].tolist() for r in [g.exterior,*g.interiors]])
        o.append(m3.Manifold.extrude(cs,y1-y0).rotate([90,0,0]).translate([0,y1,0]))
    return m3.Manifold.batch_boolean(o,m3.OpType.Add) if len(o)>1 else o[0]
def grid(P):   # closed skin from front and back point grids of the same size
    F,B=P; n,m=F.shape[:2]; v=np.concatenate([F.reshape(-1,3),B.reshape(-1,3)]); N=n*m; i=np.arange(N).reshape(n,m)
    a,b,c,d=i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(); f=[np.c_[a,b,c],np.c_[a,c,d],np.c_[a,c,b]+N,np.c_[a,d,c]+N]
    ring=np.r_[i[0,:-1],i[:-1,-1],i[-1,:0:-1],i[:0:-1,0]]; r2=np.roll(ring,-1); f+=[np.c_[ring,r2,r2+N],np.c_[ring,r2+N,ring+N]]
    t=trimesh.Trimesh(v,np.concatenate(f),process=False); 
    if t.volume<0: t.invert()
    return M(t)
def slab(S,p,d0,d1,dx=3.,dz=3.,y0=None):
    "part of the lens between depths d0 and d1 (numbers or functions of x,z) over polygon p"
    a,b,c,d=p.bounds; e=1.; X=np.linspace(a-e,c+e,max(2,int(np.ceil((c-a+2*e)/dx))+1)); Z=np.linspace(b-e,d+e,max(2,int(np.ceil((d-b+2*e)/dz))+1)); return slabg(S,p,d0,d1,X,Z)
def slabg(S,p,d0,d1,X,Z):
    x,z=np.meshgrid(X,Z,indexing='ij'); g=lambda q:q(x,z) if callable(q) else np.full(x.shape,float(q))
    k=grid((S.P(x,z,g(d0)),S.P(x,z,g(d1)))); return k^prism(p,-900 if S.sgn<0 else 2700,-250 if S.sgn<0 else 3300)
def add(*L): L=[x for x in L if x is not None]; return m3.Manifold.batch_boolean(L,m3.OpType.Add)
# ---------- solids
def wire(p): return cq.Wire.makePolygon([V(x,0,z) for x,z in np.asarray(p.coords)[:-1]],close=True)
def cprism(p,y0,y1):   # straight-sided prism of a polygon, as one solid per piece
    o=[]
    for g in geoms(p):
        f=cq.Face.makeFromWires(wire(g.exterior),[wire(r) for r in g.interiors]); o.append(cq.Solid.extrudeLinear(f,V(0,y1-y0,0)).moved(cq.Location(V(0,y0,0))))
    return o
def bsurf(P):
    a=TColgp_Array2OfPnt(1,P.shape[0],1,P.shape[1])
    for i in range(P.shape[0]):
        for j in range(P.shape[1]): a.SetValue(i+1,j+1,gp_Pnt(*map(float,P[i,j])))
    return cq.Face(__import__('OCP.BRepBuilderAPI',fromlist=['x']).BRepBuilderAPI_MakeFace(GeomAPI_PointsToBSplineSurface(a,3,6,GeomAbs_C2,.02).Surface(),1e-6).Face())
def sheet(S,b,d0,d1,dy0=0.,dy1=0.,n=(26,9)):
    "solid layer between two copies of the lens surface, over the box b=(x0,z0,x1,z1)"
    x,z=np.meshgrid(np.linspace(b[0],b[2],n[0]),np.linspace(b[1],b[3],n[1]),indexing='ij')
    g=lambda q:q(x,z) if callable(q) else q
    d0,d1,dy0,dy1=map(g,(d0,d1,dy0,dy1))
    if np.isscalar(d0) and np.isscalar(dy0) and np.isscalar(dy1) and d0==d1:
        q=cq.Solid.extrudeLinear(bsurf(S.P(x,z,d0,dy0)),V(0,dy1-dy0,0)); return q if q.Volume()>0 else cq.Solid(q.wrapped.Reversed())
    A=S.P(x,z,d0,dy0); B=S.P(x,z,d1,dy1); fa,fb=bsurf(A),bsurf(B)
    ea=lambda f:sorted(f.Edges(),key=lambda e:(round(e.Center().x),round(e.Center().z)))
    E=[]
    for e in fa.Edges():
        c=e.positionAt(.5); q=min(fb.Edges(),key=lambda k:(k.positionAt(.5)-c).Length); E.append(cq.Face.makeRuledSurface(e,q))
    sh=cq.Shell.makeShell([fa,fb,*E]); s=cq.Solid.makeSolid(sh)
    if s.Volume()<0: s=cq.Solid(s.wrapped.Reversed())
    return s
def one(L): L=list(L); return L[0] if len(L)==1 else L[0].fuse(*L[1:])
def csheet(S,p,d0,d1,dy0=0.,dy1=0.,n=(26,9),m=1.5):
    b=p.bounds; b=(b[0]-m,b[1]-m,b[2]+m,b[3]+m); s=sheet(S,b,d0,d1,dy0,dy1,n); lo,hi=(-900,-200) if S.sgn<0 else (2700,3300)
    return one([s.intersect(q) for q in cprism(p,lo,hi)])
def rev(prof,at,axis=(0,1,0)):   # turned part: (radius, distance along axis) pairs
    a=V(*axis).normalized(); u=V(0,0,1) if abs(a.z)<.9 else V(1,0,0); u=(u-a*u.dot(a)).normalized(); c=V(*at)
    pts=[c+u*float(r)+a*float(h) for r,h in prof]; f=cq.Face.makeFromWires(cq.Wire.makePolygon(pts,close=True)); s=cq.Solid.revolve(f,360.,c,c+a) ; return s if s.Volume()>0 else cq.Solid(s.wrapped.Reversed())
def cyl(r,at,h,axis=(0,1,0)): return cq.Solid.makeCylinder(float(r),float(h),V(*at),V(*axis))
def bx(x0,x1,y0,y1,z0,z1): return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
def tess(s,t=.08,a=.18):
    v,f=s.tessellate(t,a); m=trimesh.Trimesh([(p.x,p.y,p.z) for p in v],f,process=True); m.merge_vertices(); m.update_faces(m.nondegenerate_faces()); return m
OUTDIR='work/w/out'; os.makedirs(OUTDIR,exist_ok=True)
def save(n,solid=None,mesh=None):
    r={'n':n}
    if solid is not None:
        s=solid if not isinstance(solid,(list,tuple)) else cq.Compound.makeCompound(list(solid)); cq.exporters.export(cq.Workplane(obj=s),f'{OUTDIR}/{n}.step'); r['valid']=s.isValid(); r['solids']=len(s.Solids()); r['cadvol']=round(s.Volume()/1e3,2)
        if mesh is None:
            fine='filament' in n or 'cable' in n; mesh=[]
            for x in s.Solids():
                for tl,an in ((.05,.6),) if fine else ((.08,.18),(.05,.2),(.03,.25),(.12,.3)):
                    q=tess(x,tl,an)
                    if q.is_watertight: break
                mesh.append(q)
            mesh=trimesh.util.concatenate(mesh)
    if isinstance(mesh,m3.Manifold): mesh=T(mesh)
    mesh.export(f'{OUTDIR}/{n}.stl'); r.update(tight=bool(mesh.is_watertight),vol=round(mesh.volume/1e3,2),tris=len(mesh.faces),bounds=mesh.bounds.round(1).tolist()); print(json.dumps(r),flush=True)
def outline(name,sm=1.): p=Polygon(np.load(f'work/w/{name}_outline.npy')).buffer(0); return p.simplify(.06)
def sq(p,d): return p.buffer(-d,quad_segs=12)
def rnd(p,r): return p.buffer(-r,quad_segs=10).buffer(2*r,quad_segs=10).buffer(-r,quad_segs=10)
def helix(at,ax,r,pitch,h,w):   # small coiled wire
    n=max(12,int(h/pitch*12)); a=V(*ax).normalized(); u=V(0,0,1) if abs(a.z)<.9 else V(1,0,0); u=(u-a*u.dot(a)).normalized(); v=a.cross(u); c=V(*at)
    P=[c+a*(h*i/n)+(u*math.cos(2*math.pi*h*i/n/pitch)+v*math.sin(2*math.pi*h*i/n/pitch))*r for i in range(n+1)]; return tube(P,w)
def tube(P,r,close=False):
    P=[V(*p) if not isinstance(p,V) else p for p in P]; e=cq.Edge.makeSpline(P) if len(P)>2 else cq.Edge.makeLine(*P); w=cq.Wire.assembleEdges([e]); pl=cq.Plane(P[0],normal=e.tangentAt(0)); c=cq.Wire.assembleEdges([cq.Edge.makeCircle(r,P[0],pl.zDir)]); return cq.Solid.sweep(c,[],w)
def hexnut(at,af,h,ax=(0,1,0),bore=0,fl=0,ft=1.2):
    pl=cq.Plane(V(*at),normal=V(*ax)); w=cq.Workplane(pl).polygon(6,af/math.cos(math.pi/6)).extrude(h); 
    if fl: w=w.union(cq.Workplane(pl).circle(fl).extrude(ft))
    if bore: w=w.cut(cq.Workplane(pl).circle(bore).extrude(h))
    return w.val() if len(w.vals())==1 else w.combine().val()
def loc(at,x,n): return cq.Plane(V(*at),xDir=V(*x),normal=V(*n))
def thread(at,ax,r,l,p,dep=.45):   # screw shaft: rings of a thread
    n=int(l/p); pr=[(0,0)]
    for i in range(n): pr+=[(r-dep,i*p),(r,i*p+.5*p)]
    pr+=[(r-dep,n*p),(r*.45,n*p+r*.7),(0,n*p+r*.7)]; return rev(pr,at,ax)

def mm(s,t=.06,a=.2):   # solid to exact mesh solid
    o=[]
    for x in (s if isinstance(s,(list,tuple)) else [s]):
        for q in x.Solids():
            for tl,an in ((t,a),(.05,.25),(.03,.15),(.1,.3)):
                m=tess(q,tl,an)
                if m.is_watertight: break
            else: print('open piece',q.Volume(),q.BoundingBox().center)
            if m.volume<0: m.invert()
            o.append(M(m))
    return add(*o)
def mfac(k): return max(T(k).split(only_watertight=False),key=lambda q:q.volume)

def facet_step(m,n):   # a mesh written as one flat-faced solid, flat areas joined
    from OCP.BRepBuilderAPI import BRepBuilderAPI_Sewing
    from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain
    from OCP.TopoDS import TopoDS
    v=[V(*p) for p in m.vertices]; w=BRepBuilderAPI_Sewing(1e-4)
    for f in m.faces:
        try: w.Add(cq.Face.makeFromWires(cq.Wire.makePolygon([v[i] for i in f],close=True)).wrapped)
        except Exception: pass
    w.Perform(); sh=cq.Shape.cast(w.SewedShape()); s=cq.Solid.makeSolid(sh.Shells()[0]) if sh.Shells() else sh
    u=ShapeUpgrade_UnifySameDomain(s.wrapped,True,True,True); u.SetLinearTolerance(1e-3); u.SetAngularTolerance(2e-3); u.Build(); q=cq.Shape.cast(u.Shape())
    if not q.isValid(): q=s
    cq.exporters.export(cq.Workplane(obj=q),f'{OUTDIR}/{n}.step'); print(n,'step valid',q.isValid(),'closed',len(sh.Shells())==1,'faces',len(q.Faces()),'vol',round(q.Volume()/1e3,2),'kB',os.path.getsize(f'{OUTDIR}/{n}.step')//1000)
