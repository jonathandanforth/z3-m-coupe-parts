import cadquery as cq,trimesh,numpy as np,sys,manifold3d as mf
S=cq.Shape.importBrep(sys.argv[1]);v,f=S.tessellate(.04,.15)
m=trimesh.Trimesh([p.toTuple() for p in v],f);m.merge_vertices();print(len(m.faces),m.is_watertight)
M=mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)));print(M.status(),M.num_tri());M=M.simplify(.012);r=M.to_mesh()
o=trimesh.Trimesh(r.vert_properties[:,:3],r.tri_verts,process=False);print(len(o.faces),o.is_watertight,o.volume/1000,S.Volume()/1000);o.export(sys.argv[2])
