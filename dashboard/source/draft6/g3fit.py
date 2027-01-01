"""Fit of the new parts: against the car, and against each other."""
from space import *; import json,itertools
G3=set(json.load(open('g3/parts.json')));  D=load(); D={k:v for k,v in D.items() if not(k.startswith('gap/') and k[4:].rsplit('.',1)[0] in G3) and k not in('gap/heater_pipes.0','gap/heater_pipes.1','gap/evaporator_pipes.0','gap/evaporator_pipes.1')}
for f in glob.glob('engine-bay/stl/blower-*.stl'): m=trimesh.load(f); m.apply_translation([0,0,-10]); D['eng/'+os.path.basename(f)[:-4]]=(mf(m),m.bounds)
N={}
for f in sorted(glob.glob('g3/*.stl')): m=trimesh.load(f); N[os.path.basename(f)[:-4]]=(mf(m),m.bounds)
for n,(x,b) in N.items():
    if x.volume()<=0: print('BAD',n)
    c=clash(x,D,15)+clash(x,{k:v for k,v in N.items() if k>n},8)
    if c: print(n,c)
