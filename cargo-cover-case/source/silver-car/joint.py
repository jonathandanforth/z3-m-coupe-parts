import numpy as np, sv, re
from sv import *
from sv2 import Q
Q=[q for q in Q if not q[0].startswith('cap')]
src=open('blk.py').read();i=src.index('pts=[');j=src.index('X=[a')
exec(src[i:j]); panel=pts[:12]; case=pts[12:]
import cv2
im=cv2.imread('trim-parts/compare/draft-4/luggage-cover-before-and-now.png');h,w=552,im.shape[1]
B=[(a,(b[0],b[1]-552)) for a,b in panel]
def prb(v,X):
  Y=Ro.from_rotvec(v[:3]).apply(np.asarray(X,float))+v[3:6];return np.c_[v[6]*1000*Y[:,0]/Y[:,2]+v[7],v[6]*1000*Y[:,1]/Y[:,2]+v[8]]
# initial from blk style
R0=np.array([[-1,0,0],[0,0,-1],[0,-1,0]],float)
def fitb(B,cw=20):
  X=np.array([a for a,b in B],float);uv=np.array([b for a,b in B],float);best=None
  for f0 in (1.2,2,3):
    for p in (-5,-15,-25):
      R=Ro.from_euler('x',-p,degrees=True).as_matrix()@R0;C=np.array([0,2380+f0*900,1000.])
      o=least_squares(lambda v:np.r_[(prb(v,X)-uv).ravel(),(v[7:9]-[w/2,h/2])/cw],np.r_[Ro.from_matrix(R).as_rotvec(),-R@C,f0,w/2,h/2],loss='soft_l1',f_scale=3,x_scale=[.05]*3+[50]*3+[.05,20,20],max_nfev=500)
      if best is None or o.cost<best.cost:best=o
  return best.x
for nm,BB in (('all panel',B),('no shoulder',[B[k] for k in range(len(B)) if k not in (2,3)])):
  v=fitb(BB);R=Ro.from_rotvec(v[:3]).as_matrix();C=-R.T@v[3:6]
  print(nm,'f',v[6].round(2),v[7:].round(0),w/2,h/2,'C',C.round(0))
  print(' panel err',(prb(v,[a for a,b in B])-[b for a,b in B]).round(0).tolist())
  Xc=[a for a,b in case];e=prb(v,Xc)-np.array([(b[0],b[1]-552) for a,b in case]);z=(R@np.array(Xc,float).T).T[:,2]+v[5]
  for a,ee,zz in zip(Xc,e,z): print('  ',a,(ee*zz/v[6]/1000).round(1),'mm')
print('--- bundle')
X1=np.array([q[1] for q in Q],float);U1=np.array([q[2] for q in Q],float);XB=np.array([a for a,b in B],float);UB=np.array([b for a,b in B],float)
G0=np.array([[620,2284,833],[535,2278,828],[435,2184,870]],float)
Bc=np.array([[ (b[0],b[1]-552) for a,b in case]]).reshape(3,2,2).astype(float)
Sc=np.array([[(540.7,306),(1482.7,349.3)],[(581.7,317.3),(1448,360.7)],[(643.3,269),(1396.7,305)]])
sig=np.array([[15,12,12]]*3)
m=np.array([-1,1,1.])
import json
vb=None
from scipy.optimize import least_squares
R=R0;best=None
v1=np.load('v1.npy')
def split(p): return p[:10],p[10:19],p[19:28].reshape(3,3)
def res(p,full=False):
  a,b,g=split(p);r=[(sv.pr(a,X1)-U1).ravel()/3,(prb(b,XB)-UB).ravel()/3,[a[7]-W/2,a[8]-H/2,a[9]*1e6],(b[7:9]-[w/2,h/2])/20,((g-G0)/sig).ravel()]
  r[2]=[(a[7]-W/2)/5,(a[8]-H/2)/5,a[9]/.01]
  for k in range(3):
    r.append((prb(b,[g[k],g[k]*m])-Bc[k]).ravel()/3)
    r.append((sv.pr(a,[g[k],g[k]*m])-Sc[k]).ravel()/3)
  return np.concatenate([np.ravel(x) for x in r])
for f0 in (1.,2.,3.):
  C=np.array([0,2380+f0*900,1000.]);Rb=Ro.from_euler('x',10,degrees=True).as_matrix()@R0
  p0=np.r_[v1,Ro.from_matrix(Rb).as_rotvec(),-Rb@C,f0,w/2,h/2,G0.ravel()]
  o=least_squares(res,p0,loss='soft_l1',x_scale=np.r_[[.05]*3,[50]*3,.05,20,20,.02,[.05]*3,[50]*3,.05,20,20,[10]*9],max_nfev=800)
  print(f0,o.cost.round(1),o.x[16].round(2))
  if best is None or o.cost<best.cost:best=o
a,b,g=split(best.x);np.save('joint.npy',best.x)
J=best.jac;cov=np.linalg.pinv(J.T@J);sd=np.sqrt(np.diag(cov))[19:].reshape(3,3)
print('f',a[6],b[6]);print(np.c_[g.round(1),sd.round(1)])
print('silver',(sv.pr(a,X1)-U1).round(0).tolist());print('black',(prb(b,XB)-UB).round(0).tolist())
for k in range(3): print((prb(b,[g[k],g[k]*m])-Bc[k]).round(0).tolist(),(sv.pr(a,[g[k],g[k]*m])-Sc[k]).round(0).tolist())
print('sil cam',(-Ro.from_rotvec(a[:3]).as_matrix().T@a[3:6]).round(0))
