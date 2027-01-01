import sys,os,glob; from lib import *
for f in glob.glob('work/w/imp/*.stl'):
    if os.path.getsize(f)<1500000: continue
    e=.004 if any(k in f for k in('cover.','lens')) else .01; m=trimesh.load(f); q=T(M(m).simplify(e)); print(os.path.basename(f),len(m.faces),len(q.faces),q.is_watertight,round(q.volume/m.volume,5)); q.export(f)
