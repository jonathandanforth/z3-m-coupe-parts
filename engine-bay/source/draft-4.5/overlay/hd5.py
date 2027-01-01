import sys;sys.path.insert(0,'work')
from fr123 import *
from scipy.optimize import least_squares
c1=lambda x,y:np.array((x/3,640+y/3));c2=lambda x,y:np.array((380+x/1.8,180+y/1.8))
print('eyes',v1[3:].round(0),v2[3:].round(0))
t=np.linspace(0,2*np.pi,120)
def circ(p):
    C=p[:3];n=np.array((np.cos(p[3])*np.cos(p[4]),np.sin(p[3])*np.cos(p[4]),np.sin(p[4])));a=np.cross(n,(0,0,1.)) if abs(n[2])<.9 else np.cross(n,(1.,0,0));a/=np.linalg.norm(a);b=np.cross(n,a);return C+p[5]*(np.outer(np.cos(t),a)+np.outer(np.sin(t),b)),n
A=np.r_[c1(620,692),c1(742,735)];B=np.r_[c2(597,937),c2(673,1015)]
def r(p):
    X,n=circ(p);a=px(X);b=px(X,v2);return np.r_[a.min(0)-A[:2],a.max(0)-A[2:],b.min(0)-B[:2],b.max(0)-B[2:],(np.dot(n,np.array((-10.4,6.1,9))/15))*3]
S=[]
for az in np.radians([0,45,90,135,180]):
    for el in np.radians([-60,-20,20,60]):
        s=least_squares(r,[229,127,305,az,el,9]);S.append((s.cost,s.x))
S.sort(key=lambda a:a[0])
for c,x in S[:6]:print(round(c,2),x[:3].round(1),circ(x)[1].round(2),x[5].round(1))
