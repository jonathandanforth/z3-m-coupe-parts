import sys;sys.path.insert(0,'work');import numpy as np,trimesh
from scipy.spatial.transform import Rotation as Ro
def P(camf,X):
    c=np.load(camf);R=Ro.from_rotvec(c[1:4]).as_matrix();v=(np.atleast_2d(X)-c[4:7])@R.T
    return v[:,:2]/v[:,2:]*c[0]+(c[8:10] if len(c)>9 else 0)
if __name__=='__main__':
    for n in sys.argv[2:]:
        b=trimesh.load(f'project/w/d3/stl/{n}.stl').vertices;p=P(sys.argv[1],b);print(n,p.min(0).round(),p.max(0).round())
