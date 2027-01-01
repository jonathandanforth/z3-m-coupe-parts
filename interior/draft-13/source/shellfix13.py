import sys; sys.path.insert(0,'work/w/build')
from build123d import *; from surfmesh import fmesh; import trimesh
O='work/w/c13/out/'; S=import_step(O+'console_shell.step').solids()[0]
F=[f for f in S.faces() if f.geom_type==GeomType.PLANE and abs(f.area-238.277)<.01][0]; n=F.normal_at(); n=n if n.X>0 else -n
C=[f for f in S.faces() if f.geom_type==GeomType.CYLINDER and abs(f.area-149.54)<.01][0]; ax=C.axis_of_rotation; c=ax.position; t=(F.center()-c).dot(n)/ax.direction.dot(n); b=C.bounding_box(); g=F.center(); yz=(1911.24,425.17); p=Vector(g.X-((yz[0]-g.Y)*n.Y+(yz[1]-g.Z)*n.Z)/n.X,*yz); print(p,'axis',p,ax.direction)
r=S-Plane(origin=p-n*.06,z_dir=n)*Cylinder(8.75,9,align=(Align.CENTER,Align.CENTER,Align.MIN)); r=max(r.solids(),key=lambda q:q.volume); print(round(S.volume-r.volume,2),r.is_valid)
for t,a in((.06,.25),(.08,.3),(.05,.22)):
    m=fmesh(r,t,a); m.merge_vertices(digits_vertex=3); m.update_faces(m.nondegenerate_faces(height=1e-7)); m.remove_unreferenced_vertices(); trimesh.repair.fill_holes(m); m.export('t_shell.stl'); w=trimesh.load('t_shell.stl'); print(t,m.is_watertight,w.is_watertight,round(w.volume),round(r.volume))
    if w.is_watertight: export_step(r,O+'console_shell.step'); w.export(O+'console_shell.stl'); print('SAVED'); break
    import numpy as np; u,k=np.unique(m.edges_sorted,axis=0,return_counts=True); q=m.vertices[np.unique(u[k!=2])]; print(len(q),q.min(0).round(1),q.max(0).round(1),m.vertices[u[k!=2][:4]].round(2).tolist())
