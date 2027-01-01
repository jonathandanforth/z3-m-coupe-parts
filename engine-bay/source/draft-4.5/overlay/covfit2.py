import sys;sys.path.insert(0,'project/w/cad3')
from ray import *
import numpy as np, p3_v as W
# frame of the covers as they stand in 4.4 : fitted from raw to final
raw=[np.array(p) for p in(( -54.0,-50.4,779.0),(-54.0,311.3,759.5),(-233.9,-50.7,732.8),(-233.9,310.6,713.3))];
fin=trimesh=None
import trimesh
f=lambda n:[q.bounds.mean(0) for q in sorted(trimesh.load(f'project/w/d3/stl/{n}.stl').split(only_watertight=False),key=lambda q:-q.area)[:2]]
d=np.radians(4-2.2677);R=np.array([[1,0,0],[0,np.cos(d),-np.sin(d)],[0,np.sin(d),np.cos(d)]])
tf0=lambda p:(np.asarray(p,float)-(0,75,690))@R.T+(0,75,690)
# exact shift from the left cover's bounds
pts=np.array([W.P2(a,v,w) for a in(-519,9.7) for v,w in W.LOUT]);q=tf0(pts);b=trimesh.load('project/w/d3/stl/engine-cover-left.stl').bounds;print('check',q.min(0).round(1),q.max(0).round(1),b.round(1).tolist())
