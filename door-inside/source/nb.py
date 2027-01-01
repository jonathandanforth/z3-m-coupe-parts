import trimesh,numpy as np,manifold3d as mf,glob,os
def man(m):
    try: m.merge_vertices(); m.update_faces(m.nondegenerate_faces()); m.remove_unreferenced_vertices(); return mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
    except Exception: return None
A={os.path.basename(f)[:-4]:trimesh.load(f) for f in glob.glob('work/w/out/stl/*.stl')}; AB={k:m.bounds for k,m in A.items()}; A={k:man(m) for k,m in A.items()}
for f in glob.glob('interior/stl/door_*.stl'):
    b=os.path.basename(f)[:-4]; m=trimesh.load(f); q=m.bounds; k=man(m)
    if k is None or k.is_empty(): print('not checked',b); continue
    for a in A:
        if (AB[a][0]<q[1]).all() and (AB[a][1]>q[0]).all():
            v=(A[a]^k).volume()/1e3
            if v>.05: print(round(v,2),a,b)
