import ms
from ms import *
def zs(f):
    m=trimesh.load(f);w=np.asarray(m.vertices).copy();w[:,2]+=.0396*(w[:,1]-75);return trimesh.Trimesh(w,m.faces,process=False)
ms.S=zs('project/w/d3/stl/intake-manifold.stl');ms.m=zs('work/n45/fine/intake-manifold.stl')
go('work/web/ms4.png',1,[-94,-45,-3,88,133,179,270,360],((-80,240),(600,770)),4,(9,5.4))
