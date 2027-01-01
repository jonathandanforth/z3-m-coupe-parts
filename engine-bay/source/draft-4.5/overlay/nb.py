import sys,glob,trimesh,numpy as np
m=trimesh.load(sys.argv[1]);b=m.bounds
for f in sorted(glob.glob('project/w/d3/stl/*.stl')):
    q=trimesh.load(f)
    if (q.bounds[0]<b[1]).all() and (q.bounds[1]>b[0]).all():
        k=(np.asarray(q.vertices)>b[0]).all(1)&(np.asarray(q.vertices)<b[1]).all(1)
        if k.any():print(f.split('/')[-1][:-4],end=' ')
