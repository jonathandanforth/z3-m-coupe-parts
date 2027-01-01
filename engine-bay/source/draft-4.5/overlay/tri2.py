import sys;sys.path.insert(0,'work');import numpy as np
from scipy.spatial.transform import Rotation as Ro
def cam(f):
    c=np.load(f);pp=c[8:10] if len(c)>9 else np.zeros(2);return c[0],Ro.from_rotvec(c[1:4]).as_matrix(),c[4:7],pp
def ray(C,p):
    f,R,e,pp=C;d=np.r_[(np.array(p)-pp)/f,1]@R;return e,d/np.linalg.norm(d)
def onz(C,p,z):e,d=ray(C,p);return e+d*(z-e[2])/d[2]
def tri(C1,p1,C2,p2):
    a,u=ray(C1,p1);b,v=ray(C2,p2);A=np.array([[u@u,-u@v],[u@v,-v@v]]);s,t=np.linalg.solve(A,[(b-a)@u,(b-a)@v]);x,y=a+s*u,b+t*v;return (x+y)/2,np.linalg.norm(x-y)
H=cam('work/camhdp.npy');R=cam('project/w/s2/camr2p.npy')
_ray=ray
def ray(C,p,W=None,Hh=None):
    """two forms: (camera, pixel) gives eye and direction; (saved numbers f rotvec eye k, pixel, width, height) gives the direction"""
    if W is None:return _ray(C,p)
    f=C[0];x,y=(p[0]-W/2)/f,(p[1]-Hh/2)/f;k=C[7] if len(C)>7 else 0.;a,b=x,y
    for _ in range(12):r=a*a+b*b;a,b=x/(1+k*r),y/(1+k*r)
    d=np.array([a,b,1.])@Ro.from_rotvec(C[1:4]).as_matrix();return d/np.linalg.norm(d)
