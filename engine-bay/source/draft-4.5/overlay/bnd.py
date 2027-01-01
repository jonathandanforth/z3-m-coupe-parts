import sys,os,trimesh;sys.path[:0]=['work']
from ef2 import loc
for n in sys.argv[1:]:
    for f in(f'work/n45/{n}.stl',f'project/w/d3/stl/{n}.stl'):
        if os.path.exists(f):
            m=trimesh.load(f);v=loc(m.vertices);print(n,f[:8],'loc',v.min(0).round(0).tolist(),v.max(0).round(0).tolist(),'car',m.bounds.round(0).tolist());break
