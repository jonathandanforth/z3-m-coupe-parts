"""second step of plate134.py: the stretch of the door card, and the file with the five brackets"""
import sys,os,faulthandler; faulthandler.enable(); sys.path.insert(0,'work/w/build')
from build123d import *; import doorstretch; from surfmesh import fmesh
T='work/w/c13/tmpnew/'; val=lambda s:s.is_valid if isinstance(s.is_valid,bool) else s.is_valid()
P=import_step(T+'plate_car.step').solids(); K=import_step(T+'marks_car.step').solids(); print(len(P),len(K),[val(q) for q in P],P[0].bounding_box(),flush=True)
def go(how):
    from nanocct.BRepBuilderAPI import BRepBuilderAPI_NurbsConvert,BRepBuilderAPI_GTransform
    if how==0: return [q.transform_geometry(doorstretch.M) for q in P]
    if how==1: return [Solid(BRepBuilderAPI_NurbsConvert(q.wrapped,True).Shape()).transform_geometry(doorstretch.M) for q in P]
for how in(0,1):
    p=os.fork()
    if p==0:
        S=go(how); print('way',how,[val(q) for q in S],flush=True); export_step(S[0],T+f'plate_st{how}.step'); os._exit(0)
    r=os.waitpid(p,0)[1]; print('way',how,'status',r,flush=True)
    if r==0: break
S=import_step(T+f'plate_st{how}.step').solids()+[q.transform_geometry(doorstretch.M) for q in K]
old=import_step('work/w/c13/all/door_clip_brackets.step').solids(); i=max(range(len(old)),key=lambda j:len(old[j].faces())); C=Compound(children=[o for j,o in enumerate(old) if j!=i]+S)
print('written',export_step(C,'work/w/c13/new/door_clip_brackets.step')); r=import_step('work/w/c13/new/door_clip_brackets.step'); print(len(r.solids()),all(val(q) for q in r.solids()),len(S[0].faces()),r.bounding_box())
