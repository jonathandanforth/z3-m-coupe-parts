import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
F6=1520.;k=1.075
cp=lambda x,y:(250+x*k/2,480+y*k/2)
PT_=[((107,-50),(935,405)),((88,15),(765,322)),((107,77),(530,297)),((136,122),(345,297)),((125,169),(225,245)),((-107,-50),(1275,122)),((-98,20),(1050,88))]
X=np.array([(199.4,*a) for a,b in PT_],float);x=np.array([cp(*b) for a,b in PT_])
def pj(p,Y):
    c=np.atleast_2d(np.asarray(Y,float))@Ro.from_rotvec(p[:3]).as_matrix().T+p[3:6];return np.c_[768+F6*c[:,0]/c[:,2],1024+F6*c[:,1]/c[:,2]]
def solve(use=None):
    use=np.arange(len(X)) if use is None else use;best=None
    rng=np.random.default_rng(1)
    for i in range(120):
        r0=Ro.random(random_state=i).as_rotvec();p0=np.r_[r0,0,-200,900]
        s=least_squares(lambda p:(pj(p,X[use])-x[use]).ravel(),p0,x_scale=(1,1,1,100,100,100),loss='soft_l1',f_scale=6)
        if s.x[5]<200:continue
        R=Ro.from_rotvec(s.x[:3]).as_matrix();e=-R.T@s.x[3:6]
        if e[0]>199:continue                     # seen from the rear side
        if best is None or s.cost<best.cost:best=s
    return best
if __name__=='__main__':
    s=solve();r=pj(s.x,X)-x;print('cost',s.cost,'err px',np.hypot(*r.T).round(1));R=Ro.from_rotvec(s.x[:3]).as_matrix();print('eye',(-R.T@s.x[3:6]).round(0));np.save('work/p6case.npy',s.x)
    for i in range(len(X)):
        u=[j for j in range(len(X)) if j!=i];t=solve(u);print('left out',X[i,1:],np.hypot(*(pj(t.x,X[i])-x[i]).T).round(1))
def disp(Y,p=None):
    q=pj(np.load('work/p6case.npy') if p is None else p,Y);return np.c_[(q[:,0]-250)*2/k,(q[:,1]-480)*2/k]
def on(xy,ax_,val,p=None):
    """point of the picture (display units) on the plane u, q or h = val"""
    p=np.load('work/p6case.npy') if p is None else p;R=Ro.from_rotvec(p[:3]).as_matrix();e=-R.T@p[3:6];x_,y_=cp(*xy);d=R.T@np.array([(x_-768)/F6,(y_-1024)/F6,1.]);i='uqh'.index(ax_);t=(val-e[i])/d[i];return e+d*t
