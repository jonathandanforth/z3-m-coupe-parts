import sys;sys.path[:0]=['work','project/w/s2']
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
A=lambda X,Y:(190+X*1.08/1.6,480+Y*1.08/1.6)
B=lambda X,Y:(900+(X*1.08-1060)/1.375,780+Y*1.08/1.375)
W,H=2048,1536
def proj(v,P):
    f=v[0];R=Ro.from_rotvec(v[1:4]).as_matrix();q=(np.asarray(P,float)-v[4:7])@R.T;x,y=q[:,0]/q[:,2],q[:,1]/q[:,2];k=v[7] if len(v)>7 else 0;r=x*x+y*y;return np.stack([f*x*(1+k*r)+W/2,f*y*(1+k*r)+H/2],1)
def look(e,t,roll=0):
    e,t=np.array(e,float),np.array(t,float);z=(t-e)/np.linalg.norm(t-e);x=np.cross(z,(0,0,1.));x/=np.linalg.norm(x);y=np.cross(z,x);return Ro.from_matrix(np.stack([x,y,z])).as_rotvec()
def solve(P3,P2,w=None,starts=(),f0=1500,k=False,ff=None,loss='soft_l1'):
    P3,P2=np.array(P3,float),np.array(P2,float);w=np.ones(len(P3)) if w is None else np.array(w,float);best=None
    for e,t in starts:
        for g in ([ff] if ff else [.7*f0,f0,1.4*f0]):
            v=np.r_[g,look(e,t),e,0.]
            def r(q):
                u=q.copy();u[0]=ff if ff else abs(u[0]);u[7]=q[7] if k else 0;return np.r_[((proj(u,P3)-P2)*w[:,None]).ravel(),1e-3*(u[0]-f0)/10]
            try:s=least_squares(r,v,x_scale=np.r_[300,.1,.1,.1,100,100,100,.05],loss=loss,f_scale=8,max_nfev=400)
            except Exception:continue
            if best is None or s.cost<best[0]:u=s.x.copy();u[0]=ff if ff else abs(u[0]);u[7]=u[7] if k else 0;best=(s.cost,u)
    return best
def report(v,N,P3,P2):
    d=proj(v,P3)-np.array(P2);dist=np.linalg.norm(np.array(P3)-v[4:7],axis=1);m=np.hypot(*d.T)*dist/v[0]
    for n,a,b in zip(N,d,m):print('%-26s %6.1f %6.1f px  %5.1f mm'%(n,*a,b))
    e=np.hypot(*d.T);print('median',np.median(e).round(1),'px',np.median(m).round(1),'mm  f',v[0].round(),'eye',v[4:7].round())
