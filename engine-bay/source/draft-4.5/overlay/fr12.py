"""photo 1/2 pixels to the engine frame used by the model: u forward (loc of ef2, port 1 at 143.5), q to the intake side, h up"""
import sys;sys.path.insert(0,'work')
from bund12 import *
_p=np.load('work/bund12.npy');f,v1,v2,pl,cr,X=un(_p)
Z=np.array((-92.2,-284.0,np.radians(6.0),1.009));U1=143.5
def eng(P):
    P=np.atleast_2d(np.asarray(P,float));d=P[:,1:]-Z[:2];c,s=np.cos(Z[2]),np.sin(Z[2]);return np.c_[P[:,0]*1.0+U1,Z[3]*(d[:,0]*c+d[:,1]*s),Z[3]*(d[:,1]*c-d[:,0]*s)]
def back(E):
    E=np.atleast_2d(np.asarray(E,float));c,s=np.cos(Z[2]),np.sin(Z[2]);q,h=E[:,1]/Z[3],E[:,2]/Z[3];return np.c_[E[:,0]-U1,q*c-h*s+Z[0],q*s+h*c+Z[1]]
def px(E,v=v1):return pj(v,f,back(E))
def ray(uv,v):
    R=Ro.from_rotvec(v[:3]).as_matrix();d=np.c_[(np.atleast_2d(np.array(uv,float))-(W/2,H/2))/f,np.ones(len(np.atleast_2d(uv)))]@R;a=eng(v[3:])[0];b=eng(v[3:]+d);return a,b-a
def onpl(uv,p0,n,v=v1):
    """point where the view through a pixel meets a plane given in engine coordinates"""
    a,d=ray(uv,v);n=np.array(n,float);return a+d*(((np.array(p0,float)-a)@n)/(d@n))[:,None]
FLG=eng([[-20.5,34.7,-145.5],[-38.4,34.7,-235.8],[37.3,35.8,-226.6]]);nF=np.cross(FLG[1]-FLG[0],FLG[2]-FLG[0]);nF/=np.linalg.norm(nF);nF*=np.sign(nF[1])
def boss(uv):return onpl(uv,FLG[0],nF)            # machined plane of the mount bosses and the filter flange
if __name__=='__main__':
    print('flange normal',nF.round(3));print('ports',eng([(-91*i,0,0) for i in range(6)]).round(1).tolist())
    for k,x in zip(N,X):print(k,eng(x).round(1).tolist())
    C=lambda pts:[F(*p) for p in pts]
    print('flange outline',boss(C([(168,775),(330,773),(350,795),(365,830),(395,980),(413,1000),(395,1015),(215,990),(190,985),(175,870)])).round(1).tolist())
    print('window A',boss(C([(196,850),(255,802),(318,802),(345,850),(362,880),(360,905),(343,920),(322,905),(300,870),(196,866)])).round(1).tolist())
    print('window B',boss(C([(203,893),(278,893),(292,908),(278,922),(240,925),(222,942),(205,935)])).round(1).tolist())
    print('window C',boss(C([(258,945),(360,945),(374,960),(360,975),(262,975),(246,960)])).round(1).tolist())
