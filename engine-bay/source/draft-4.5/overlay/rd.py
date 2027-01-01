import sys;sys.path.insert(0,'work')
import numpy as np
from tri2 import ray as _r,pr
from scipy.optimize import least_squares
C=np.load('work/camdr.npy').copy();C[7]=0;E=C[4:7]
def d(p):return _r(C,p,2936,1427)
def aty(p,Y):q=d(p);return (E+(Y-E[1])/q[1]*q).round(1)
def atz(p,Z):q=d(p);return (E+(Z-E[2])/q[2]*q).round(1)
def atx(p,X):q=d(p);return (E+(X-E[0])/q[0]*q).round(1)
def px(P):return pr(C,np.atleast_2d(np.asarray(P,float)),2936,1427).round(1)
A=lambda x,y:(880+.7*x,330+.7*y)            # dr1.png as shown
B=lambda x,y:(1600+x/3,360+y/3)             # dr3.png
G=lambda x,y:(900+x/3,380+y/3)              # dr2.png
def crank(Y):return np.array((-6.,Y,333-.0396*(Y-75)))
def circ(P,Y0=-190,R0=90,cx=None):
    """circle square to the crankshaft: center on the crank line, position along it, radius"""
    P=np.array(P,float)
    def r(q):
        Y,R=q[:2];o=[]
        a=np.array((0,-1,.0396));a/=np.linalg.norm(a);c=crank(Y)
        for p in P:
            t=d(p);s=((c-E)@a)/(t@a);o.append(np.linalg.norm(E+s*t-c)-R)
        return o
    s=least_squares(r,(Y0,R0));return s.x.round(1),np.round(s.fun,1)
if __name__=='__main__':
    rim=[A(*p) for p in((735,345),(770,370),(850,395),(920,403),(1000,395),(1060,375),(1110,350))]
    print('wheel Y,R',*circ(rim))
    for Y in(-170,-180,-190,-200):print(Y,[aty(p,Y).tolist() for p in rim[::3]])
