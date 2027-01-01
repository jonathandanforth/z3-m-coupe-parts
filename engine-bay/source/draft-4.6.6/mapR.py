import sys;sys.path[:0]=['work']
import numpy as np, trimesh
from scipy.interpolate import RBFInterpolator as RBF
from armR import P,MT,KO,FO,MZ
from geo6 import foz
from lo import L
W,H=86.,61.; OFFN=np.array([-87.,-116.,-2.8])      # rear low bolt on the block, engine axes
N=np.array([-.058,.285,.957]);N/=np.linalg.norm(N)     # mount axis in f,o,z on the right side
SEAT=foz(L(np.array([[-299.2,97.,317.5]]))-OFFN)[0]; TAB=np.array([89.5,-126.,54.4])
fx=np.array([1,0,0.])-N*N[0];fx/=np.linalg.norm(fx);ox=np.cross(N,fx)
T0=(80.5+FO*.66,-112.8*KO)
K=1.09
src=[];dst=[]
def add(a,b): src.append(np.array(a,float));dst.append(np.array(b,float))
for u in(0,78):
    for h in(0,60):
        for q in(0,-12,-30): add(P(u,q,h),P(u*W/78,q*K,h*H/60)) if q>-20 or h==60 else None
st=lambda f,o,n:SEAT+f*fx+o*ox+n*N
for (df,do,dz),(tf,to,tn) in (((0,0,0),(0,0,0)),((-16.5,-19,0),(-19.5,-23,0)),((-16.5,20,0),(-19.5,18.5,0)),((15,-19,0),(16.5,-23.2,0)),((15,20,0),(17,18.5,0)),((0,0,6.2),(0,0,7.)),
    ((-16.5,-19,33),(-15,-19.8,34)),((-16.5,20,33),(-15,12.5,34)),((15,-19,33),(17,-19.8,34)),((15,20,33),(17,12.5,34)),((55.4,0,33),(61,-1,34)),((55.4,0,0),(59,0,0))): add(MT+[df,do,dz],st(tf,to,tn))
for dz in(0,8.5):
    for df in(0,8): add((T0[0]+df,T0[1],25+dz),TAB+[df*K,0,dz*K])
EX=[]                                                # outline points read off the photos: (design point, wanted point)
def build(smooth=0.): 
    a=np.array(src+[e[0] for e in EX]);b=np.array(dst+[e[1] for e in EX]);return RBF(a,b-a,kernel='thin_plate_spline',degree=1,smoothing=smooth)
def mapR(F,f=None): F=np.atleast_2d(np.array(F,float));return F+(f or build())(F)
if __name__=='__main__':
    from ovphR import over
    t=trimesh.load('work/aR.stl');v=mapR(t.vertices);J=trimesh.Trimesh(v,t.faces,process=False);print('volume',round(t.volume),round(J.volume),t.bounds.round(0).tolist(),v.min(0).round(0),v.max(0).round(0));over(v,t.faces,np.load('xR.npy'),'work/refm/ovR1.png')
