import numpy as np
from scipy.spatial.transform import Rotation as Ro
from scipy.optimize import least_squares
v=np.load('work/camdr.npy');RR=Ro.from_rotvec(v[1:4]).as_matrix();C=v[4:7];c0=np.array((1468,713.5))
def pj(P):q=(np.asarray(P,float)-C)@RR.T;return v[0]*q[...,:2]/q[...,2:]+c0
def ray(uv):d=np.c_[(np.atleast_2d(uv)-c0)/v[0],np.ones(len(np.atleast_2d(uv)))]@RR;return d/np.linalg.norm(d,axis=1)[:,None]
def pl(uv,P,n):d=ray(uv);n=np.asarray(n,float);return C+d*(((np.asarray(P,float)-C)@n)/(d@n))[:,None]
def atz(uv,z):return pl(uv,(0,0,z),(0,0,1))
def aty(uv,y):return pl(uv,(0,y,0),(0,1,0))
def ax(sl):s,c=np.sin(np.radians(sl)),np.cos(np.radians(sl));return np.array((0,-c,s)),np.array((0,s,c))   # forward, up
P0=np.array((222.,-250.7,499.6))
