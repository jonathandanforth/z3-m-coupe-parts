"""STEP for every changed part: moved parts keep their own faces and only move, the rest from the mesh"""
import sys,os,json,time;sys.path[:0]=['project/w/cad3/sheets','project/w/s3']
import numpy as np,trimesh,cadquery as cq
from multiprocessing import Pool
D='project/w/d3/';N='work/n466/'
def job(n):
    t0=time.time();o=N+f'step/{n}.step';m=trimesh.load(N+f'stl/{n}.stl');old=D+f'stl/{n}.stl'
    if os.path.exists(old) and n not in('engine-block','engine-mount-arm-left','engine-mount-arm-right','engine-mount-heat-shield') and 'harness' not in n and 'washer' not in n:
        a=trimesh.load(old) if n not in('washer-hose',) else m.copy()
        if len(a.faces)==len(m.faces) and abs(a.volume/m.volume-1)<1e-4:
            d=m.triangles-a.triangles;t=d.reshape(-1,3).mean(0)
            if np.abs(d-t).max()<.003:
                s=cq.importers.importStep(D+f'step/{n}.step').translate(tuple(map(float,t)));cq.exporters.export(s,o);v=sum(q.Volume() for q in s.solids().vals());return n,'moved',t.round(2).tolist(),round(v/m.volume,4),all(q.isValid() for q in s.solids().vals())
    from stepm63 import solid,man,unman
    cap=14000 if n.startswith(('front-','rear-inner')) else 9000;k=man(m);r=k
    if k.num_tri()>cap:
        for t in(.01,.02,.03,.05,.08,.12,.16,.2,.3):
            r=k.simplify(t)
            if r.num_tri()<=cap:break
    sol=[solid(unman(d)) for d in r.decompose() if d.volume()>.02];V=sum(g.Volume() for g in sol);ok=all(g.isValid() for g in sol)
    cq.exporters.export(cq.Workplane(obj=sol[0] if len(sol)==1 else cq.Compound.makeCompound(sol)),o);return n,'mesh',r.num_tri(),len(sol),round(V/m.volume,4),ok,os.path.getsize(o)//1000,round(time.time()-t0)
if __name__=='__main__':
    os.makedirs(N+'step',exist_ok=True);L=sys.argv[1:] or json.load(open('work/fit466.json'))
    with Pool(4) as p:
        for r in p.imap_unordered(job,L):print(*r,flush=True)
