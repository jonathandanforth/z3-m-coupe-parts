import numpy as np
from scipy.spatial.transform import Rotation as Ro
D=np.load('cams.npz');f=float(D['f']);cen={78:(750,562.5),79:(750,562.5),80:(750,1000)};lg={78:1500,79:1500,80:2000}
B={78:np.array([[1,0,0],[0,1,0],[0,0,1.]]),79:np.array([[-1,0,0],[0,-1,0],[0,0,1.]]),80:np.array([[0,-1,0],[1,0,0],[0,0,1.]])}
RR={p:Ro.from_rotvec(D[f'c{p}'][:3]).as_matrix()@B[p] for p in B};CC={p:D[f'c{p}'][3:] for p in B}
def ray(p,u,ax,val):
    d=RR[p].T@np.r_[(np.array(u)-cen[p])/(f*lg[p]),1.];t=(val-CC[p][ax])/d[ax];return CC[p]+t*d
def proj(p,P):
    q=(np.atleast_2d(P)-CC[p])@RR[p].T;z=q[:,2];return np.c_[cen[p][0]+f*lg[p]*q[:,0]/z,cen[p][1]+f*lg[p]*q[:,1]/z,z]
