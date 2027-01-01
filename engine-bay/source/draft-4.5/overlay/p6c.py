import sys;sys.path.insert(0,'work')
import p6,dq
from p6 import z,ondepth
import numpy as np
from scipy.optimize import least_squares
PV=np.array((16.,-51.))
def rel(p,d):q=ondepth(z(p),d)[0];return np.array((-q[0],q[1]))-PV
def P3(p,d,x):
    r=rel(p,d);c,s=np.cos(x[2]),np.sin(x[2]);X=x[0]+c*r[0]-s*r[1];Zz=x[1]+s*r[0]+c*r[1];h=36.85-d;return np.array((X,-253.5+(Zz-346)*.0396-h,Zz+.0396*h))
# (photo 6 point, depth as function of x, place in the photo from below)
C=[((690,1650),lambda x:x[3],(1798,671)),((830,1800),lambda x:x[3]+x[4],(1800,600)),((1000,1250),lambda x:x[3],(1742,520)),((160,1370),lambda x:x[5],(1973,640)),((230,1480),lambda x:x[3],(1973,612)),((750,1840),lambda x:x[3]+x[4],(1835,620))]
def res(x):return np.concatenate([dq.pj(P3(p,d(x),x))-np.array(q) for p,d,q in C]).ravel()
if __name__=='__main__':
    for th in(0,):
        s=least_squares(lambda x:np.r_[res(x)/6,(x[4]-29)/8,(x[2])/.1,(x[0]+150)/8,(x[1]-313)/8],np.array((-150.,313.,0.,45.,29.,30.)));x=s.x;print(x.round(2),np.degrees(x[2]).round(1),res(x).reshape(-1,2).round(0).tolist())
    np.save('work/p6x.npy',x)
