"""Readings of the straightened black-door photo -> car axes, with the camera that four photos agree on (ba4.py) and the door steel's real lean."""
import numpy as np
from scipy.spatial.transform import Rotation as R
C0=np.array([740.,1385.,560.]); _o=np.load('work/w/cams.npz')['a']; _z=np.load('work/w/cams4.npz'); _n=_z['a']
def face(z): return 675.-.054*(np.asarray(z,float)-400)
def pj(p,P): q=R.from_rotvec(p[:3]).apply(np.atleast_2d(P)-C0)+p[3:6]; return np.c_[q[:,0]/q[:,2],q[:,1]/q[:,2]]*p[6]
def ray(p,uv): r=R.from_rotvec(p[:3]).inv(); return r.apply(-p[3:6])+C0, r.apply(np.c_[uv/p[6],np.ones(len(uv))])
def new(P,dx=0.,lean=True):
    """P: old model points (x,y,z) without the old rearward correction. Same picture point, at the depth x-691+face(z)+dx."""
    P=np.atleast_2d(np.asarray(P,float)); c,d=ray(_n,pj(_o,P)); off=P[:,0]-691.+dx; z=P[:,2].copy()
    for _ in range(4): x=(off+face(z)) if lean else P[:,0]+dx; k=(x-c[0])/d[:,0]; Q=c+d*k[:,None]; z=Q[:,2]
    return Q
