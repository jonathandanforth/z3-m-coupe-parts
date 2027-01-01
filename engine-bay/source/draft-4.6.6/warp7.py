"""moves the 4.6.5 shapes of both arms to the corrected cameras: every point keeps its place in the photos, then bolts and seat are pulled exactly onto their targets"""
import sys;sys.path[:0]=['work']
import numpy as np
from scipy.spatial.transform import Rotation as Ro
from scipy.interpolate import RBFInterpolator as RBF
def tri(rays):
    """rays: list of (origin(3), dirs(n,3)) ; least squares crossing"""
    n=len(rays[0][1]);A=np.zeros((n,3,3));b=np.zeros((n,3))
    for o,d,w in rays:
        P=(np.eye(3)-d[:,:,None]*d[:,None,:])*w;A+=P;b+=np.einsum('nij,j->ni',P,o)
    X=np.linalg.solve(A,b[:,:,None])[:,:,0];e=[np.linalg.norm(np.cross(X-o,d),axis=1) for o,d,w in rays];return X,np.array(e)
# ---------------- left
import arm_ba as ba, ba5, geo6
CO=geo6.CAMS;PPO={c:np.array(ba.PP[c],float) for c in ba.PP}
xn=np.load('project/w/s6/x7.npy');n0=len(xn)-22
PPN={c:xn[-6+2*i:][:2]*100 for i,c in enumerate((1,2,3))}
CN,PL,NL,TL,NSL=ba5.U(xn,n0);FOFF=np.array([-110.,116.4,-44.5])   # rel -> local engine axes
def pj(cams,pp,c,X):
    r,t,f=cams[c];W,H=ba.S[c];q=X@Ro.from_rotvec(r).as_matrix().T+t;return q[:,:2]/q[:,2:]*f+[W/2+pp[c][0],H/2+pp[c][1]]
def ry(cams,pp,c,uv):
    r,t,f=cams[c];W,H=ba.S[c];R=Ro.from_rotvec(r).as_matrix();d=np.c_[(uv[:,0]-W/2-pp[c][0])/f,(uv[:,1]-H/2-pp[c][1])/f,np.ones(len(uv))]@R;return -R.T@t,d/np.linalg.norm(d,axis=1)[:,None],1.
def left0(F):
    X=geo6.uqh(F);return tri([ry(CN,PPN,c,pj(CO,PPO,c,X)) for c in(1,2,3)])   # rel to the rear low bolt, engine axes
if __name__=='__main__':
    print(ba.S,PPO,PPN)
    from geo6 import foz
    for n,F in(('bolts',foz(np.array([(0,0,0),(91,0,1),(90.7,0,44.4),(0,0,42),(-20.1,0,44.2)],float))),('seat',np.array([(30.7,145.5,-23.5),(15,134,-23.5),(16.4,161.5,-23.5),(47.8,161.5,-23.5),(45,134,-23.5)])),('tabs',np.array([(76.3,57.7,5.9),(58.3,124.7,5.9),(76.3,57.7,14.4),(58.3,124.7,14.4)])),('top',np.array([(20,60,40),(20,100,30),(40,120,10)]))):
        X,e=left0(F);print(n,X.round(1).tolist(),'err',e.max(0).round(1))
    print('targets M',PL['M'].round(1),'T1',PL['T1'].round(1),PL['T1x'].round(1),'T2',PL['T2'].round(1))
