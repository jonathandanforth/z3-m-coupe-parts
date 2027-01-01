import trimesh,shutil,numpy as np
for n in('heater-hose-clamps','intake-manifold','valve-cover'):
    for d in('stl','light'):
        f='work/n463/%s/%s.stl'%(d,n);t=trimesh.load(f);p=list(t.split(only_watertight=False));k=[q for q in p if q.volume>0]
        k=[q for q in k if q.volume>0];assert all(q.volume>-50 for q in p if q.volume<0),[q.volume for q in p]
        o=trimesh.util.concatenate(k);o.export(f);t2=trimesh.load(f);print(d,n,len(p),len(k),t2.is_watertight,len(t2.faces),round(t2.volume-t.volume,2),[round(q.volume/1000,1) for q in t2.split(only_watertight=False)][:12])
