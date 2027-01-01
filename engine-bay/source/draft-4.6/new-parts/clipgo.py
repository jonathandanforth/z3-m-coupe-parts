import sys,json,os
os.chdir('project/w/cad3');sys.path[:0]=['project/w/cad3','project/w/cad3/sheets']
import clipset;clipset.P=P=json.load(open('work/clips46.json'))
if os.path.exists('work/boxes.json'):os.remove('work/boxes.json')
import clipfit as C
C.P=P;C.BB.update(C.boxes());[C.BB.pop(k,None) for k in list(C.BB) if k.startswith('cable-holder') or k in('harness-clip',)]
import numpy as np,trimesh
N='project/w/s2/t46/n46/'
from multiprocessing import Pool
def f(k):
    b=C.go(k)
    if not b:return k,None
    w=clipset.one(k,b[2],b[3],True,b[4])[0];v=w.val();import cadquery as cq
    from cadquery import exporters as X
    os.makedirs(N+'step',exist_ok=True);X.export(w,N+f'step/cable-holder-{k:02d}.step')
    for t,d in((.08,''),(.03,'light/')):
        a,b_=v.tessellate(t,.25);m=trimesh.Trimesh([p.toTuple() for p in a],b_);m.merge_vertices(digits_vertex=5);m.export(N+d+f'cable-holder-{k:02d}.stl')
    return k,b,m.is_watertight,m.bounds.round(0).tolist()
if __name__=='__main__':
    with Pool(3) as p:
        for r in p.imap_unordered(f,[1,5,12,15,16,27]):print(r,flush=True)
