from build123d import *
import trimesh,os
os.makedirs('k6',exist_ok=True)
for nm,cs in(('driver_cover',['left','center']),('passenger_cover',['right','center']),('cover_flange',['left','right','center']),('body',['center'])):
    s=import_brep(f'w6/dash_{nm}.brep').solids(); o=[]
    for q in s:
        v=q.volume; r=q
        for c in cs:
            for k in import_brep(f'v6/cut_{c}.brep').solids():
                t=r-k; r=sorted(t.solids(),key=lambda x:-x.volume)[0] if t.solids() else r
        o.append(r); print(nm,round(v/1e3,1),'->',round(r.volume/1e3,1),r.is_valid(),flush=True)
    n={'body':'dash_body'}.get(nm,nm); C=Compound(o); export_brep(C,f'k6/{n}.brep'); export_stl(C,f'n6/{n}.stl',tolerance=.1,angular_tolerance=.25); print(trimesh.load(f'n6/{n}.stl').is_watertight)
