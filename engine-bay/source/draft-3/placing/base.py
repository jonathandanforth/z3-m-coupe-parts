import numpy as np,trimesh
from hit import *
from scipy.spatial.transform import Rotation as Ro
h=H('car3.npz')
L={'strut-nut-1':(490,-3),'strut-nut-2':(539,87),'strut-nut-3':(436,83),'oil-filter-cap':(59,-168),'fender-knob':(664,-192),'panel-plug-1':(261,-497),'headlight-knob':(135,-493),'panel-bushing':(260,-532),'oil-filler-cap':(-150,-22),'fuse-box-label':(594,382),'diagnostic-cap':(-416,176),'panel-bolt':(669,-245),'harness-tie':(612,-140)}
A=[];B=[]
for n,(x,y) in L.items():
    b=trimesh.load(f'../cad/car/{n}.stl').bounds;c=b.mean(0);c[2]=b[1,2]
    z=np.nanmax([h.z(x+dx,y+dy) for dx in(-6,0,6) for dy in(-6,0,6)]);A.append(c);B.append([x,y,z]);
A=np.array(A);B=np.array(B)
R,rs=None,None
w=np.ones(len(A))
for _ in range(10):
    ca=(A*w[:,None]).sum(0)/w.sum();cb=(B*w[:,None]).sum(0)/w.sum();R=Ro.align_vectors(B-cb,A-ca,weights=w)[0];M=R.as_matrix();t=cb-M@ca;e=B-(A@M.T+t);w=1/(1+(np.linalg.norm(e,axis=1)/8)**2)
for n,ee,b in zip(L,e,B):print(f'{n:18s}',ee.round(1),b.round())
print('rot',np.degrees(R.as_rotvec()).round(2),'t',t.round(1));np.savez('base.npz',R=M,t=t)
