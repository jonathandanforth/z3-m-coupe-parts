import sys; sys.path.insert(0,'work/w')
from lib import *; import lib
lib.OUTDIR='work/w/t4/step'; n=sys.argv[1]; k=M(trimesh.load(f'work/w/t4/full/{n}.stl'))
for e in (.01,.02,.03,.05,.08,.12):
    m=T(k.simplify(e))
    if len(m.faces)<14000: break
P=m.split(only_watertight=False); m=max(P,key=lambda q:q.volume); print(n,e,len(m.faces)); lib.facet_step(m,n)
