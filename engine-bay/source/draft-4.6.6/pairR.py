"""right arm: two photos (from below, from above), frame (f forward, l to car left, z up), origin = rear low bolt hole on the block face"""
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
h=np.array([0,-.5,.866]);N=np.array([0,-.866,-.5]);Z=np.array([0,0,1.]);F=np.array([1.,0,0])
UA=dict(RU=(953.6,638.2),RL=(968.2,769.1),FL=(1329.5,778.2),M=(1003.6,106.4),T=(1241.8,345),S=(1003.6,185.9),K=(1195.5,150.5))
UB=dict(FU=(959.5,727.7),RU=(1309.5,733.2),FL=(929.1,834.1),RL=(1228.6,836.4),M=(1183.6,150.5),T=(950.5,341.4),S=(1186.8,240))
def proj(r,t,f,X): c=np.atleast_2d(X)@Ro.from_rotvec(r).as_matrix().T+t; return c[:,:2]/c[:,2:]*f*1000+np.array([800,450])
RA=np.array([[1,0,0],[0,1,0],[0,0,1.]]);RB=np.array([[-1,0,0],[0,1,0],[0,0,-1.]])
def pts(y,W=91):
    H,t,m,T,S,K,cf,tt=y[0]*10,y[1]*10,y[2:5]*10,y[5:8]*10,y[8:11]*10,y[11:14]*10,y[14]*10,y[15]*10
    A=dict(RU=H*h+t*N,RL=t*N,FL=W*F+t*N,M=m,T=T,S=S,K=K); B=dict(FU=W*F+H*h,RU=H*h,FL=W*F,RL=0*F,M=m+cf*Z,T=T+tt*Z,S=S)
    return A,B
def res(x,W=91,full=False):
    A,B=pts(x[13:],W);r=[];
    for k,O,P in((1,UA,A),(7,UB,B)):
        for n in O: r.append((k,n,*(proj(x[k:k+3],x[k+3:k+6]*100,x[0],P[n])[0]-O[n])))
    if full: return r
    y=x[13:]; pri=[(x[0]-1.25)/.08,(y[1]-1.1)/.3,(y[14]-.7)/.2,(y[15]-1.0)/.2,(y[10]-y[4]-.1)/.2*.3,(y[13]-y[4]+.2)/.6]
    return np.r_[np.array([q[2:] for q in r]).ravel()/2,pri]
def solve(W=91,z0=None):
    y0=np.array([5,1.1, -2.,-15,2, 7,-9,3, -2,-12,1, 4,-14,2, .7,1.])
    x0=np.r_[1.25,Ro.from_matrix(RA).as_rotvec()+.01,-1,0,4,Ro.from_matrix(RB).as_rotvec()+.01,1,0,4,y0]
    return least_squares(res,x0,args=(W,),max_nfev=4000,x_scale='jac')
if __name__=='__main__':
    for W in(84,88,91,94):
        s=solve(W);r=np.array([q[2:] for q in res(s.x,W,True)]);y=s.x[13:]*10
        print(W,'f',round(s.x[0]*1000),'rms',np.sqrt((r**2).mean()).round(2),'H',y[0].round(1),'t',y[1].round(1),'mount',y[2:5].round(1),'tab',y[5:8].round(1),'stub',y[8:11].round(1),'K',y[11:14].round(1),'cup floor',y[14].round(1),'tab t',y[15].round(1),'tilt',[np.degrees(np.arccos(abs(Ro.from_rotvec(s.x[k:k+3]).as_matrix()[2,2]))).round(1) for k in(1,7)],'dist',(s.x[[6,12]]*100).round())
        if W==91: np.save('pairR.npy',s.x);print(r.round(1).tolist()); J=s.jac;C=np.linalg.pinv(J.T@J);print('sd',(np.sqrt(np.diag(C))[13:]*10).round(1))
def ray(k,uv,x):
    R=Ro.from_rotvec(x[k:k+3]).as_matrix();t=x[k+3:k+6]*100;d=np.array([(uv[0]-800)/(x[0]*1000),(uv[1]-450)/(x[0]*1000),1.]);return -R.T@t,R.T@d
def onz(k,uv,z,x): o,d=ray(k,uv,x);return (o+d*(z-o[2])/d[2])
