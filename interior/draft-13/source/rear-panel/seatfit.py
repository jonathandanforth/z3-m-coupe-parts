"""both seats against carpets, step and fuel pump cover: the right seat is the left one mirrored"""
import trimesh,numpy as np,sys
A='work/w/c13/all/'; N='work/w/c13/new/'; import os
L=lambda n:trimesh.load((N if os.path.exists(N+n+'.stl') else A)+n+'.stl'); X=trimesh.transformations.reflection_matrix([0,0,0],[1,0,0])
S=['seat_backrest','seat_rear_panel']; T=['tunnel_carpet','floor_carpet','floor_carpet_right','fuel_pump_cover','fuel_pump_lead','console_shell','trim_storage_box','trim_partition_side_front','bulkhead_carpet_center']
for s in S:
    a=L(s)
    for side in('left','right'):
        m=a.copy(); 
        if side=='right': m.apply_transform(X); m.invert() if m.volume<0 else None
        for t in T:
            b=L(t)
            if (m.bounds[0]>b.bounds[1]).any() or (m.bounds[1]<b.bounds[0]).any(): continue
            try: i=trimesh.boolean.intersection([m,b],engine='manifold')
            except Exception as e: print(s,side,t,'?',str(e)[:60]); continue
            if i.is_empty or i.volume<5: continue
            p=sorted(i.split(only_watertight=False),key=lambda q:-abs(q.volume))[0]; print(s,side,t,round(i.volume),'deepest piece',p.bounds.round(0).tolist(),'thin size',round(3*abs(i.volume)/max(i.area,1e-6),2))
