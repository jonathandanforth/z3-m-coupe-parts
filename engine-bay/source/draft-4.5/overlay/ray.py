from lin import *
from scipy.spatial.transform import Rotation as Ro
A=np.radians(4-2.27);PV=np.array([0,75.,690.]);M_=np.array([[1,0,0],[0,np.cos(A),-np.sin(A)],[0,np.sin(A),np.cos(A)]])
def back(q):return (np.atleast_2d(q)-PV-np.array([0,-3.,-.7]))@M_+PV          # engine frame of the model -> as the scan stands
def fwd(q):return (np.atleast_2d(q)-PV)@M_.T+PV+np.array([0,-3.,-.7])
SH=np.array((0.,0.))
def pj(t,l,u):return camr.proj(CR,back(Q(*[np.atleast_1d(np.asarray(a,float)) for a in(t,l,u)])))+SH
def rayE(px):
    """pixel of the straightened photo -> origin and direction in (t,l,u)"""
    f,rx,ry,rz,tx,ty,tz,k1,cx,cy=CR;R=Ro.from_rotvec((rx,ry,rz)).as_matrix();d=R.T@np.r_[(np.array(px)-SH-(cx,cy))/f,1.];o=np.array((tx,ty,tz));a=fwd(o)[0]-O;b=fwd(o+d*1000)[0]-O;m=np.array([F,LE,UE]);return m@a,m@(b-a)/1000
def hit(px,n,p):
    o,d=rayE(px);s=((np.array(p)-o)@n)/(d@n);return o+d*s
if __name__=='__main__':
    lr=lambda x,y:np.array((x,y),float)/5+(150,640)
    print('ramp',pj(39.5,-13.5,102.6),lr(782,226),'up',pj(31.5,80.6,52.6),lr(1328,170),'low',pj(69,-55.5,81.5),lr(677,490),'c112',pj(38.5,-112,102),lr(322,352))
def rayB(px,k='b'):
    p=v[8:16] if k=='b' else v[:8];f,rx,ry,rz,tx,ty,tz,k1=p;R=Ro.from_rotvec((rx,ry,rz)).as_matrix();u=(np.array(px,float)-(750,1000))/f;w=u.copy()
    for _ in range(6):w=u/(1+k1*(w@w))
    d=R.T@np.r_[w,1.];m=np.array([F,LE,UE]);o=np.array((tx,ty,tz));return m@(o-O),m@d
def hitB(px,n,p,k='b'):o,d=rayB(px,k);s=((np.array(p)-o)@n)/(d@n);return o+d*s
