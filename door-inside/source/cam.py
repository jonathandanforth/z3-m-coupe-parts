import numpy as np,trimesh,cv2
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation as R
K=1.024; cx,cy=768,1024
def proj(p,P):
    P=np.atleast_2d(P)-[740,1385,560]; q=R.from_rotvec(p[:3]).apply(P)+p[3:6]; return np.c_[p[6]*q[:,0]/q[:,2]+cx,p[6]*q[:,1]/q[:,2]+cy]
# car->cam start: image right = -Z, image down = +Y, depth = +X (looking at left door from inside)
R0=np.array([[0,0,-1.],[0,1,0],[1,0,0]])
