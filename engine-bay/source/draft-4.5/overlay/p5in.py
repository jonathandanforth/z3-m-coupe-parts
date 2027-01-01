"""photo 5, intake manifold lying upside down: camera from port centres and the five inner stud holes (head face plane q = 83.9), ends left out as a check"""
import sys;sys.path.insert(0,'work')
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
f=1520.;PP=np.array((768,1024.));C0=np.array((-84,150.,268.))
c=lambda x,y:(260+x/1.8,940+y/1.8)
PT=[(143.4-91*i,268.) for i in range(6)];PX=[c(*a) for a in((200,258),(503,258),(803,260),(1108,261),(1422,263),(1751,264))]
ST=[(98,256.5),(6.5,278.5),(-84,256.5),(-175,278.5),(-266,256.5)];SX=[c(*a) for a in((346,225),(651,288),(955,225),(1263,292),(1585,229))]
EN=[(187.5,273.5),(-357.5,272.5)];EX=[c(55,272),c(1911,282)]
X=np.array([(u,83.9,h) for u,h in PT+ST],float);x=np.array(PX+SX)
def pj(p,Y):
    Y=Ro.from_rotvec(p[:3]).apply(np.atleast_2d(Y)-C0)+p[3:6];return PP+f*Y[:,:2]/Y[:,2:]
def solve(use=None):
    use=np.arange(len(X)) if use is None else use;best=None
    for e in(0,25,50):
        R=Ro.from_euler('x',e,degrees=True).as_matrix()@np.array([[-1,0,0],[0,0,1.],[0,1,0]])
        r=least_squares(lambda p:(pj(p,X[use])-x[use]).ravel(),np.r_[Ro.from_matrix(R).as_rotvec(),20,60,1100],x_scale=np.r_[.1,.1,.1,30,30,100])
        if r.x[5]>200 and (best is None or r.cost<best.cost):best=r
    return best
def on(px,ax,val,p):
    Rm=Ro.from_rotvec(p[:3]).as_matrix();d=np.r_[(np.array(px)-PP)/f,1]@Rm;o=-p[3:6]@Rm+C0;t=(val-o[ax])/d[ax];return (o+t*d).round(1)
if __name__=='__main__':
    s=solve();p=s.x;np.save('work/p5in.npy',p);print('err px',np.hypot(*(pj(p,X)-x).T).round(1),'dist',p[5].round(0));Rm=Ro.from_rotvec(p[:3]).as_matrix();print('view',Rm[2].round(2))
    for e in EX:print('end hole',on(e,1,83.9,p))
    print('port half length',on(c(97,258),1,83.9,p),on(c(305,258),1,83.9,p),'inner',on(c(110,258),1,83.9,p),on(c(292,258),1,83.9,p),'h',on(c(200,200),1,83.9,p),on(c(200,318),1,83.9,p))
    u=lambda a,b:(340+a/2,560+b/2)
    for n,q in dict(plenL=(75,430),plenR=(1855,430),endL2=(80,560),endR2=(1840,560),ribs1=(140,340),ribs11=(560,290),ribsb1=(1475,275),ribsb8=(1800,330),slotA=(1215,590),slotB=(1500,590),sensor=(1500,435),round_=(1578,325)).items():print(n,'q340',on(u(*q),1,340,p),'q300',on(u(*q),1,300,p))
