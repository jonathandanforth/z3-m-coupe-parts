"""Order for draft 13.1: shiftfam13, console13, trim13, gauge13, bracket13, bolster13 (then marks), hardware13, stalks13 and lock13 (used by column13), contact13, column13, stalkroot13, covfit13, plugs13, faces13, finish13, shellfix13, floors13, mats13 (both use bspl).
Last touches of draft 13.1, run after the drawing scripts: closed hollows in the two steel brackets filled, stray flat triangles taken out of the meshes.
python3 finish13.py brackets|meshes"""
import sys,numpy as np,trimesh
from build123d import *
from surfmesh import fmesh
O='work/w/c13/out/'
def clean(m):
    m.merge_vertices(); m.update_faces(m.nondegenerate_faces(height=1e-7)); m.update_faces(m.unique_faces()); m.remove_unreferenced_vertices()
    L=[p for p in m.split(only_watertight=False) if len(p.faces)>3]; return trimesh.util.concatenate(L) if len(L)>1 else L[0]
if sys.argv[1]=='brackets':
    for n in sys.argv[2:] or ('bracket_driver','bracket_passenger'):
        s=import_step(O+n+'.step').solids()[0]; q=max(s.shells(),key=lambda q:q.bounding_box().diagonal).bounding_box(); r=s
        for sh in s.shells():
            b=sh.bounding_box()
            if abs(b.diagonal-q.diagonal)<1: continue
            B=Pos(*b.center())*Box(*(b.size+Vector(1,1,1))); lim=B.bounding_box()
            for p in (B-s).solids():
                c=p.bounding_box()
                if all(getattr(c.min,k)>getattr(lim.min,k)+.05 and getattr(c.max,k)<getattr(lim.max,k)-.05 for k in 'XYZ'): r=max((r+p).solids(),key=lambda u:u.volume); print('  hollow',round(p.volume,1))
        print(n,round(s.volume),'->',round(r.volume),r.is_valid,len(r.shells())); export_step(r,O+n+'.step'); m=clean(fmesh(r,.05,.2)); m.export(O+n+'.stl'); print('  closed',trimesh.load(O+n+'.stl').is_watertight)
else:
    for n in sys.argv[2:]:
        m=trimesh.load(O+n+'.stl'); v=m.volume; c=clean(m); c.export(O+n+'.stl'); q=trimesh.load(O+n+'.stl'); print(n,round(v),round(q.volume),'closed',q.is_watertight)
