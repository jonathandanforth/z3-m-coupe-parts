import sys;sys.path[:0]=['work/w/ov','work/w/src','work/w']
import numpy as np,trimesh
from scipy.spatial.transform import Rotation as R
z=np.load('work/w/ov/cams7_good.npz'); WH=dict(a=(1536,2048),b=(2048,1365),c=(2048,1365),d=(1536,2048),h=(2048,1536),l=(2048,1536),r=(2048,1536))
def rays(k,uv):   # uv in camera (mirrored where needed) picture, full pixels
    p=z[k];W,H=WH[k];uv=np.atleast_2d(np.array(uv,float)); r=R.from_rotvec(p[:3]).inv(); d=r.apply(np.c_[(uv-[W/2,H/2])/p[6],np.ones(len(uv))]); return r.apply(-p[3:6])+[740,1385,560],d/np.linalg.norm(d,axis=1)[:,None]
def plane(k,uv,n,q): c,d=rays(k,uv); n=np.array(n,float); t=((np.array(q)-c)@n)/(d@n); return (c+d*t[:,None]).round(1)
def proj(k,P): p=z[k];W,H=WH[k];q=R.from_rotvec(p[:3]).apply(np.atleast_2d(P)-[740,1385,560])+p[3:6];return np.c_[q[:,0]/q[:,2]*p[6]+W/2,q[:,1]/q[:,2]*p[6]+H/2].round(1)
def disp(k,L): L=np.array(L,float)*1.024; return L     # 2000 px wide display of mirrored picture
_m=None
def hit(k,uv):
    global _m
    if _m is None:_m=trimesh.load('work/w/out/door_shell.stl')
    c,d=rays(k,uv); o=[]
    for q in d:
        l=_m.ray.intersects_location([c],[q])[0]; o.append(l[np.argmin(np.linalg.norm(l-c,axis=1))].round(1) if len(l) else [np.nan]*3)
    return np.array(o)
