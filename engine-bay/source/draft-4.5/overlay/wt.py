import numpy as np
from scipy.spatial.transform import Rotation as Ro
from scipy.optimize import least_squares
r=np.load('project/w/s2/camr2p.npy');t=np.load('work/camtdv.npy');CR=r[8:10];CT=np.array((1024,578.))
from PIL import Image
CT=np.array(Image.open('work/web/tdv.png').size)/2
def pr(v,c,P):q=Ro.from_rotvec(v[1:4]).as_matrix()@(np.asarray(P,float)-v[4:7]);return v[0]*q[:2]/q[2]*np.array((1,1))+c
def bp(v,c,uv,z):
    d=np.r_[(np.array(uv)-c)/v[0],1.];d=Ro.from_rotvec(v[1:4]).as_matrix().T@d;C=v[4:7];return C+d*(z-C[2])/d[2]
T=lambda uv,z:bp(t,CT,uv,z)
R=lambda uv,z:bp(r,CR,uv,z)
def tri(a,b):
    s=least_squares(lambda P:np.r_[pr(t,CT,P)-a,pr(r,CR,P)-b],(-400,-150,740));return s.x.round(1),s.fun.round(1)
A_=np.load('work/camA.npy');B_=np.load('work/camB.npy');CC=np.array((750,1000.))
def prA(P):return pr2(A_,CC,P)
def pr2(v,c,P):
    q=(np.asarray(P,float)-v[4:7])@Ro.from_rotvec(v[1:4]).as_matrix().T;x=q[...,:2]/q[...,2:];k=v[7] if len(v)==8 else 0
    return v[0]*x*(1+k*(x**2).sum(-1,keepdims=True))+c
