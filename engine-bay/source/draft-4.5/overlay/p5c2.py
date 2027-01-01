import sys;sys.path.insert(0,'work')
import numpy as np
from scipy.spatial.transform import Rotation as Ro
from ef2 import O,Fw,Q,H
p=np.load('work/p5in2.npy');R=Ro.from_rotvec(p[:3]).as_matrix();C0=np.array((-84,150.,268.));M=np.c_[Fw,Q,H]
print(np.linalg.det(M));eL=C0-R.T@p[3:6];eye=O+M@eL;Rc=R@M.T
np.save('work/camp5b.npy',np.r_[1520.,Ro.from_matrix(Rc).as_rotvec(),eye,0.,768,1024.]);print(eye)
