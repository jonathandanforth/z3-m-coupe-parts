"""Trim the free outer ends of the two padded covers along a straight line, so the warp leaves no waves in the edge."""
import numpy as np,trimesh,sys
from build123d import *
from OCP.BRepTools import BRepTools
from OCP.BRep import BRep_Builder
from OCP.TopoDS import TopoDS_Shape
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common,BRepAlgoAPI_Cut
from wcad import *
def vol(s):
    from OCP.GProp import GProp_GProps; from OCP.BRepGProp import BRepGProp; g=GProp_GProps(); BRepGProp.VolumeProperties_s(s,g); return g.Mass()
import manifold3d as mf
def load(f): s=TopoDS_Shape(); BRepTools.Read_s(s,f,BRep_Builder()); return s
for n,sg in(('driver_cover',1),('passenger_cover',-1)):
    m=trimesh.load(f'w6/dash_{n}.stl'); m.merge_vertices(digits_vertex=4); v=m.vertices; ys=np.arange(880,1080,8.); X=[]
    for y in ys: q=v[abs(v[:,1]-y)<6]; X.append((q[:,0]*sg).max())
    X=np.array(X); k=ys<(1064 if sg>0 else 990); 
    c=np.polyfit(ys[k],X[k],2 if sg>0 else 1); r=X[k]-np.polyval(c,ys[k]); off=-np.percentile(r,3)+.3; print(n,c,'waves',r.min().round(1),r.max().round(1))
    yy=np.linspace(780,1200,15); pts=[(sg*(np.polyval(c,min(max(y,850),ys[k].max()))-off),y) for y in yy]
    poly=[Vector(x,y,600) for x,y in pts]+[Vector(sg*760,1200,600),Vector(sg*760,780,600)]
    t=Solid.extrude(Face(Wire.make_polygon(poly,close=True)),Vector(0,0,350)); s=load(f'w6/dash_{n}.brep')
    q=BRepAlgoAPI_Cut(s,t.wrapped); r=q.Shape(); r,ok=fixed(r); a=vol(s); b=vol(r); print('step cut ok',ok,'vol',round(a/1e3,1),'->',round(b/1e3,1),'solids',len(smap(r,TopAbs_SOLID)),'tol',round(tol(r),2))
    tm=trimesh.load_mesh('work/z.stl') if False else None; mm=mesh(r,f'work/tr_{n}.stl'); print('mesh',mm.is_watertight,round(mm.volume/1e3,1),mm.bounds.round(0).tolist())
    BRepTools.Write_s(r,f'work/tr_{n}.brep')
