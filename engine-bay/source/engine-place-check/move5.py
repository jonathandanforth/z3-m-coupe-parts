import sys;sys.path[:0]=['work']
import numpy as np,json
from scipy.spatial.transform import Rotation as Ro
from lo import L,CARV
C0=np.array([100,0,300.])
X=np.array([-10,2.5,13,-.029,0,0])
def T(V,x=None):
    x=X if x is None else x;v=L(np.atleast_2d(np.asarray(V,float)));return CARV(Ro.from_rotvec(x[3:]).apply(v-C0)+C0+x[:3])
def MV(n,V):return T(V)
