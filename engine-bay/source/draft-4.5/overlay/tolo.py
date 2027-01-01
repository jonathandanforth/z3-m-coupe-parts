"""tolo.py names: part in engine coordinates as work/lo_<name>.stl"""
import sys,os,trimesh,numpy as np;sys.path[:0]=['work']
from ef2 import Fw,Q,H,W
for n in sys.argv[1:]:
    f=f'work/n45/fine/{n}.stl';f=f if os.path.exists(f) else f'work/n45/{n}.stl';f=f if os.path.exists(f) else f'project/w/d3/stl/{n}.stl';m=trimesh.load(f);m.vertices=(m.vertices-W(0.,0,0))@np.c_[Fw,Q,H];m.invert() if m.volume<0 else None;m.export(f'work/lo_{n}.stl')
