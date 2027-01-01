from view import *;import trimesh,glob
def A(n): return [actor(m.vertices,m.faces,'5a5d63') for m in (trimesh.load(f) for f in glob.glob(f'vt/{n}*.stl'))]
def s(n,c,d,f): 
    a=A(n); return shot(a,((c[0]+d[0],c[1]+d[1],c[2]+d[2]),c),(900,620),fov=f)
V=[s('center_vent',(0,1070,779),(-60,420,150),30)]
import numpy as np
for n in('side_vent_left','light_switch','side_vent_right'):
    c=trimesh.util.concatenate([trimesh.load(f) for f in glob.glob(f'vt/{n}*.stl')]).bounds.mean(0); V.append(s(n,tuple(c),((140 if 'right' not in n else -140),300,20),24))
cv2.imwrite('vt.png',np.vstack([np.hstack(V[:2]),np.hstack(V[2:])])[...,::-1])
