import numpy as np
SL=.0396;Fw=np.array((0,-1,SL));Fw/=np.linalg.norm(Fw);O=np.array((-6.,30.9,333-.0396*(30.9-75)));Lx=np.array((1.,0,0));Up=np.cross(Fw,Lx);Up=Up if Up[2]>0 else -Up
c,s=np.cos(np.radians(30)),.5;Q=Lx*c+Up*s;H=-Lx*s+Up*c
def loc(P):p=np.asarray(P,float)-O;return np.c_[p@Fw,p@Q,p@H]
def W(u,q,h):return O+np.multiply.outer(u,Fw)+np.multiply.outer(q,Q)+np.multiply.outer(h,H)
