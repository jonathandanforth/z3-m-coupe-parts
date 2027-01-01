import sys;sys.path.insert(0,'work')
from vq import *
import trimesh,rcam
# cvv.py names out  : views R and T with new parts
def scene(names,fine=True,extra=(),drop=()):
    rcam.D='project/w/d3/light/';L=[];S=set()
    for m,c,n in rcam.table():
        if n in drop:continue
        if n in names:m=pv.wrap(trimesh.load('work/n45/'+('fine/' if fine and os.path.exists('work/n45/fine/'+n+'.stl') else '')+n+'.stl'));S.add(n)
        L.append((m,c,n))
    for n,c in extra:L.append((pv.wrap(trimesh.load('work/n45/'+n+'.stl')),c,n))
    return meshes(L)
R=('project/w/s2/camr2p.npy','work/web/ru.png');T=('work/camtdv.npy','work/web/tdv.png')
