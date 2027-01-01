import sys; sys.path[:0]=['work']
import numpy as np, arm_ba as ba
from scipy.spatial.transform import Rotation as Ro
from lo import CARV,L
x=np.load('project/w/s6/x4a.npy'); n0=len(x)-6-18
for i,c in enumerate((1,2,3)): ba.PP[c]=x[-6+2*i:][:2]*100
CAMS,PT,NT,TS,_=ba.unpack(x[:n0])
A0=L(np.array([[0,0,0.]]))[0]; EX=lambda v:L(np.array([v],float)*1000)[0]-A0
UP,OUT,FWD=[EX(v)/1000 for v in((0,0,1),(1,0,0),(0,-1,0))]; UP/=np.linalg.norm(UP);OUT/=np.linalg.norm(OUT);FWD/=np.linalg.norm(FWD)
OFF=np.array([-7.8,116.4,-45.]); B=np.stack([FWD,OUT,UP])
def foz(X): return np.atleast_2d(X)@B.T          # rel (u,q,h) -> (f,o,z)
def uqh(F): return np.atleast_2d(F)@B
def ray(c,uv):
    r,t,f=CAMS[c]; W,H=ba.S[c]; d=np.array([(uv[0]-W/2-ba.PP[c][0])/f,(uv[1]-H/2-ba.PP[c][1])/f,1.]); R=Ro.from_rotvec(r).as_matrix(); return -R.T@t,R.T@d/np.linalg.norm(d)
def tri(*q):
    A=np.zeros((3,3));b=np.zeros(3);rs=[ray(c,uv) for c,uv in q]
    for o,d in rs: P=np.eye(3)-np.outer(d,d); A+=P;b+=P@o
    X=np.linalg.solve(A,b); return X,[round(float(np.linalg.norm(np.cross(X-o,d))),1) for o,d in rs]
def onz(c,uv,z):   # ray at car height z (rel)
    o,d=ray(c,uv); o=foz(o)[0];d=foz(d)[0]; return o+d*(z-o[2])/d[2]
