import sys;sys.path[:0]=['project/w/cad3/sheets','work']
import numpy as np,trimesh
from sdfkit import *
from pan5 import tocar
import os
f='work/tens_old.stl'
if not os.path.exists(f):import shutil;shutil.copyfile('work/lo_timing-chain-tensioner.stl',f)
m=trimesh.load(f);d0=np.array((0,.985,.172));d0/=np.linalg.norm(d0);p0=np.array((230.6,-78,141.7));d=np.array((0,.98,.2));d/=np.linalg.norm(d);p=np.array((231.,-93,136.));T=trimesh.geometry.align_vectors(d0,d)[:3,:3]
v=(m.vertices-p0)@T.T;a=v@d;r=v-a[:,None]*d;a=a+((p0-p)@d);a=np.where(a<9.5,a-16.6,a);m.vertices=p+a[:,None]*d+r;print(m.is_watertight,m.bounds.round(1).tolist());m.export('work/lo_timing-chain-tensioner.stl');save(tocar(m),'timing-chain-tensioner',9000,fine=20000)
