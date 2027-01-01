"""flat-faced STEP of every headlight part that has none, thinned to at most about 9000 faces"""
from lib import *
import glob
n=sys.argv[1]; m=trimesh.load(f'{OUTDIR}/{n}.stl'); k=M(m)
for e in (.0,.003,.006,.01,.015,.025,.04,.06,.09,.13):
    q=T(k.simplify(e)) if e else m
    if len(q.faces)<=9000: break
q=max(q.split(only_watertight=False),key=lambda p:abs(p.volume)); print(n,'tol',e,len(m.faces),len(q.faces),round(q.volume/m.volume,4),flush=True); facet_step(q,n)
