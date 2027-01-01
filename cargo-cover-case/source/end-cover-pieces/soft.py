import numpy as np
from scipy.optimize import least_squares
P=np.load('pts.npy')
w=np.load('W.npz')
def comb(z,k):  # smooth minimum with its own softness per face
    m=np.min(z,0);return m-np.log(np.exp(-(z-m)*1.).sum(0)) if 0 else m
def smin(a,b,r):  # round blend, radius-like width r (mm of height)
    h=np.clip(.5+.5*(b-a)/r,0,1);d=np.maximum(r-abs(a-b),0)/r;return np.minimum(a,b)-d**3*r/6.
def Zf(p,x,y):
    u=(x-50)/50;v=(y+70)/60
    roof=p[0]+p[1]*u+p[2]*v+p[3]*u*u+p[4]*v*v+p[5]*u*v
    side=p[6]+p[7]*u+p[8]*v+p[9]*u*v+p[10]*v*v+p[24]*u*u
    fr=p[11]+p[12]*u+p[13]*v+p[14]*u*u+p[15]*u*v+p[23]*v*v
    re=p[16]+p[17]*u+p[18]*(v)+p[19]*u*u
    return smin(smin(smin(roof,side,abs(p[20])),re,abs(p[22])),fr,abs(p[21]))
p0=np.r_[0.5,0,0,0,0,0,  0,-25,8,3,0,  60,-5,75,0,0,  40,0,-45,0, 15,20,15, 0,0]
from fa import P as AP
def fit(P,wt,p0):
    f=lambda p:np.r_[(Zf(p,P[:,0],P[:,1])-P[:,2])*wt,p[[3,4,5,10,14,15,19,23,24]]*.02]
    return least_squares(f,p0,loss='soft_l1',f_scale=.8,max_nfev=4000)
rear=np.array([(-.5,-12.8,-12.3),(3,-8.4,-13.9),(9.5,-6.7,-13.7),(21.8,-5.4,-14.2),(27.7,-3.2,-17.1),(33.5,0,-19.6),(41.9,-.8,-16.6),(50.6,-2.1,-13.7),(59.6,-4.2,-10.6),(67.8,-6.4,-8.1)])
A=np.vstack([P,rear]);wt=np.r_[np.ones(len(P)),np.full(len(rear),1.2)]
if __name__=='__main__':
    s=min((fit(A,wt,p0*np.r_[np.ones(20),[k,k,k],1,1]) for k in (.6,1,1.6)),key=lambda q:q.cost);p=s.x;np.save('soft.npy',p)
    r=Zf(p,A[:,0],A[:,1])-A[:,2];print('rms all %.2f'%np.sqrt((r**2).mean()),'p95 %.2f max %.1f'%(np.percentile(abs(r),95),abs(r).max()));print(p.round(2))
    for n,m in (('roof',(A[:,1]>-110)&(A[:,1]<-22)&(A[:,0]<50)),('side',(A[:,0]>65)&(A[:,1]>-120)),('front',A[:,1]<-125),('rear edge',np.arange(len(A))>=len(P))): print(n,'rms %.2f bias %.2f'%(np.sqrt((r[m]**2).mean()),r[m].mean()))
    print(r[-10:].round(1))
