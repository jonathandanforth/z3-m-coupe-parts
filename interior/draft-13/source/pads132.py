import sys; sys.path.insert(0,'work/w/build')
import switch13 as S
from switch13 import *
D='work/w/c13/new/'; A=[]
for u,k in zip(S.U5,S.K): A+=[at(u)*q for q in S.switch(k)['pad']]
c=Compound(A); export_step(c,D+'switch_pads.step'); fmesh(c,.04,.2).export(D+'switch_pads.stl')
import trimesh; r=import_step(D+'switch_pads.step') if 'import_step' in globals() else __import__('build123d').import_step(D+'switch_pads.step'); m=trimesh.load(D+'switch_pads.stl'); print('pads',len(A),[q.is_valid for q in r.solids()],round(r.volume),m.is_watertight,round(m.volume))
