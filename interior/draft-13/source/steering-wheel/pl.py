import sys; sys.path[:0]=['work/w/build','work/w/b1311']
from col1311 import *; import glob,shutil
N_=[n for n in sys.argv[1:]]
for n in N_:
    f='wax/'+n+'.step'
    if os.path.getsize(f)>1e6: os.system(f'python work/w/build/sharestep.py {f} wax/s_{n}.step > /dev/null'); f='wax/s_'+n+'.step'
    s=import_step(f).solids(); s=[WL()*q for q in s]; c=Compound(children=s) if len(s)>1 else s[0]; export_step(c,f'new/p_{n}.step'); os.system(f'python work/w/build/sharestep.py new/p_{n}.step new/{n}.step > /dev/null; rm new/p_{n}.step')
    import trimesh,numpy as np
    m=trimesh.load('wax/'+n+'.stl'); m.apply_transform(np.load('WL.npy')); q=m.copy(); q.merge_vertices(digits_vertex=5); m=q if q.is_watertight else m; m.export('new/'+n+'.stl'); s=import_step('new/'+n+'.step').solids(); print(n,len(s),all(val(x) for x in s),m.is_watertight,round(m.volume/1e3,2),m.bounds.round(1).tolist(),os.path.getsize('new/'+n+'.step')//1000,'kB',flush=True)
