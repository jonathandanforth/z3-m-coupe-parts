"""fourth step: 0.25 mm of room between the foot of the handle and the pocket in the armrest, cut with the panel itself"""
import sys,time; sys.path.insert(0,'work/w/build')
from build123d import *; from surfmesh import fmesh
val=lambda s:s.is_valid if isinstance(s.is_valid,bool) else s.is_valid(); t=time.time(); T=lambda:round(time.time()-t)
h=import_step('work/w/c13/new/door_grab_handle.step').solids()[0]; p=import_step('work/w/c13/all/door_panel_main.step').solids()[0]
V=lambda s:round(fmesh(s,.08,.3).volume)
b=p&(Pos(645,1378,578)*Box(80,90,60)); print('piece mesh volume',V(b),'handle',V(h),T(),flush=True)
c=h&b; print('common',[V(s) for s in c.solids()],T(),flush=True)
for dz,dx in((.2,0),(.25,.1)):
    k=Pos(dx,0,dz)*b; q=h-k; S=sorted(q.solids(),key=lambda s:-V(s)); print('moved',dz,val(q),[V(s) for s in S],len(S[0].faces()),T(),flush=True)
    if val(q) and V(h)-V(S[0])>900: export_step(S[0],'work/w/c13/new/door_grab_handle.step'); print('saved'); break
