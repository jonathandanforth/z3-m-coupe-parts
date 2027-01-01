import sys;sys.path[:0]=['project/w/cad3/sheets','work']
import numpy as np,trimesh
from ef2 import W,Fw,Q,H
from pan5 import tocar
m=trimesh.load('project/w/d3/stl/heater-hose-clamps.stl');bs=m.split();lo=lambda m:(m.vertices-W(0.,0,0))@np.c_[Fw,Q,H]
N=np.array((0,.985,.17));N/=np.linalg.norm(N);C=np.array((-361.2-19.5,38,262.))+N*31.
a=np.array((.96,0,-.27));a=np.array((a@Fw,a@Q,a@H));a/=np.linalg.norm(a);R=trimesh.geometry.align_vectors(a,N)[:3,:3]
sel=[b for b in bs if lo(b)[:,1].min()<152 and lo(b)[:,2].min()>270];c0=lo(max(sel,key=lambda b:len(b.faces)));c0=c0.mean(0)
# centre of the ring from the inner faces: the hose line at that place
h=np.array([(-12,400.6,626),(-30,400.4,631)],float);h=np.array([(p-W(0.,0,0))@np.c_[Fw,Q,H] for p in h]);d=h[1]-h[0];d/=np.linalg.norm(d);c0=h[0]+d*((c0-h[0])@d)
out=[b for b in bs if not any(b is s for s in sel)]
for b in sel:
    v=(lo(b)-c0);ax=(v@a)[:,None]*a;v=ax+(v-ax)*1.235;b=b.copy();b.vertices=v@R.T+C;out.append(tocar(b))
t=trimesh.util.concatenate(out);print(len(sel),len(out),len(t.faces),t.is_watertight);t.export('work/n45/heater-hose-clamps.stl');t.export('work/n45/fine/heater-hose-clamps.stl')
