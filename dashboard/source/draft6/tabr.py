src=open('tabq.py').read().split("def bb")[0]; exec(src)
from OCP.BRepMesh import BRepMesh_IncrementalMesh; from OCP.StlAPI import StlAPI_Writer
import re
L=[l for l in open('final.py').read().split('\n') if l.startswith("trim('center_vent'")][0]; m=re.search(r"trim\('cover_brackets'.*?\)",L).group(0); exec(m)
for k in(2,6):
    s=S['cover_brackets'][k]; BRepMesh_IncrementalMesh(s,.2,False,.2,True); StlAPI_Writer().Write(s,f'work/br{k}.stl')
from t3 import *; A=[]
for n in('driver_cover','passenger_cover','window_outlet_left','window_outlet_right','side_vent_left','side_vent_right'): s=trimesh.load(f'out/{n}.0.stl'); A.append(actor(s.vertices,s.faces,'5a5e64'))
for k in(2,6): s=trimesh.load(f'work/br{k}.stl'); A.append(actor(s.vertices,s.faces,'ff2222'))
cv2.imwrite('work/ph/tabr.png',np.hstack([shot(A,((610,1350,1000),(605,930,800)),(800,600),fov=18),shot(A,((-610,1350,1000),(-590,930,800)),(800,600),fov=18)])[...,::-1])
