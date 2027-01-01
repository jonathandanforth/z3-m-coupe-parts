import sys;sys.path.insert(0,'work')
import numpy as np
from tdcam import P,lookd
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
P=dict(P);P.pop('ground stud L')
P.update({'strap bolt R':((-206,383,825),(812.5,117.3)),'strap bolt L':((126,409,817),(1169,113)),'cover bolt mid':((-207,-262,716),(795.6,824)),'cover bolt right':((-79,-215,752),(938.8,787)),'oil filter bolt':((54,-172,718),(1114,734)),
'condenser screw R':((-271,-441,708),(681,1132.6)),'condenser screw L':((271,-441,708),(1408.4,1148)),'reservoir cap':((347,464,780),(1402,62)),'filler cap':((-148,-29,777),(858,542))})
N=list(P);X=np.array([P[n][0] for n in N],float);U=np.array([P[n][1] for n in N])
def pj(v,X):
    f=v[0];R=Ro.from_rotvec(v[1:4]).as_matrix();q=(np.asarray(X,float)-v[4:7])@R.T;x,y=q[:,0]/q[:,2],q[:,1]/q[:,2];r=x*x+y*y;g=1+v[7]*r+v[8]*r*r;return np.stack([f*x*g+1024+v[9],f*y*g+578+v[10]],1)
v0=np.load('work/camtd.npy')
def fit(I,mode):
    m=np.zeros(11);m[:8]=1
    if 'k' in mode:m[8]=1
    if 'c' in mode:m[9:]=1
    def full(q):v=np.r_[v0[:8],0,0,0].copy();v[m>0]=q;return v
    r=lambda q:np.r_[(pj(full(q),X[I])-U[I]).ravel(),full(q)[9:]/40,(full(q)[7:9])*3]
    s=least_squares(r,np.r_[v0[:8],0,0,0][m>0],x_scale='jac',loss='soft_l1',f_scale=6,max_nfev=2000);return s.cost,full(s.x)
if __name__=='__main__':
    A=list(range(len(N)));body=[i for i,n in enumerate(N) if not any(k in n for k in('cover','oil','filler'))]
    for nm,I,mo in(('all',A,''),('all',A,'kc'),('body',body,'c'),('body',body,'kc')):
        c,v=fit(I,mo);d=pj(v,X)-U;dist=np.linalg.norm(X-v[4:7],axis=1);mm=np.hypot(*d.T)*dist/v[0];print('--',nm,mo,round(c,1),v.round(3))
        for n,a,b in zip(N,d,mm):print('  %-20s %6.1f %6.1f  %5.1f mm'%(n,*a,b))
        print('  median',np.median(np.hypot(*d.T)).round(1),np.median(mm).round(1))
    np.save('work/camtd2.npy',v)
