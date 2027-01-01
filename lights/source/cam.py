"""Fit a pinhole camera to a lamp outline traced in a photo, then lay the photo flat on the lens (x,z)."""
import numpy as np,trimesh,sys
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation as R
from scipy.ndimage import map_coordinates
from PIL import Image,ImageDraw
B='m-coupe-master/body-update-2026-12-27/'
def res(P,n):
    P=np.asarray(P,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P[:,:2],axis=0).T))]; t=np.linspace(0,d[-1],n); return np.stack([np.interp(t,d,P[:,i]) for i in range(P.shape[1])],1)
def ygrid(name,X,Z):
    m=trimesh.load(B+name+'.stl'); s=-1 if name=='headlamp' else 1; I=trimesh.ray.ray_triangle.RayMeshIntersector(m); x,z=np.meshgrid(X,Z); o=np.c_[x.ravel(),np.full(x.size,3300.*s),z.ravel()]
    h,r,_=I.intersects_location(o,np.tile([0,-s,0],(x.size,1)),multiple_hits=False); y=np.full(x.size,np.nan); y[r]=h[:,1]; return x,z,y.reshape(x.shape)
def proj(p,P,c):
    f,rx,ry,rz,tx,ty,tz=p; Q=R.from_rotvec([rx,ry,rz]).apply(P)+[tx,ty,tz]; return np.c_[f*1000*Q[:,0]/Q[:,2]+c[0],f*1000*Q[:,1]/Q[:,2]+c[1]]
def fit(P3,trace,c,p0,corners=None,w=6):
    T=res(trace,600); K=cKDTree(T)
    def E(p):
        q=proj(p,P3,c); d,_=K.query(q); k2=cKDTree(q); d2,_=k2.query(T[::4]); e=[d,d2*.7]
        if corners is not None: e.append(w*(proj(p,corners[0],c)-corners[1]).ravel()/4)
        return np.concatenate(e)
    r=least_squares(E,p0,bounds=([2]+[-np.inf]*6,[15]+[np.inf]*6),loss='soft_l1',f_scale=3,x_scale=[1,.1,.1,.1,50,50,200],max_nfev=400); return r.x,np.sqrt((E(r.x)[:len(P3)]**2).mean())
