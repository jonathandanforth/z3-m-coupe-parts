# draft 2.0: the steel was 1.5% short. Stretched to the car model's length, agreed with the master thread on 1 January 2027. Runs last, on the files in out/.
import sys;sys.path[:0]=['work/w/src'];import csv,json,trimesh,numpy as np,cadquery as cq,shutil
from OCP.BRepBuilderAPI import BRepBuilderAPI_Sewing,BRepBuilderAPI_MakePolygon,BRepBuilderAPI_MakeFace,BRepBuilderAPI_MakeSolid; from OCP.gp import gp_Pnt; from OCP.TopoDS import TopoDS
S=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1)); O='work/w/out/'
def field(P):   # rearward 0 at Y 900 to 14 at 1875, back to 0 over the rear hem; up 4, none at the lower hem; the latch mouth rises 9.5 with the latch
    y,z=P[:,1],P[:,2]; t=np.clip((y-900)/975,0,1.03); back=1-S((y-1903)/46)
    b=np.exp(-((y-1876)/24)**4)*np.exp(-((z-559)/34)**4)
    return np.c_[0*y,14*t*back,(4*t*(1-b)+9.5*b)*back*S((z-300)/45)]
def solid(t,n):
    s=BRepBuilderAPI_Sewing(1e-4)
    for a in t.triangles:
        f=BRepBuilderAPI_MakeFace(BRepBuilderAPI_MakePolygon(*[gp_Pnt(*map(float,q)) for q in a],True).Wire(),True)
        if f.IsDone(): s.Add(f.Face())
    s.Perform(); q=s.SewedShape(); L=[cq.Shape.cast(BRepBuilderAPI_MakeSolid(TopoDS.Shell_s(k.wrapped)).Solid()) for k in cq.Shape.cast(q).Shells()]; cq.exporters.export(cq.Workplane(L[0] if len(L)==1 else cq.Compound.makeCompound(L)),O+f'step/{n}.step'); print(n,'step',len(L),all(k.isValid() for k in L))
W_=('door_shell','door_sealant','door_insulation','door_loom','door_airbag_lead')
for n in W_:
    m=trimesh.load(O+f'stl/{n}.stl'); m.merge_vertices(digits_vertex=4); m.vertices=m.vertices+field(m.vertices); m.export(O+f'stl/{n}.stl'); print(n,m.is_watertight,m.bounds.round(1).tolist())
    if n=='door_shell': m.export(O+'door_shell.stl')
    elif n=='door_loom' or n=='door_sealant' or n in('door_insulation','door_airbag_lead'): solid(m,n)
def rigid(n,f):
    s=cq.importers.importStep(O+f'step/{n}.step'); L=s.val().Solids() if len(s.vals())==1 else [k for v in s.vals() for k in v.Solids()]; L=[k.translate(cq.Vector(*map(float,f(np.array(k.BoundingBox().center.toTuple()))))) for k in L]
    cq.exporters.export(cq.Workplane(L[0] if len(L)==1 else cq.Compound.makeCompound(L)),O+f'step/{n}.step')
    m=trimesh.load(O+f'stl/{n}.stl'); P=[]
    c=m.split(only_watertight=False) if len(L)>1 else [m]
    if len(c)!=len(L): print('pieces',n,len(c),len(L))
    for k in c: k.apply_translation(f(k.bounds.mean(0))); P.append(k)
    trimesh.util.concatenate(P).export(O+f'stl/{n}.stl')
each=lambda c:field(np.atleast_2d(c))[0]
R={r['part']:(float(r['up_mm']),float(r['rearward_mm'])) for r in csv.DictReader(open('m-coupe-master/for-other-threads-2027-01-01/cabin-height/moved-parts.csv')) if r['set']=='doors' and r['how_moved']=='whole part'}
for n in('door_spot_welds','door_lower_clips'): rigid(n,each)      # every weld and clip by its own place
for n,(u,b) in R.items(): rigid(n,lambda c,u=u,b=b:np.array([0,b,u]))
rigid('door_label',each)
# striker: the car model's own, drawn from four photos, turned 7 degrees and moved (5, 2.6, 12)
m=trimesh.load('m-coupe-master/stage-2027-01-01-tunnel-and-gills/stl/f_striker.stl'); c0=m.bounds.mean(0); T=trimesh.transformations.rotation_matrix(np.radians(-7),[1,0,0],c0); T[:3,3]+=[5,2.6,12]
m.apply_transform(T); m.merge_vertices(digits_vertex=4); m.export(O+'stl/door_striker.stl'); print('striker',m.is_watertight,m.bounds.round(1).tolist()); solid(m,'door_striker')
for n in('striker_gasket','striker_plate'):
    s=cq.importers.importStep(O+f'step/{n}.step').val().rotate(cq.Vector(*c0),cq.Vector(c0[0]+1,*c0[1:]),-7).translate(cq.Vector(5,2.6,12)); cq.exporters.export(cq.Workplane(s),O+f'step/{n}.step'); k=trimesh.load(O+f'stl/{n}.stl'); k.apply_transform(T); k.export(O+f'stl/{n}.stl')
