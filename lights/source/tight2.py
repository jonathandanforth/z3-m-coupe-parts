# which meshes are open after reload, and by how much
import trimesh,glob,sys
import concurrent.futures as c
def f(p):
    m=trimesh.load(p); 
    if m.is_watertight and m.volume>0: return
    e=m.edges_sorted; import numpy as np
    u,n=np.unique(e,axis=0,return_counts=True); return p[9:],len(m.faces),int((n!=2).sum()),round(float(m.volume),2)
with c.ProcessPoolExecutor(4) as x:
    r=[a for a in x.map(f,sorted(glob.glob('hand/car/*.stl'))) if a]
print(len(glob.glob('hand/car/*.stl')),'checked; open:',*r,sep='\n')
