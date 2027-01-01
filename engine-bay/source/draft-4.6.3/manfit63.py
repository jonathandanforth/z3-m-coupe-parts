"""4.6.3: feet of the intake manifold keep 0.5 mm clear of the ceiling of the head's recess and of the boss of the heater outlet. Local axes"""
import sys;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','work']
import numpy as np,trimesh,manifold3d as M
import intake463 as I_
from sdfkit import man
from dec63 import good,closed
d=np.asarray(I_.DIR,float);d/=np.linalg.norm(d);o=np.asarray(I_.pt(0,0,0.),float)
H=man(trimesh.load('work/p463/head_full.stl')).trim_by_plane(tuple(d),float(d@o)+.25)                 # only what stands out of the flange
H=H^M.Manifold.cube((600,80,90)).translate((-400,65,250));up=np.cross(d,(1,0,0));up*=np.sign(up[2])
T=M.Manifold.batch_boolean([H.translate(tuple(a)) for a in(np.zeros(3),-.55*up,.55*up,np.array((.5,0,0)),np.array((-.5,0,0)))],M.OpType.Add)
k=man(trimesh.load('work/p463/im_full.stl'));v=k.volume();k=k-T;k=max(k.decompose(),key=lambda x:x.volume());print('taken',round(v-k.volume()));t=closed(k)
for d_,c in(('stl',19400),('light',79000)):q=good(t,c);q.export('work/p463/%s/intake-manifold.stl'%d_);print(d_,len(q.faces),q.is_watertight,round(q.volume/1e3,1))
