"""Draft 13.7: the new front part of the door panel joined to the rest of the panel as filed in 13.3 (with the seat of the pull handle)."""
import sys,time; sys.path[1:1]=['work/w/build']
from build123d import *; import doorstretch as S; from build123d.topology.shape_core import SkipClean; SkipClean.clean=False
t=time.time(); T=lambda:round(time.time()-t)
ys=1820+1.0147*(1300-1820)
f=import_step('work/w/b137/raw/main_front.step').solids()[0].transform_geometry(S.M); print('front',f.is_valid,round(f.volume/1e3,1),f.bounding_box().max.Y-ys,T(),flush=True)
o=import_step('work/w/c13/out136/door_panel_main.step').solids()[0]; print('old',o.is_valid,len(o.faces()),T(),flush=True)
r=o-Pos(650,ys-400,550)*Box(300,800,800); L=r.solids(); r=max(L,key=lambda q:q.volume); print('rear',r.is_valid,len(L),round(r.volume/1e3,1),T(),flush=True)
export_step(r,'work/w/b137/raw/main_rear.step')
A=lambda s:[(round(q.area,1),q.is_valid) for q in s.faces() if abs(q.center().Y-ys)<.01 and abs(abs(q.normal_at(q.center()).Y)-1)<1e-3]
print('cut faces',A(f),A(r),T(),flush=True)
m=f+r; L=m.solids(); print('joined',[(q.is_valid,round(q.volume/1e3,1)) for q in L],T(),flush=True)
m=max(L,key=lambda q:q.volume); m.label='door_panel_main'; export_step(m,'work/w/b137/raw/main_joined.step')
