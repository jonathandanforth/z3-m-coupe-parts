import sys,shutil,os; sys.path.insert(0,'work/w/build')
from build123d import *; from surfmesh import fmesh
O='work/w/c13/out/'; B='work/w/c13/out130/'; n='steering_column_cover_lower'
s=import_step(B+n+'.step').solids()[0]; v=s.volume; J=[('steering_column_cover_upper',0),('ignition_lock',.6),('ignition_switch',.6),('ignition_ring_antenna',.6),('cruise_control_stalk',1.2)]
for k,c in J:
    for q in import_step(O+k+'.step' if os.path.exists(O+k+'.step') else 'work/w/c13/all/'+k+'.step').solids():
        for d in([(0,0,0)]+[(a*c,b*c,e*c) for a,b,e in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1),(.7,0,.7),(-.7,0,-.7),(.7,0,-.7),(-.7,0,.7))] if c else [(0,0,0)]):
            m=q.moved(Location(d)); a,b=m.bounding_box(),s.bounding_box()
            if any(getattr(a.min,x)>getattr(b.max,x) or getattr(b.min,x)>getattr(a.max,x) for x in'XYZ'): continue
            r=s-m; L=sorted(r.solids(),key=lambda u:-u.volume); s=L[0] if L and L[0].is_valid else s
    print(k,round(v-s.volume),s.is_valid,flush=True)
export_step(s,O+n+'.step'); f=fmesh(s,.06,.2); f.export(O+n+'.stl'); print('closed',f.is_watertight)
