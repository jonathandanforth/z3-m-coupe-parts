import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
def proj(p,X,c):
    f,rx,ry,rz,tx,ty,tz,k1=p[:8];q=(np.atleast_2d(X)-p[4:7])@Ro.from_rotvec((rx,ry,rz)).as_matrix().T;u=q[:,:2]/q[:,2:];r=(u**2).sum(1,keepdims=True);return u*(1+k1*r)*f+np.array(c)
def look(e,t,up=(0,0,1)):
    z=np.array(t,float)-e;z/=np.linalg.norm(z);x=np.cross(z,up);x/=np.linalg.norm(x);y=np.cross(z,x);return Ro.from_matrix(np.array([x,y,z])).as_rotvec()
def solve(P,c,f0,e0,t0,sig=4.,fs=.06,k=True,dist=None):
    """P: name,px,py,X,Y,Z,weight,use"""
    N=[p[0] for p in P];U=np.array([p[1:3] for p in P],float);X=np.array([p[3:6] for p in P],float);W=np.array([p[6] for p in P],float);use=np.array([p[7] for p in P])==1
    r0=look(np.array(e0,float),t0);p0=np.r_[f0,r0,e0,0.]
    S=np.array([f0*.1,.3,.3,.3,300,300,300,.05])
    def fun(q):
        p=p0+q*S;r=((proj(p,X,c)-U)*W[:,None])[use].ravel()/sig;return np.r_[r,(p[0]/f0-1)/fs,(p[7]/.02 if k else p[7]/1e-5)]
    best=None
    for s in range(12):
        q=np.random.default_rng(s).normal(size=8)*(.0 if s==0 else .5);o=least_squares(fun,q,loss='soft_l1',max_nfev=400)
        if best is None or o.cost<best.cost:best=o
    p=p0+best.x*S;e=proj(p,X,c)-U;Z=((X-p[4:7])@Ro.from_rotvec(p[1:4]).as_matrix().T)[:,2];d=np.hypot(*e.T);print('f %.0f eye %s k1 %.3f cost %.1f'%(p[0],p[4:7].round(0),p[7],best.cost))
    for n,ei,di,z,u in zip(N,e,d,Z,use):print('%-18s'%n,'use' if u else 'HELD',ei.round(1),'px %.1f'%di,'mm %.1f'%(di*z/p[0]))
    print('used median px %.1f mm %.1f | held median px %.1f mm %.1f'%(np.median(d[use]),np.median((d*Z/p[0])[use]),np.median(d[~use]) if (~use).any() else 0,np.median((d*Z/p[0])[~use]) if (~use).any() else 0));return p
