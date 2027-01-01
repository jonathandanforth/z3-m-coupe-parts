from t3 import *; import numpy as np
A=[]
for n,m in list(man.items()):
    for i in range(m['n']): s=trimesh.load(f'fin/{n}.{i}.stl'); A.append(actor(s.vertices,s.faces,{'232528':'54585e','1b1c1f':'3a3d42','26282b':'5a5e64'}.get(m['col'],m['col']),op=.12 if n=='cluster_lens' else 1))
S=(1200,560); v=[shot(A,((1100,2350,1500),(20,900,770)),S,fov=30),shot(A,((-1100,2350,1500),(-20,900,770)),S,fov=30),shot(A,((0,2600,1000),(0,900,780)),S,fov=30),shot(A,((0,880,3100),(0,880,700),(0,-1,0)),S,fov=32)]
cv2.imwrite('dashboard/preview.png',np.vstack([np.hstack(v[:2]),np.hstack(v[2:])])[...,::-1])
