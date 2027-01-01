import sys,trimesh
from lib import facet_step
n=sys.argv[1]; m=trimesh.load(f'work/w/out/{n}.stl'); print(n,m.is_watertight,len(m.faces)); facet_step(m,n)
