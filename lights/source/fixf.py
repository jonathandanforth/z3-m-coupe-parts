import cadquery as cq,trimesh,numpy as np
from lib import M,T
for n in ('high','low'):
    w=cq.importers.importStep(f'out/headlight_bulb_{n}_filament.step'); best=None
    for tol,ang in ((.01,.25),(.02,.35),(.03,.5)):
        U=None
        try:
            for s in w.solids().vals():
                v,f=s.tessellate(tol,ang); m=trimesh.Trimesh([p.toTuple() for p in v],f); m.merge_vertices(digits_vertex=4); m.update_faces(m.nondegenerate_faces()); 
                k=M(m); U=k if U is None else U+k
        except Exception as e: print(n,tol,e); continue
        a=T(U.simplify(.003)); ok=[]
        for side,sx in (('left',1),('right',-1)):
            q=trimesh.Trimesh(a.vertices*[sx,1,1],a.faces[:,::sx],process=False); p=f'work/w/fx_{n}_{side}.stl'; q.export(p); r=trimesh.load(p); ok.append(r.is_watertight and r.volume>0)
        print(n,tol,ok,len(a.faces),round(a.volume,2), a.bounds.round(1).tolist())
        if all(ok):
            import shutil
            for side in('left','right'): shutil.copy(f'work/w/fx_{n}_{side}.stl',f'hand/car/headlight_bulb_{n}_filament_{side}.stl')
            shutil.copy(f'work/w/fx_{n}_left.stl',f'out/headlight_bulb_{n}_filament.stl'); break
