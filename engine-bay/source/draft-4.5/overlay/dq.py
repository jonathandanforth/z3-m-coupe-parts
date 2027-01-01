import sys;sys.path.insert(0,'work')
import numpy as np
from scipy.spatial.transform import Rotation as Ro
from scipy.optimize import least_squares
V=np.load('work/camdru.npy');RR=Ro.from_rotvec(V[1:4]).as_matrix();C=V[4:7]
def pj(P):q=(np.asarray(P,float)-C)@RR.T;return V[0]*q[...,:2]/q[...,2:]+V[8:10]
def ray(uv):d=np.c_[(np.atleast_2d(np.array(uv,float))-V[8:10])/V[0],np.ones(len(np.atleast_2d(uv)))]@RR;return d/np.linalg.norm(d,axis=1)[:,None]
def pl(uv,P,n):d=ray(uv);n=np.asarray(n,float);return C+d*(((np.asarray(P,float)-C)@n)/(d@n))[:,None]
def atz(uv,z):return pl(uv,(0,0,z),(0,0,1))
def aty(uv,y):return pl(uv,(0,y,0),(0,1,0))
F=np.array((0,-1,.0396));F/=np.linalg.norm(F);U=np.array((0,.0396,1));U/=np.linalg.norm(U);LX=np.array((1.,0,0));P0=np.array((222.,-250.7,499.6))
def ct(x,z,h):return np.array((x,P0[1]-(z-P0[2])*F[1]*0+ (z-P0[2])*U[1]/U[2],z))+h*F
def circ(x,z,h,R,n=240):a=np.linspace(0,2*np.pi,n);return ct(x,z,h)+R*np.cos(a)[:,None]*LX+R*np.sin(a)[:,None]*U
def dist(px,p):
    px=np.asarray(px,float)[:,None];A,Bb=p[:-1],p[1:];E=Bb-A;t=np.clip(((px-A)*E).sum(-1)/((E**2).sum(-1)+1e-9),0,1);dd=px-A-t[...,None]*E;i=np.argmin((dd**2).sum(-1),1);dd=dd[np.arange(len(i)),i];return np.hypot(dd[:,0],dd[:,1])*np.sign(dd[:,1])
