import sys,glob,trimesh,numpy as np
a=list(map(float,sys.argv[1:7]))
for f in sorted(glob.glob('project/w/d3/stl/*.stl')):
    q=trimesh.load(f)
    if (q.bounds[0]<(a[1],a[3],a[5])).all() and (q.bounds[1]>(a[0],a[2],a[4])).all():
        v=np.asarray(q.triangles_center);k=((v>(a[0],a[2],a[4]))&(v<(a[1],a[3],a[5]))).all(1)
        if k.sum()>3:print(f.split('/')[-1][:-4],q.bounds.round(0).astype(int).tolist())
