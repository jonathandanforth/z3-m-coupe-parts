import sys,trimesh,numpy as np
from lib import *
n,tol=sys.argv[1],float(sys.argv[2]); m=trimesh.load(f'{OUTDIR}/{n}.stl'); k=M(m).simplify(tol); q=max(T(k).split(only_watertight=False),key=lambda p:p.volume); print(n,len(m.faces),len(q.faces),m.volume,q.volume); facet_step(q,n)
