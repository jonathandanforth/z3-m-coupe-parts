"""Meshes that keep to the true surface. The kernel's default mesher sagged up to 5 mm inside large curved faces; checking the surface between points fixes that."""
import trimesh,numpy as np,time
from nanocct.IMeshTools import IMeshTools_Parameters
from nanocct.BRepMesh import BRepMesh_IncrementalMesh
from nanocct.BRepTools import BRepTools
from nanocct.TopLoc import TopLoc_Location
from nanocct.BRep import BRep_Tool
from nanocct.TopAbs import TopAbs_Orientation
def mesh(solid,defl=.1,ang=.2,inner=None,anginner=None,ctrl=True,minsize=.02):
    p=IMeshTools_Parameters(); p.Deflection=defl; p.Angle=ang; p.DeflectionInterior=inner or defl; p.AngleInterior=anginner or ang; p.MinSize=minsize; p.InternalVerticesMode=True; p.ControlSurfaceDeflection=ctrl; p.InParallel=False; p.Relative=False
    BRepTools.Clean_s(solid.wrapped); BRepMesh_IncrementalMesh(solid.wrapped,p); V=[];F=[];o=0
    for f in solid.faces():
        l=TopLoc_Location(); t=BRep_Tool.Triangulation_s(f.wrapped,l)
        if t is None: continue
        T=l.Transformation(); n=t.NbNodes(); 
        for i in range(1,n+1): q=t.Node(i).Transformed(T); V.append((q.X(),q.Y(),q.Z()))
        r=f.wrapped.Orientation()==TopAbs_Orientation.TopAbs_REVERSED
        c_=np.array(t.InternalTriangles())+(o-1); F.extend((c_[:,[0,2,1]] if r else c_).tolist())
        o+=n
    m=trimesh.Trimesh(np.array(V),F,process=False); m.merge_vertices(digits_vertex=4); m.update_faces(m.nondegenerate_faces()); return m
def fmesh(shape,defl=.1,ang=.2,digits=4):
    """All solids of a shape in one mesh."""
    L=[]
    for s in shape.solids(): q=mesh(s,defl,ang); q=trimesh.Trimesh(q.vertices,q.faces,process=False); q.merge_vertices(digits_vertex=digits); q.update_faces(q.nondegenerate_faces()); L.append(q)
    return trimesh.util.concatenate(L)
