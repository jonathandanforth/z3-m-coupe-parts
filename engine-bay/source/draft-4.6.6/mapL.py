import sys;sys.path[:0]=['work']
import numpy as np, trimesh, cv2
from scipy.interpolate import RBFInterpolator as RBF
from scipy.spatial.transform import Rotation as Ro
from geo6 import foz,uqh
from lo import L
import arm_ba as ba
from warp7 import CN,PPN,PL,left0
P=lambda u,q,h: foz(np.array([u,q,h],float))[0]
OFFL=np.array([-110.,116.4,-44.5])
B0=[(0,0),(91,1),(90.7,44.4),(0,42),(-20.1,44.2)]; B1=[(0,0),(102.5,0),(102.5,44.5),(0,44.5),(-24.6,45.9)]; K=1.13
N=np.array([-.058,-.285,.957]);N/=np.linalg.norm(N)
fx=np.array([1,0,0.])-N*N[0];fx/=np.linalg.norm(fx);ox=np.cross(N,fx)
F_=lambda n:foz(PL[n])[0]
SEAT=foz(L(np.array([[299.2,97.,317.5]]))-OFFL)[0]; st=lambda f,o,n:SEAT+f*fx+o*ox+n*N
src=[];dst=[]
def add(a,b): src.append(np.array(a,float));dst.append(np.array(b,float))
for (u,h),(v,g) in zip(B0,B1):
    for q in(0,9): add(P(u,q,h),P(v,q*K,g))
add(P(91,30,1),P(102.5,30*K,0))
D0=np.array([30.7,145.5,-29.7])
for df,do in((0,0),(-15.5,-12),(-14.5,16),(17,16),(14.5,-12)):
    for dz,tz in((0,0),(6.2,7.)):
        if dz==6.2 and df: continue
        add(D0+[df,do,dz],st(df*K,do*K,tz))
for (f,o),n in(((76.3,57.7),'T1'),((58.3,124.7),'T2')):
    for z,m in((14.4,n),(5.9,n+'x')): add((f,o,z),F_(m))
import geo6
EX=[(foz(geo6.PT[k])[0],F_(k)) for k in('A','B','D','E')]
g0=lambda F:foz(left0(np.atleast_2d(np.array(F,float)))[0])
def build(smooth=0.):
    a=np.array(src+[e[0] for e in EX]);b=np.array(dst+[e[1] for e in EX]);r=b-g0(a);return RBF(a,r,kernel='linear' if smooth<0 else 'thin_plate_spline',degree=1,smoothing=max(smooth,0))
def mapL(F,f=None): F=np.atleast_2d(np.array(F,float));return g0(F)+(f or build())(F)
def over(V,F,out,s=.5):
    X=uqh(V);o=[]
    for c,n in((1,'219151'),(2,'219152'),(3,'219153')):
        I=cv2.imread(f'work/refm/f{n}.jpg');h,w=I.shape[:2];r,t,f=CN[c];W,H=ba.S[c];s=w/W;C=X@Ro.from_rotvec(r).as_matrix().T+t;p=(C[:,:2]/C[:,2:]*f+[W/2+PPN[c][0],H/2+PPN[c][1]])*s*2
        T=p[F];Z=C[F][:,:,2].mean(1);Nn=np.cross(C[F][:,1]-C[F][:,0],C[F][:,2]-C[F][:,0]);Nn/=np.linalg.norm(Nn,axis=1)[:,None]+1e-9;vis=(Nn*C[F].mean(1)).sum(1)<0;im=np.zeros((h*2,w*2,3),'u1');l=np.array([-.4,-.5,-.77])
        for i in np.argsort(-Z):
            if vis[i]:g=int(60+190*max(0,Nn[i]@l));cv2.fillConvexPoly(im,np.round(T[i]).astype(int),(g,g,g))
        im=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA);e=cv2.Canny(im,60,140);J=I.copy();J[e>0]=(0,0,255);a=np.hstack([J,im]);o.append(a)
        cv2.imwrite(out.replace('.png',f'{c}.png'),a)
if __name__=='__main__':
    a=np.array(src);print('pins',[(a.round(1).tolist(),b.round(1).tolist()) for a,b in EX]);print('pull at the controls',np.c_[a,(np.array(dst)-g0(a))].round(1).tolist())
    t=trimesh.load('work/aL.stl');v=mapL(t.vertices);J=trimesh.Trimesh(v,t.faces,process=False);print('volume',round(t.volume),round(J.volume),v.min(0).round(0),v.max(0).round(0),'seat',SEAT.round(1));over(v,t.faces,'work/refm/ovL.png')
