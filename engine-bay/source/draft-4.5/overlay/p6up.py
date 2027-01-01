"""photo 6, upper view of the upper timing case: camera from its four lower bolt lugs (known from the head's front rim, photo 2)"""
import sys;sys.path.insert(0,'work')
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
f=1520.;PP=np.array((768,1024.));C0=np.array((290,40,320.))
c2=lambda p:np.array(p)/2.6+np.array((320,730))
L=[(-128,343),(-97,304),(-54,295),(5,290.5)];uv=c2(np.array([(85,345),(235,375),(500,372),(818,358)],float))
X=np.array([(294.5,a,b) for a,b in L],float)
# further known: Ø80-ish cup on the camshaft axis: its left and right contour are symmetric about q 61.5
def pj(p,X):
    Y=Ro.from_rotvec(p[:3]).apply(np.atleast_2d(X)-C0)+p[3:6];return PP+f*Y[:,:2]/Y[:,2:]
def cup(p,r=40.,h=310.):
    a=np.linspace(0,2*np.pi,73);z=pj(p,np.c_[0*a+h,61.5+r*np.cos(a),342.3+r*np.sin(a)]);return z[:,0].min(),z[:,0].max(),z[:,1].max()
def solve(use=(0,1,2,3),wc=1.):
    R0=np.array([[0,1,0],[-1,0,0],[0,0,1.]]);best=None;use=list(use)
    for e in(10,20):
      for yw in(-20,0,20):
        R=Ro.from_euler('x',e,degrees=True).as_matrix()@Ro.from_euler('y',yw,degrees=True).as_matrix()@R0
        def fun(p):
            r=(pj(p[:6],X[use])-uv[use]).ravel();a,b,_=cup(p[:6],p[6]);return np.r_[r,wc*(a-638),wc*(b-792)]
        r=least_squares(fun,np.r_[Ro.from_matrix(R).as_rotvec(),-30,-120,700,40],x_scale=np.r_[.1,.1,.1,30,30,100,5])
        if r.x[5]>100 and (best is None or r.cost<best.cost):best=r
    return best
def ray(px,ax,val,p=None):
    p=np.load('work/p6up.npy') if p is None else p
    Rm=Ro.from_rotvec(p[:3]).as_matrix();d=np.r_[(np.array(px)-PP)/f,1]@Rm;o=-p[3:6]@Rm+C0;t=(val-o[ax])/d[ax];return (o+t*d).round(1)
if __name__=='__main__':
    for w in(0,1.):
        s=solve(wc=w);p=s.x[:6];print('w',w,'fit',round(s.cost,2),(pj(p,X)-uv).round(1).tolist(),'r',s.x[6].round(1),'cup',np.round(cup(p,s.x[6]),1));Rm=Ro.from_rotvec(p[:3]).as_matrix();print('elev',np.degrees(np.arcsin(-Rm[2,0])).round(1),'fwd',Rm[2].round(2),'dist',p[5].round(0))
    np.save('work/p6up.npy',p)
    for n,q in dict(plug1=(437,855),plug2=(508.5,854),bump1=(589,853),bump2=(687,855)).items():print(n,ray(q,0,294.5))
    for n,q in dict(cupL=(638,845),cupR=(792,845),domeL=(671,796),domeR=(753,796),cupfront=(709,811),web1=(647,770),web2=(772,766.5),webs=(535,845),bossL=(878,790),bossR=(930,790),bosst=(904,761)).items():print(n,'h342',ray(q,2,342.3),'h302',ray(q,2,302.3))
