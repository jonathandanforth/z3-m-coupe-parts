import sys;sys.path.insert(0,'work')
import trimesh,glob,os
from ef2 import *
D='project/w/d3/stl/'
for n in sys.argv[1:]:
    for f in sorted(glob.glob(D+n+'.stl')):
        m=trimesh.load(f);L=loc(m.vertices);print('%-30s'%os.path.basename(f)[:-4],L.min(0).round(1),L.max(0).round(1),len(m.faces),round(m.volume/1e3,1))
