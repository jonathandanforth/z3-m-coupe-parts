import sys;sys.path[:0]=['work/w/ov','work/w/src','work/w']
from orth import *
z=np.load('work/w/ov/cams7_good.npz')
hs=lambda Y,Z:780-.05*(Z-423)
cv2.imwrite('ov/o_hinge.png',np.hstack([np.vstack([orth(k,z,820,920,360,470,7.,0,hs) for k in 'hd']),np.vstack([orth(k,z,820,920,600,710,7.,0,hs) for k in 'hd'])]))
im=photo('h',1);cv2.imwrite('ov/h_wall.png',im)
