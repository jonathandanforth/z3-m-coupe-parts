import sys;sys.path[:0]=['work/w/src'];import trimesh,numpy as np,fast_simplification,cadquery as cq
from OCP.BRep import BRep_Builder,BRep_Tool; from OCP.BRepBuilderAPI import BRepBuilderAPI_MakePolygon,BRepBuilderAPI_MakeFace,BRepBuilderAPI_MakeSolid,BRepBuilderAPI_MakeEdge,BRepBuilderAPI_MakeVertex,BRepBuilderAPI_MakeWire; from OCP.gp import gp_Pnt; from OCP.TopoDS import TopoDS_Shell,TopoDS
m=trimesh.load('work/w/out/door_shell.stl');m.merge_vertices(digits_vertex=3)
v,f=fast_simplification.simplify(m.vertices.astype(np.float64),m.faces.astype(np.int32),target_reduction=.85,agg=9);t=trimesh.Trimesh(v,f);t.merge_vertices();print(len(t.faces),t.is_watertight,round(t.volume/1e3,1),round(m.volume/1e3,1))
d=trimesh.proximity.closest_point(m,t.vertices[::12])[1];print('max shift',d.max().round(2))
V=[BRepBuilderAPI_MakeVertex(gp_Pnt(*map(float,p))).Vertex() for p in t.vertices];E={}
def e(a,b):
    k=(min(a,b),max(a,b)); E.setdefault(k,None)
    if E[k] is None:E[k]=BRepBuilderAPI_MakeEdge(V[k[0]],V[k[1]]).Edge()
    return E[k] if a==k[0] else TopoDS.Edge_s(E[k].Reversed())
S=TopoDS_Shell();B=BRep_Builder();B.MakeShell(S);bad=0
for a,b,c in t.faces:
    w=BRepBuilderAPI_MakeWire(e(a,b),e(b,c),e(c,a));q=BRepBuilderAPI_MakeFace(w.Wire(),True)
    if q.IsDone():B.Add(S,q.Face())
    else:bad+=1
S.Closed(True);s=cq.Shape.cast(BRepBuilderAPI_MakeSolid(S).Solid());print('bad',bad,'vol',round(s.Volume()/1e3,1));cq.exporters.export(cq.Workplane(s),'work/w/out/step/door_shell.step')
