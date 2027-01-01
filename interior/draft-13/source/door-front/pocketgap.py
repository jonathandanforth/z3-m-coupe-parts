import trimesh,numpy as np,glob,os
m=trimesh.load('work/w/c13/new/door_map_pocket.stl'); c=trimesh.load('work/w/c13/new/door_coin_box.stl')
def M(t): t=t.copy(); v=np.array(t.vertices); v+=np.c_[0*v[:,0],11+9*(v[:,1]-904)/930,0*v[:,0]+4]; return trimesh.Trimesh(v,t.faces,process=False)
import manifold3d as mf
def K(t): t=t.copy(); t.merge_vertices(digits_vertex=4); return mf.Manifold(mf.Mesh(np.asarray(t.vertices,np.float32),np.asarray(t.faces,np.uint32)))
P=M(m); A=K(P); print(A.status())
for f in glob.glob('work/w/nt/doorstl23/*.stl'):
    t=trimesh.load(f); b=t.bounds
    if (b[0]>P.bounds[1]).any() or (b[1]<P.bounds[0]).any(): continue
    for s in t.split(only_watertight=False) if len(t.faces)<300000 else [t]:
        B=K(s)
        if B.status()!=mf.Error.NoError: print('  skip',os.path.basename(f)); continue
        v=(A^B).volume()
        if v>.5: q=(A^B).bounding_box(); print(os.path.basename(f),round(v,1),[round(x) for x in q])
