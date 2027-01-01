# floor opening of 0.9.1 against the printed 0.8 brace, in switch axes
import trimesh,numpy as np
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
O='switch-trim/old/draft-0.8/stl/brace_right.stl'
def sec(m,z):
    s=m.section(plane_origin=[0,0,z],plane_normal=[0,0,1]);p=s.to_2D(to_2D=trimesh.transformations.translation_matrix([0,0,-z]))[0];return unary_union(p.polygons_full)
a=trimesh.load(O);b=trimesh.load('x/v_brace_torn.stl');print('0.8',a.bounds.round(2).tolist());print('0.9.1',b.bounds.round(2).tolist())
def win(m,z):
    s=sec(m,z);w=box(-11.1,-17,9.7,17).difference(s);g=[q for q in getattr(w,'geoms',[w]) if q.area>20];return max(g,key=lambda q:q.area)
for m,n in((a,'0.8'),(b,'0.9.1')):
    fl=[z for z in np.arange(m.bounds[0][2]+.3,m.bounds[0][2]+14,.5)]
    for z in fl[::3]:
        w=win(m,z);print(n,'z %.1f'%z,'area %.0f'%w.area,np.round(w.bounds,2))
za=a.bounds[0][2];zb=b.bounds[0][2]
for d in(.5,3,6,9):
    A=win(a,za+d);B=win(b,zb+d);print('depth',d,'lost %.1f mm2'%A.difference(B.buffer(.02)).area,'gained %.1f'%B.difference(A).area)
    if d==6: print(np.round(A.exterior.coords,1).tolist());print(np.round(B.exterior.coords,1).tolist())
