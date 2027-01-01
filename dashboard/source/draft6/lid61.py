exec(open('pad61.py').read())
from wcad import *
from build123d import *
from shapely.geometry import LineString
import shapely
# outline
e=np.c_[E0+dxy(E0)]; L_=LineString(np.vstack([e,e[:1]])); n=140; p=np.array([L_.interpolate(t,normalized=True).coords[0] for t in np.linspace(0,1,n,endpoint=False)])
from scipy.ndimage import gaussian_filter1d
p=gaussian_filter1d(p,1.2,axis=0,mode='wrap'); print('start',flush=True); print('outline',p.min(0).round(0),p.max(0).round(0),'area cm2',round(shapely.Polygon(p).area/100,1),'was',round(shapely.Polygon(E0).area/100,1))

xs=np.arange(-520,-149,10.); ys=np.arange(900,1100,8.)
xs=np.arange(-516,-155,9.); ys=np.arange(905,1092,8.5)
bz=shapely.Polygon(p).buffer(4); g=np.array([(x,y) for x in np.arange(-510,-160,6.) for y in np.arange(908,1088,6.) if bz.contains(shapely.Point(x,y))]); R0_=RBFInterpolator(g,S1(g),kernel='thin_plate_spline',smoothing=8.,neighbors=60)
XY=np.array([(x,y) for x in xs for y in ys]); ZZ=RBFInterpolator(g[::3],S1(g[::3]),kernel='thin_plate_spline',smoothing=8.)(XY).reshape(len(xs),len(ys)); print('z',ZZ.min().round(),ZZ.max().round(),'rms',np.sqrt(np.mean((R0_(g)-S1(g))**2)).round(2))
from OCP.GeomAPI import GeomAPI_PointsToBSplineSurface
from OCP.TColgp import TColgp_Array2OfPnt
from OCP.GeomAbs import GeomAbs_C2
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace
def surf(off):
    A=TColgp_Array2OfPnt(1,len(xs),1,len(ys))
    for i,x in enumerate(xs):
        for j,y in enumerate(ys): A.SetValue(i+1,j+1,gp_Pnt(float(x),float(y),float(ZZ[i,j])+off))
    return Face(BRepBuilderAPI_MakeFace(GeomAPI_PointsToBSplineSurface(A,3,5,GeomAbs_C2,.05).Surface(),1e-6).Face())
def fix(q): q=q.solids()[0] if not isinstance(q,Solid) else q; return q if q.volume>0 else Solid(q.wrapped.Reversed())
from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism
from OCP.gp import gp_Vec
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
from OCP.TopTools import TopTools_ListOfShape
def pr(f,dz): return fix(Solid(BRepPrimAPI_MakePrism(f.wrapped,gp_Vec(0,0,dz)).Shape()))
sl=pr(surf(-4.4),4.4); print('slab',round(sl.volume/1e3),sl.is_valid())
wf=Face(Wire([Edge.make_spline([Vector(*q,700) for q in p],periodic=True)])); co=pr(wf,300.); print('prism',round(co.volume/1e3),co.is_valid(),flush=True)
bz_=sl.bounding_box(); print('sl box',bz_.min,bz_.max,co.bounding_box().min,co.bounding_box().max,flush=True); c=BRepAlgoAPI_Common(sl.wrapped,co.wrapped); c.Build(); print('err',c.HasErrors(),c.IsDone(),flush=True); body=fix(Compound(c.Shape())); print('lid vol',round(body.volume/1e3,1),body.is_valid(),flush=True)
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
def frame(u,v):   # u along the lid (to the car's right), v up the slope
    c=cp+np.array([-u,0.]); 
    for _ in range(6):
        h=2.; ny=float((S1(c[None]+[0,h])-S1(c[None]-[0,h]))[0]/2/h); c=np.array([cp[0]-u,cp[1]-v/np.sqrt(1+ny*ny)])
    nx=float((S1(c[None]+[h,0])-S1(c[None]-[h,0]))[0]/2/h); z=float(S1(c[None])[0]); N=Vector(-nx,-ny,1).normalized(); X=Vector(-1,0,0); X=(X-N*X.dot(N)).normalized(); return Plane(origin=(c[0],c[1],z),x_dir=X,z_dir=N)
tools=[]
for t,wt,h,v in(('AIRBAG',44.,6.,-3.),('SRS',41.,4.4,4.2)):
    wd=[{'I':.4}.get(c,1.) for c in t]; g_=.22; tot=sum(wd)+g_*(len(t)-1); k=wt/tot; x=-wt/2
    for c,w in zip(t,wd):
        w*=k; pl=frame(x+w/2,v)
        for q in rings(c,w,h,-w/2,-h/2):
            mk=lambda r:Wire.make_polygon([pl.from_local_coords(Vector(a,b,-.45)) for a,b in list(r.coords)[:-1]],close=True); f=Face(mk(q.exterior),[mk(r) for r in q.interiors]); f=f if (f.normal_at()).dot(pl.z_dir)>0 else -f; tools.append(Solid.extrude(f,pl.z_dir*3.))
        x+=w+g_*k
print('tools',len(tools),round(time.time()-t0),flush=True)
r=body.cut(*tools); r=max(r.solids(),key=lambda a:a.volume); print('cut',r.is_valid(),round(body.volume-r.volume,1),'mm3',round(time.time()-t0),flush=True); body=r if r.is_valid() else body
export_step(body,'f61_airbag_lid.step'); m=mesh(body.wrapped,'n6/airbag_lid.stl'); print(m.is_watertight,len(m.faces),m.bounds.round(0).tolist())
