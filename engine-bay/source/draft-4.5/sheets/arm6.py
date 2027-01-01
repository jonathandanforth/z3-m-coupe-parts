import sys,os,shutil;sys.path[:0]=['project/w/cad3/sheets','work']
import numpy as np,trimesh
from ef2 import W,Fw,Q,H
from pan5 import tocar
D=np.array((0,2.5,-4.))
os.makedirs('work/arm0',exist_ok=True)
for n in 'cam-adjuster-solenoid cam-adjuster-bolts cam-adjuster-line cam-adjuster-line-bolt cam-adjuster-line-rings cam-adjuster-cable lifting-eye lifting-eye-bolt'.split():
    b=f'work/arm0/{n}.stl'
    if not os.path.exists(b):g=f'work/n45/{n}.stl';shutil.copyfile(g if os.path.exists(g) else f'project/w/d3/stl/{n}.stl',b)
    m=trimesh.load(b);v=(m.vertices-W(0.,0,0))@np.c_[Fw,Q,H]
    w=np.clip((v[:,0]-170)/80,0,1)[:,None] if n=='cam-adjuster-line' else np.clip((300-0*v[:,0])/300,0,1)[:,None]
    if n=='cam-adjuster-cable':w=np.clip((v[:,0]-150)/60,0,1)[:,None]
    m.vertices=v+w*D;m.export(f'work/lo_{n}.stl');t=tocar(m);t.export(f'work/n45/{n}.stl');t.export(f'work/n45/fine/{n}.stl');print(n,len(m.split()),m.bounds.round(0).tolist())
b='work/arm0/arm_old.stl'
if not os.path.exists(b):shutil.copyfile('work/arm_old.stl',b)
m=trimesh.load(b);m.vertices=m.vertices+D;m.export('work/arm_old.stl')
