"""photo 3, top of the block. deck frame: x forward (bore 1 at 0, bore i at -91 i), y to the intake side, z up from the gasket"""
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
PP=np.array((471.,1024.))
def proj(P,p):
    f=p[0];R=Ro.from_rotvec(p[1:4]).as_matrix();c=(np.atleast_2d(P)-p[4:7])@R.T;return np.c_[c[:,0]/c[:,2],c[:,1]/c[:,2]]*f+PP
# bore: left x, right x, top y, bottom y
E={0:(720,854,908.5,1034.5),1:(586,718,911.5,1036),2:(458,579,914,1039),3:(327,452,917,1040.5),4:(194.5,321,919,1042.5),5:(62.5,193,921.5,1043.5)}
TU={0:(910,848),1:(756,851),2:(600,855),3:(446,858),4:(292,862),5:(141,864)};BU={0:(846,913),1:(712,912),2:(581,913),3:(453,917),4:(325,922),5:(196,923),6:(72,924)}
TL={1:(774,995),2:(608,998),3:(446,999),4:(286,1003),5:(125,1006)};BL={0:(863,1032),1:(727,1032),2:(589,1035),3:(453,1036),4:(321,1038),5:(187,1041),6:(53,1042)}
t=np.linspace(0,2*np.pi,180,endpoint=False)
def res(v,full=False):
    p=v[:7];r,qu,ql,hs=v[7:11];xu0,xu6,xl0,xl6=v[11:15];o=[]
    for i,(a,b,c,d) in E.items():
        q=proj(np.c_[-91*i+r*np.cos(t),r*np.sin(t),0*t],p);o+=[q[:,0].min()-a,q[:,0].max()-b,q[:,1].min()-c,q[:,1].max()-d]
    X=lambda i,a,b:a if i==0 else b if i==6 else 45.5-91*i
    for B,T,q,a,b in((BU,TU,qu,xu0,xu6),(BL,TL,ql,xl0,xl6)):
        for i,w in B.items():o+=list((proj([X(i,a,b),q,0],p)[0]-w)*.6)
        for i,w in T.items():o+=list((proj([X(i,a,b),q,hs],p)[0]-w)*.8)
    return np.array(o)
def start(f):
    Z=f/1.43;R0=np.array([[1,0,0],[0,-1,0],[0,0,-1.]]);c=np.array((-227.,0,0));return np.r_[f,Ro.from_matrix(R0).as_rotvec(),c+(0,-30,Z),43.7,46,-46,130,45,-500,50,-505]
if __name__=='__main__':
    best=None
    for f in(650,800,1000):
        s=least_squares(res,start(f),x_scale=np.r_[100,.05,.05,.05,50,50,50,1,3,3,10,5,5,5,5],loss='soft_l1',f_scale=1.5,max_nfev=300)
        print(f,s.cost,s.x.round(2).tolist())
        if best is None or s.cost<best.cost:best=s
    np.save('work/cam3.npy',best.x);r=res(best.x);print('bores',r[:24].reshape(6,4).round(1).tolist());print('studs',r[24:].reshape(-1,2).round(1).tolist())
