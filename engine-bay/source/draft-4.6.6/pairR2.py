"""right arm again: seat free to lean; flange plane vertical to the bores; frame f,o,z (car). Compare with the mount place from the crossmember"""
import sys;sys.path[:0]=['work']
import numpy as np, pairR as R
from pairR import *
from geo6 import foz
TS=np.array([-67.4,-269,125.5]);P3=np.array([-86.5,-116.,58.2])
NS=np.array([0.29,.06,.955]);NS/=np.linalg.norm(NS)   # car x,y,z  -> f=-y,o=x,z
NF=np.array([-NS[1],NS[0],NS[2]])
def pts(y,W):
    H,t,m,T,S,K,cf,tt=y[0]*10,y[1]*10,y[2:5]*10,y[5:8]*10,y[8:11]*10,y[11:14]*10,y[14]*10,y[15]*10
    A=dict(RU=H*h+t*N,RL=t*N,FL=W*F+t*N,M=m,T=T,S=S,K=K); B=dict(FU=W*F+H*h,RU=H*h,FL=W*F,RL=0*F,M=m+cf*NF,T=T+tt*Z,S=S)
    return A,B
R.pts=pts
def go(W,tie,free=False,foc=.08):
    def res2(x,full=False):
        r=R.res(x,x[-1]*100 if free else W,full)
        if full:return r
        r=list(r[:-6]);y=x[13:];r+=[(x[0]-1.25)/foc,(y[1]-1.1)/.3,(y[14]-.7)/.2,(y[15]-1.0)/.2]
        m=y[2:5]*10;s=y[8:11]*10
        r.append(((s-m)@NF)/6)            # rim of the seat near the seat plane
        if free:r.append((x[-1]*100-85)/3)
        if tie:
            hl=P3[2]-y[0]*10;g=foz(np.array([TS[0]-P3[0],TS[1]-P3[1],TS[2]-hl]))[0];r+=list((m-g)/tie)
        return np.array(r)
    y0=np.array([6,1.1, 1.,-18,4, 7,-11,3, 1,-15,4, 6,-16,4, .7,1.])
    b=None
    for fx in(1.25,1.1):
        x0=np.r_[fx,Ro.from_matrix(RA).as_rotvec()+.01,-1,0,4,Ro.from_matrix(RB).as_rotvec()+.01,1,0,4,y0]
        if free:x0=np.r_[x0,.85]
        s=least_squares(res2,x0,max_nfev=3000,x_scale='jac',loss='soft_l1')
        if b is None or s.cost<b.cost:b=s
    s=b;x=s.x;W=x[-1]*100 if free else W;r=res2(x,True);e=np.array([q[2:] for q in r]);y=x[13:]*10;hl=P3[2]-y[0];g=foz(np.array([TS[0]-P3[0],TS[1]-P3[1],TS[2]-hl]))[0]
    print('W',round(W,1),'f',round(x[0]*1000),'rms',np.sqrt((e**2).mean()).round(2),'max',np.abs(e).max().round(1),'H',y[0].round(1),'t',y[1].round(1),'mount',y[2:5].round(1),'want',g.round(1),'diff',(y[2:5]-g).round(1),'tab',y[5:8].round(1),'rim',y[8:11].round(1),'K',y[11:14].round(1));return x
if __name__=='__main__':
    for W in(78,84.4,91):go(W,None)
    go(84.4,3);x=go(84.4,2,True);np.save('xR.npy',x);go(84.4,2,True,.3)
