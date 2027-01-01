import sys,time,trimesh,numpy as np,manifold3d as mf
from OCP.BRepBuilderAPI import *
from OCP.gp import gp_Pnt
from OCP.TopoDS import TopoDS
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import *
from OCP.STEPControl import *
from OCP.Interface import Interface_Static
from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain
t=time.time(); n,ref,tol=sys.argv[1],sys.argv[2],float(sys.argv[3])
m=trimesh.load(f'n8/{ref}.stl'); m.merge_vertices(digits_vertex=4); q=mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32))).simplify(tol).to_mesh(); V=q.vert_properties[:,:3].astype(float); F=q.tri_verts; print(n,len(m.faces),'->',len(F),flush=True)
S=BRepBuilderAPI_Sewing(1e-4)
for a,b,c in F:
    w=BRepBuilderAPI_MakePolygon(gp_Pnt(*V[a]),gp_Pnt(*V[b]),gp_Pnt(*V[c]),True)
    f=BRepBuilderAPI_MakeFace(w.Wire(),True)
    if f.IsDone(): S.Add(f.Face())
S.Perform(); sh=S.SewedShape(); e=TopExp_Explorer(sh,TopAbs_SHELL); k=0; W=STEPControl_Writer(); Interface_Static.SetIVal_s('write.surfacecurve.mode',0)
while e.More(): so=BRepBuilderAPI_MakeSolid(TopoDS.Shell_s(e.Current())).Solid(); W.Transfer(so,STEPControl_AsIs); k+=1; e.Next()
W.Write(f'st8/dash_{n}.step'); print('shells',k,round(time.time()-t))
