"""Coordinates read in the first straightened photo (plane X=706) -> car axes, through the camera four photos agree on.
X is the depth in the old, upright steel (face 691, recess 709); the result belongs on the steel's real, leaning face."""
import numpy as np
from remap import new,face
CY,CZ=962.,601.; CX=-352.
OUTB=16.   # THE ONE NUMBER FOR THE STEEL'S DEPTH: face at Z 400 is 675+OUTB = 691, agreed with the master and interior threads, give or take 8 mm. Y and Z stay as solved
def ease(y): t=np.clip((np.asarray(y,float)-1700)/190,0,1); return 12*t*t*(3-2*t)      # the rear end follows the outer skin and the door seal inboard
def L(z,y=0.): return face(z)+OUTB-691.-ease(y)          # how far the leaning steel sits from the old upright one
def pt(y,z,X=706.):
    y,z=np.broadcast_arrays(np.asarray(y,float),np.asarray(z,float)); k=(X-CX)/(706-CX); s=y.shape
    q=new(np.c_[np.full(y.size,float(X)),(CY+(y-CY)*k).ravel(),(CZ+(z-CZ)*k).ravel()]); return q[:,1].reshape(s),q[:,2].reshape(s)
def P(L_,X=706.): a=np.array(L_,float); y,z=pt(a[:,0],a[:,1],X); return np.c_[y,z]
