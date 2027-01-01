import numpy as np,trimesh
from scipy.spatial import cKDTree
m=trimesh.util.concatenate([trimesh.load('lower.stl'),trimesh.load('arm.stl')]); S,f=trimesh.sample.sample_surface(m,400000,seed=0); N=m.face_normals[f]; T=cKDTree(S)
for n in('old_left','whole_left','wheel'):
    q=np.load(f'/tmp/w/n/loc_{n}.npz'); A,c=q['A'],q['c'].astype(int); y=(c[:,0]-c[:,2]>50)&(c[:,1]-c[:,2]>30); A=A[y&(A[:,1]>2700)&(A[:,1]<2870)&(A[:,0]>625)&(A[:,2]>190)&(A[:,2]<520)]
    d,i=T.query(A); s=((A-S[i])*N[i]).sum(1); k=d<14; ins=(s<-.8)&(d<3); print(n,k.sum(),'touching share',round(ins[k].mean(),3),'median gap',np.median(d[k]).round(1), 'where',np.median(A[ins],0).round() if ins.any() else '')
