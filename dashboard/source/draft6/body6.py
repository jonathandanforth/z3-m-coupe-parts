from build123d import *
import trimesh
s=import_brep('w6/dash_body.brep').solids(); o=[]
for q in s:
    r=q
    for k in import_brep('v6/cut_center.brep').solids():
        t=r-k; L=t.solids(); r=max(L,key=lambda x:x.volume) if L else r
    print('OUT',round(q.volume/1e3,1),round(r.volume/1e3,1),r.is_valid()); o.append(r)
export_step(Compound(o),'work/body.step')
