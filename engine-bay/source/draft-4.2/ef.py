import numpy as np
PI_=4.0
s_=np.sin(np.radians(PI_));c_=np.cos(np.radians(PI_));U=np.array((0,s_,c_));F=np.array((0,-c_,s_));L=np.array((1.,0,0));O=np.array((-140.,60,752))
def EP(u,v,w):return O+np.multiply.outer(u,F)+np.multiply.outer(v,L)+np.multiply.outer(w,U)
a_=np.radians(30);NC=U*np.cos(a_)-L*np.sin(a_);QC=L*np.cos(a_)+U*np.sin(a_);OC=EP(0,-90,-46)   # coil face frame
def CP(u,q,h):return OC+np.multiply.outer(u,F)+np.multiply.outer(q,QC)+np.multiply.outer(h,NC)
