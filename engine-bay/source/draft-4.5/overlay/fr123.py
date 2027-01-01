"""photos 1, 2, 3 to the engine frame loc of ef2 (joint solve bund123.npy)"""
import sys;sys.path.insert(0,'work')
from bund123 import *
from bund123 import _p
import fr12 as OLD
_s=np.load('work/bund123.npy');f,v1,v2,pt,pl,X,G=un3(_s)
def px(E,v=v1):return pj(v,f,np.atleast_2d(np.asarray(E,float)))
def ray(uv,v):
    uv=np.atleast_2d(np.array(uv,float));R=Ro.from_rotvec(v[:3]).as_matrix();d=np.c_[(uv-(W/2,H/2))/f,np.ones(len(uv))]@R;return v[3:],d/np.linalg.norm(d,axis=1)[:,None]
def ray3(uv):
    p=p3;uv=np.atleast_2d(np.array(uv,float));R=Ro.from_rotvec(p[1:4]).as_matrix();d=np.c_[(uv-cam3.PP)/p[0],np.ones(len(uv))]@R;return p[4:7]+(U0,0,H0),d/np.linalg.norm(d,axis=1)[:,None]
def onpl(uv,p0,n,v=v1):
    a,d=ray(uv,v) if v is not None else ray3(uv);n=np.array(n,float);return a+d*(((np.array(p0,float)-a)@n)/(d@n))[:,None]
def tri(*obs):
    "obs: (uv,cam) with cam v1, v2 or None for photo 3"
    A=np.zeros((3,3));b=np.zeros(3);L=[]
    for uv,v in obs:
        a,d=ray([uv],v) if v is not None else ray3([uv]);d=d[0];M=np.eye(3)-np.outer(d,d);A+=M;b+=M@a;L.append((a,d))
    x=np.linalg.solve(A,b);return x,[round(float(np.linalg.norm(np.cross(x-a,d))),1) for a,d in L]
def old1(u,h,q=88,sl=0.):return OLD.px([[u,q+sl*h,h]],OLD.v1)[0]    # reading in an old flat view back to a photo 1 pixel
if __name__=='__main__':
    T=lambda n,*o:print('%-18s'%n,tri(*o)[0].round(1),tri(*o)[1])
    T('filler ring',(old1(77,438,122),v1),((883,232),v2))
    T('cover bolt mid',(old1(-13,366,122),v1),((1131,415),v2));T('cover bolt 3',(old1(-203,367,122),v1),((1322,388),v2));T('cover bolt rear',(old1(-374,369,122),v1),((1437,371),v2))
    T('vent pipe end',(old1(252,358,122),v1),((880,470),v2));T('stud between 2 3',(old1(12,290,122),v1),((985,705),v2))
