import sys; sys.path[:0]=['work/w/build']
from build123d import *; from surfmesh import fmesh
import shutil,os
for n in sys.argv[1:]:
    os.system(f'python work/w/build/sharestep.py {n}.step s_{n}.step'); s=import_step(f's_{n}.step').solids(); m=fmesh(s[0] if len(s)==1 else Compound(children=s),.05,.25); m.export(f'work/w/c13/new/{n}.stl'); shutil.copy(f's_{n}.step',f'work/w/c13/new/{n}.step'); print(n,[q.is_valid for q in s],m.is_watertight,len(m.faces),m.bounds.round(1).tolist(),round(m.volume/1e3,1))
