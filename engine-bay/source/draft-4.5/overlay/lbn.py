import sys;sys.path[:0]=['work']
import numpy as np,trimesh,glob,os
from ef2 import Fw,Q,H,W
o=W(0.,0,0)
for n in sys.argv[1:]:
  for f in sorted(glob.glob(f'work/n45/{n}.stl')) or sorted(glob.glob(f'project/w/d3/stl/{n}.stl')):
    m=trimesh.load(f);p=(m.vertices-o)@np.c_[Fw,Q,H];print('%-28s'%os.path.basename(f)[:-4],p.min(0).round(1),p.max(0).round(1),'%.1f'%(m.volume/1e3),'new' if 'n45' in f else '')
