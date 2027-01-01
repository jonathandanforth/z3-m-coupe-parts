import sys;sys.path.insert(0,'work')
import bund as B,numpy as np
from bund import *
from scipy.spatial.transform import Rotation as Ro
import dbelt
from dbelt import front,rear,P0,ax
teeth=np.array([(1425,597),(1455,604),(1482,609),(1512,612),(1545,612),(1577,609),(1607,604),(1640,592)],float)
nX=len(N)*3
def prD(v,P):
    q=(np.asarray(P,float)-v[4:7])@Ro.from_rotvec(v[1:4]).as_matrix().T;x=q[...,:2]/q[...,2:];return v[0]*x*(1+v[7]*(x**2).sum(-1,keepdims=True))+(1468+v[8]*100,713.5+v[9]*100)
def dist(px,p):
    A,Bb=p[:-1],p[1:];o=[]
    px=np.asarray(px)[:,None];E=Bb-A;t=np.clip(((px-A)*E).sum(-1)/((E**2).sum(-1)+1e-9),0,1);dd=px-A-t[...,None]*E;i=np.argmin((dd**2).sum(-1),1);dd=dd[np.arange(len(i)),i];return np.hypot(dd[:,0],dd[:,1])*np.sign(dd[:,1])
def un2(q):return [q[:8],q[8:16],q[16:26]],q[26:26+nX].reshape(-1,3),q[26+nX:]
def res(q,sl=2.27,wE=1.,rep=False,sc=(2.,2.5,4.)):
    C,X,e=un2(q);o=[]
    for k in range(3):
        I=[i for i,n in enumerate(N) if T[n][2+k] is not None];m=np.array([T[N[i]][2+k] for i in I])
        if k<2:v=C[k].copy();v[7]=0;p=pr(v,X[I],*WH[k])
        else:p=prD(C[2],X[I])
        o.append(((p-m)/sc[k]).ravel())
    o.append(((X-X0)/SG).ravel());v=C[2];o.append([v[7]*20,(v[0]-2300)/600,v[8]/.5,(v[9]+4.0)/.6])
    px,pz,R,h,cz,yt,Rt=e;F,U=ax(sl);d=[];c=lambda hh:dbelt.curve(px,pz,R,-6.,cz,70.6,F,U,hh)
    d+=[dist(front,prD(v,c(h+10.4)))/2.5,dist(rear,prD(v,c(h-10.4)))/2.5]
    th=np.linspace(np.pi+.3,2*np.pi-.3,90);P=np.array((-6.,yt,cz+(yt+250)*-.0396))+Rt*np.cos(th)[:,None]*np.array((1.,0,0))+Rt*np.sin(th)[:,None]*U
    d.append(dist(teeth,prD(v,P))/2.);eng=np.concatenate(d)
    if rep:return [np.sqrt((a**2).mean()) for a in o[:3]],[(a*2.).round(1) for a in d]
    return np.r_[np.concatenate(o),eng*wE,(R-69.6)/3,h/3.,(cz-348)/3.,(yt+240)/4.,(Rt-94.5)/4.,(px-189)/40,(pz-321)/40]
STARTS=[((-170,360,-530),0.)]
def solve(wE=1.,sl=2.27):
    best=None
    for e0,cy in(STARTS):
        d0=np.r_[2300+cy*50,lookb(e0,(0,-60,200)),e0,0.,0.,cy];q0=np.r_[np.r_[U0[:8] if len(U0)>7 else np.r_[U0,0]],L0[:8] if len(L0)>7 else np.r_[L0,0],d0,X0.ravel(),(189,321,69.6,0,350,-220,80)]
        s=least_squares(res,q0,x_scale='jac',loss='soft_l1',max_nfev=45,kwargs=dict(wE=wE,sl=sl));print('   start',e0,round(s.cost,1))
        if best is None or s.cost<best.cost:best=s
    return best
if __name__=='__main__':
    sl=float(sys.argv[1]);STARTS=[[((-170,360,-530),0.),((-200,600,-690),5.),((-150,200,-450),-3.)][int(sys.argv[2])]]
    s=solve(1.,sl);C,X,e=un2(s.x);print('slope',sl,'cost',round(s.cost,1),'f',C[2][0].round(),'eye',C[2][4:7].round(),'k',C[2][7].round(3),'c',(C[2][8:]*100).round());print('pump x z R h, crank z, tooth y, tooth R',e.round(1));a,b=res(s.x,sl,rep=True);print(a);[print(x) for x in b];np.save(f'work/dr4_{sl}_{sys.argv[2]}.npy',s.x)
