import os; os.environ['CAR']='1'
import numpy as np, kitfit as K; from scipy.optimize import least_squares; from scipy.spatial.transform import Rotation as Ro
from place import BRACKET,BS
from flap import XF,Yh,BT
T=BRACKET.wrapped.Transformation(); M=np.array([[T.Value(i,j) for j in(1,2,3,4)] for i in(1,2,3)]); R0,t0=M[:,:3],M[:,3]
Rx=Ro.from_euler('x',BT,degrees=True).as_matrix(); pv=np.array([0,Yh,9.75])
yk=np.load('kitfit_final.npy'); dcs={49:yk[16:22],50:yk[22:28]}
F=dict(hole=(XF+2.6,-82.6,10.6),ptl=(XF+2.,-92.7,34.9),ptr=(XF+2.,-71.8,34.9),pbl=(XF+2.,-92.7,-14.9),pbr=(XF+2.,-71.8,-14.9),w1=(XF,Yh-1.5,116.9),w2=(XF,Yh-1.5,102.1),rnd=(XF,Yh-1.5,74.),fl=(XF-.4,-92.5,121.5),fr=(XF-.4,-70.5,121.5),bb=(XF,-81.5,-77.),sbl=(XF,-86,-73.),sbr=(XF,-75.8,-73.),wul=(XF,-87,94.3),wll=(XF,-87,82),wlr=(XF,-76.2,82))
Q={49:dict(hole=(1191,721),ptl=(1167,643),ptr=(1226,643),pbl=(1163,791),pbr=(1218,798),w1=(1207,388),w2=(1204,434),rnd=(1207,524),fl=(1177,372),fr=(1242,372),sbl=(1172,959),sbr=(1201,959),wul=(1186,458),wll=(1186,497),wlr=(1220,497)),
   50:dict(hole=(410,495),ptl=(350,338),ptr=(466,338),pbl=(362,660),pbr=(486,655),rnd=(390,80),sbl=(415,1028),sbr=(465,1015))}
N=list(F)
def loc(P): return ((np.atleast_2d(P)-pv)@Rx.T+pv)*BS
def wr(P,y): R=Ro.from_euler('zyx',np.radians(y[:3])).as_matrix()@R0; c=R0@loc([XF,Yh,9.75])[0]+t0; return (loc(P)-loc([XF,Yh,9.75]))@R.T+c+y[3:6]
def chg(W,y): R=Ro.from_euler("zyx",np.radians(y[:3])).as_matrix(); c=R0@loc([XF,Yh,9.75])[0]+t0; return (W-c)@R.T+c+y[3:6]
def fun(y,rep=False):
    d=y[6:].reshape(-1,3); P=np.array([F[n] for n in N])+d; W=wr(P,y); r=[]; D={}
    for v,q in Q.items():
        for n,p in q.items(): e=K.P(v,W[N.index(n)],dcs[v])[0]-p; D[v,n]=e.round(1).tolist(); r+=list(e/3)
    if rep: return D
    return np.r_[r,(d/[.3,.8,1.2]).ravel()]
y=np.zeros(6+3*len(N)); print('before',fun(y,True)); s=least_squares(fun,y,loss='soft_l1'); print('pose change',s.x[:6].round(2),'cost',s.cost.round(1)); print('after',fun(s.x,True)); print({n:q.round(1).tolist() for n,q in zip(N,s.x[6:].reshape(-1,3))}); np.save('brfit.npy',s.x)
