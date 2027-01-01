import numpy as np,trimesh,sys
from scipy.spatial import cKDTree as K
m=trimesh.load(sys.argv[1]);P,fi=trimesh.sample.sample_surface(m,900000,seed=1);n=m.face_normals[fi];k=K(P)
T=np.load('T.npz')
for nm,Q in (('scan2 back',T['Tb']),('scan1',T['Ta']),('scan3 front',np.load('Tc.npy'))):
  c=Q.mean(1);N=np.cross(Q[:,1]-Q[:,0],Q[:,2]-Q[:,0]);A=np.linalg.norm(N,axis=1);N/=A[:,None]+1e-12
  if 'back' in nm: g=N[:,2]>.05
  elif 'front' in nm: g=(N[:,2]<-.05)&(c[:,0]<45)&(c[:,2]<18)
  else: g=np.ones(len(c),bool)
  d,i=k.query(c[g]);s=((c[g]-P[i])*n[i]).sum(1);w=A[g]/A[g].sum();o=np.argsort(d);cw=np.cumsum(w[o])
  print(nm,'mm at 50/80/90/95%:',[round(float(d[o][np.searchsorted(cw,p)]),2) for p in (.5,.8,.9,.95)],'mean signed',round(float((s*w).sum()),2))
