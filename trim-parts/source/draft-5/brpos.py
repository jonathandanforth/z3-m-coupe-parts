from brfit import *
from place import FLAP
from flap import FH
y=np.load('brfit.npy'); S=FLAP.wrapped.Transformation(); A=np.array([[S.Value(i,j) for j in(1,2,3,4)] for i in(1,2,3)])
up=(XF,-81.6,88.2); lo=(XF,-80.9,-67.)
print('bracket in photo: upper, lower clip',wr([up,lo],y).round(1).tolist()); print('bracket as placed',wr([up,lo],y*0).round(1).tolist())
for u,z in FH: print('flap hole',(A[:,:3]@np.array([-9-3,u,z])+A[:,3]).round(1),(A[:,:3]@np.array([0,u,z])+A[:,3]).round(1))
