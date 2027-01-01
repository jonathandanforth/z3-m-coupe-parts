import trimesh,numpy as np,sys
m=trimesh.load('out/center_vent.0.stl'); print(m.bounds)
for z in np.arange(m.bounds[0,2],m.bounds[1,2],4):pass
s=m.section([1,0,0],[30,0,0]); p=s.vertices; print(p[np.argsort(p[:,2])][:40].round(1)[:,1:])
