from wcad import *
from build123d import *
import shapely,numpy as np
_d=np.load('work/lid_in.npz'); p,xs,ys,ZZ,FR=[_d[k] for k in('p','xs','ys','ZZ','FR')]
from OCP.GeomAPI import GeomAPI_PointsToBSplineSurface
from OCP.TColgp import TColgp_Array2OfPnt
from OCP.GeomAbs import GeomAbs_C2
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace
from scipy.interpolate import make_interp_spline
from OCP.Geom import Geom_BSplineSurface
from OCP.TColStd import TColStd_Array1OfReal,TColStd_Array1OfInteger
def knots(t):
    u,m=np.unique(t.round(9),return_counts=True); K=TColStd_Array1OfReal(1,len(u)); M=TColStd_Array1OfInteger(1,len(u))
    for i,(x,y) in enumerate(zip(u,m)): K.SetValue(i+1,float(x)); M.SetValue(i+1,int(y))
    return K,M
sx=make_interp_spline(xs,ZZ,k=3); sy=make_interp_spline(ys,sx.c.T,k=3); CZ=sy.c.T; tx_,ty_=sx.t,sy.t; gx_=np.array([tx_[i+1:i+4].mean() for i in range(len(xs))]); gy_=np.array([ty_[i+1:i+4].mean() for i in range(len(ys))])
def surf(off):
    A=TColgp_Array2OfPnt(1,len(xs),1,len(ys))
    for i in range(len(xs)):
        for j in range(len(ys)): A.SetValue(i+1,j+1,gp_Pnt(float(gx_[i]),float(gy_[j]),float(CZ[i,j])+off))
    ku,mu=knots(tx_); kv,mv=knots(ty_); return Face(BRepBuilderAPI_MakeFace(Geom_BSplineSurface(A,ku,kv,mu,mv,3,3),1e-6).Face())
def fix(q): q=q.solids()[0] if not isinstance(q,Solid) else q; return q if q.volume>0 else Solid(q.wrapped.Reversed())
from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism
from OCP.gp import gp_Vec
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
from OCP.TopTools import TopTools_ListOfShape
def pr(f,dz): return fix(Solid(BRepPrimAPI_MakePrism(f.wrapped,gp_Vec(0,0,dz)).Shape()))
sl=pr(surf(-4.4),4.4); print('slab',round(sl.volume/1e3),sl.is_valid())
wf=Face(Wire([Edge.make_spline([Vector(*q,700) for q in p],periodic=True)])); co=pr(wf,300.); print('prism',round(co.volume/1e3),co.is_valid(),flush=True)
bz_=sl.bounding_box(); print('sl box',bz_.min,bz_.max,co.bounding_box().min,co.bounding_box().max,flush=True); c=BRepAlgoAPI_Common(sl.wrapped,co.wrapped); c.Build(); body=max(Compound(c.Shape()).solids(),key=lambda a:abs(a.volume)); body=fix(body); print('lid vol',round(body.volume/1e3,1),body.is_valid(),flush=True)
# lettering, letter by letter on the local tangent plane
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
from shapely.ops import unary_union
from shapely import affinity
import time; t0=time.time()
def rings(t,w,h,x0,y0):
    P=[shapely.Polygon(q) for q in TextPath((0,0),t,size=20,prop=FontProperties(family='DejaVu Sans',weight='bold')).to_polygons() if len(q)>3]; P.sort(key=lambda q:-q.area); g=P[0]
    for q in P[1:]: g=g.difference(q) if g.contains(q.representative_point()) else g.union(q)
    x,y,X,Y=g.bounds; g=affinity.translate(g,-x,-y); g=affinity.scale(g,w/(X-x),h/(Y-y),origin=(0,0)); g=affinity.translate(g,x0,y0); r=g.buffer(.25,join_style=2).difference(g.buffer(-.25,join_style=2)).simplify(.03); return [q for q in getattr(r,'geoms',[r]) if q.area>.2]
cp=np.array([-457.5,988.5]); 
def frame_old(u,v):   # u along the lid (to the car's right), v up the slope
    c=cp+np.array([-u,0.]); 
    for _ in range(6):
        h=2.; ny=float((S1(c[None]+[0,h])-S1(c[None]-[0,h]))[0]/2/h); c=np.array([cp[0]-u,cp[1]-v/np.sqrt(1+ny*ny)])
    nx=float((S1(c[None]+[h,0])-S1(c[None]-[h,0]))[0]/2/h); z=float(S1(c[None])[0]); N=Vector(-nx,-ny,1).normalized(); X=Vector(-1,0,0); X=(X-N*X.dot(N)).normalized(); return Plane(origin=(c[0],c[1],z),x_dir=X,z_dir=N)
tools=[]; I_=iter(FR)
def frame(u,v):
    a,b,z,nx,ny,nz=map(float,next(I_)); N=Vector(nx,ny,nz).normalized(); X=Vector(-1,0,0); X=(X-N*X.dot(N)).normalized(); return Plane(origin=(a,b,z),x_dir=X,z_dir=N)

for t,wt,h,v in(('AIRBAG',44.,6.,-3.),('SRS',41.,4.4,4.2)):
    wd=[{'I':.4}.get(c,1.) for c in t]; g_=.22; tot=sum(wd)+g_*(len(t)-1); k=wt/tot; x=-wt/2
    for c,w in zip(t,wd):
        w*=k; pl=frame(x+w/2,v)
        for q in rings(c,w,h,-w/2,-h/2):
            mk=lambda r:Wire.make_polygon([pl.from_local_coords(Vector(a,b,-.45)) for a,b in list(r.coords)[:-1]],close=True); f=Face(mk(q.exterior),[mk(r) for r in q.interiors]); f=f if (f.normal_at()).dot(pl.z_dir)>0 else -f; tools.append(fix(Solid.extrude(f,pl.z_dir*3.)))
        x+=w+g_*k
print('tools',len(tools),round(time.time()-t0),flush=True)
r=body.cut(*tools); r=max(r.solids(),key=lambda a:a.volume); print('cut',r.is_valid(),round(body.volume-r.volume,1),'mm3',round(time.time()-t0),flush=True); body=r if r.is_valid() else body
export_step(body,'f61_airbag_lid.step'); m=mesh(body.wrapped,'n6/airbag_lid.stl'); print(m.is_watertight,len(m.faces),m.bounds.round(0).tolist())
