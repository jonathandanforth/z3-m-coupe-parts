import sys;sys.path[:0]=['project/w/cad3','project/w/cad3/sheets','work']
import numpy as np,trimesh
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d
from sdfkit import *
unit=lambda v:np.array(v,float)/np.linalg.norm(v)
HW=unit((.7,.714,0));HF=unit((.714,-.7,0));HC=np.array((156.,446.,673.));HP=lambda x,y,z=0:HC+HF*x+HW*y+np.array((0,0,z))
P=np.vstack([np.load('work/hosein.npy'),HP(0,19,-19.4),HP(0,14.6,-19.4)])
s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];Q=CubicSpline(s,P)(np.linspace(0,s[-1],140));q0=Q.copy();Q=gaussian_filter1d(Q,3.2,axis=0,mode='nearest');Q[:4]=q0[:4];Q[-4:]=q0[-4:]
for _ in range(3):
    Q2=Q.copy();Q2[1:-1]=(Q[:-2]+2*Q[1:-1]+Q[2:])/4;Q2[:5]=Q[:5];Q2[-3:]=Q[-3:];Q=Q2
def ring(Q,ro,ri,n=44):
    T=np.gradient(Q,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];u=unit(np.cross(T[0],(0,0,1)));U=[u]
    for t in T[1:]:u=unit(u-t*(u@t));U.append(u)
    U=np.array(U);W=np.cross(T,U);a=np.linspace(0,2*np.pi,n,endpoint=False);R=lambda r:(Q[:,None]+np.asarray(r)[:,None,None]*(np.cos(a)[None,:,None]*U[:,None]+np.sin(a)[None,:,None]*W[:,None])).reshape(-1,3)
    k=len(Q);V=np.r_[R(ro),R(ri)];o=k*n;F=[]
    for j in range(n):
        b=(j+1)%n
        for i in range(k-1):p,q,r_,s_=i*n+j,i*n+b,(i+1)*n+j,(i+1)*n+b;F+=[(p,q,r_),(q,s_,r_),(o+p,o+r_,o+q),(o+q,o+r_,o+s_)]
        e=(k-1)*n;F+=[(j,o+j,b),(b,o+j,o+b),(e+j,e+b,o+e+j),(e+b,o+e+b,o+e+j)]
    m=trimesh.Trimesh(V,F,process=False);m.invert() if m.volume<0 else None;return m
d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))];f=np.clip((d-24)/14,0,1);f=f*f*(3-2*f)
m=ring(Q,13.3+(10.8-13.3)*f,10.9+(8.45-10.9)*f);k=np.linalg.norm(np.gradient(np.gradient(Q,d,axis=0),d,axis=0),axis=1);print('tightest bend',(1/k[4:-4].max()).round(1),m.is_watertight,m.bounds.round(0).tolist(),round(d[-1]))
save(m,'heater-hose-in',12500,fine=30000)
