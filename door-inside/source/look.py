import sys;sys.path[:0]=['work/w/src','work/w']
from vr import *;import cv2
def photo_view(items,cam,c,size,S=.5):   # render with a fitted photo camera
    from scipy.spatial.transform import Rotation as R
    p=np.load('work/w/cams4.npz')[cam]; r=R.from_rotvec(p[:3]).inv(); C=r.apply(-p[3:6])+[740,1385,560]; f=r.apply([0,0,1.]);u=r.apply([0,-1.,0]); W,H=size
    fov=2*np.degrees(np.arctan(H/2/p[6])); return render(items,int(W*S),int(H*S),C,C+f*1000,u,fov=fov)
