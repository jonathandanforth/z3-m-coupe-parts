"""Fair height fields: minimum-bending surface through measured curves, creases allowed."""
import numpy as np,scipy.sparse as sp
from scipy.sparse.linalg import spsolve
from scipy.interpolate import RectBivariateSpline
from geo import *
class HF:
    def __init__(s,ang,xr,qr,h=4.):
        a=np.radians(ang); s.D=np.array([0,np.sin(a),np.cos(a)]); s.Q=np.array([0,-np.cos(a),np.sin(a)])
        s.x=np.arange(xr[0],xr[1]+h/2,h); s.q=np.arange(qr[0],qr[1]+h/2,h); s.h=h; s.P=[];s.W=[];s.cr=[]
    def to(s,P): P=np.asarray(P,float); return P[...,0],P@s.Q,P@s.D
    def add(s,P,sig=1.): P=np.atleast_2d(P); s.P.append(P); s.W.append(np.full(len(P),1/np.broadcast_to(sig,len(P)).astype(float)))
    def crease(s,P,r=6,w=.03): s.cr.append((np.atleast_2d(P),r,w))
    def solve(s,lam=1.):
        nx,nq=len(s.x),len(s.q); I=lambda i,j:i*nq+j; g=np.ones((nx,nq)); X,Qq=np.meshgrid(s.x,s.q,indexing='ij')
        for P,r,w in s.cr:
            a,b,_=s.to(P); d=np.min(np.hypot(X[...,None]-a,Qq[...,None]-b),-1); g=np.where(d<r,w,g)
        ii,jj=np.meshgrid(np.arange(nx),np.arange(nq),indexing='ij'); R=[];n=0;rows=[];cols=[];vals=[]
        def put(i,j,st,k):
            nonlocal n; m=i.size; r=np.arange(n,n+m); w=np.sqrt(g[i,j]).ravel()*k*lam
            for di,dj,c in st: rows.append(r);cols.append(I(i+di,j+dj).ravel());vals.append(c*w)
            n+=m
        put(ii[1:-1],jj[1:-1],[(-1,0,1),(0,0,-2),(1,0,1)],1); put(ii[:,1:-1],jj[:,1:-1],[(0,-1,1),(0,0,-2),(0,1,1)],1)
        put(ii[1:-1,1:-1],jj[1:-1,1:-1],[(1,1,.25),(-1,-1,.25),(1,-1,-.25),(-1,1,-.25)],2**.5)
        P=np.vstack(s.P);W=np.hstack(s.W); a,b,h=s.to(P); u=(a-s.x[0])/s.h; v=(b-s.q[0])/s.h; ok=(u>=0)&(u<nx-1)&(v>=0)&(v<nq-1); u,v,h,W=u[ok],v[ok],h[ok],W[ok]*.6; i=u.astype(int);j=v.astype(int);fu=u-i;fv=v-j; r=np.arange(n,n+len(u))
        for di,dj,c in((0,0,(1-fu)*(1-fv)),(1,0,fu*(1-fv)),(0,1,(1-fu)*fv),(1,1,fu*fv)): rows.append(r);cols.append(I(i+di,j+dj));vals.append(c*W)
        rhs=np.zeros(n+len(u)); rhs[n:]=h*W; A=sp.csr_matrix((np.hstack(vals),(np.hstack(rows),np.hstack(cols))),(n+len(u),nx*nq)); s.H=spsolve((A.T@A+1e-9*sp.eye(nx*nq)).tocsc(),A.T@rhs).reshape(nx,nq)
        s.f=RectBivariateSpline(s.x,s.q,s.H,s=0); s.res=(s.f.ev(a[ok],b[ok])-h); return s
    def ev(s,x,q,off=0.):
        x=np.asarray(x,float);q=np.asarray(q,float);h=s.f.ev(x,q); P=np.stack([x,0*x,0*x],-1)+q[...,None]*s.Q+h[...,None]*s.D
        if np.any(off):
            a,b=s.f.ev(x,q,dx=1),s.f.ev(x,q,dy=1); n=np.stack([-a,0*a,0*a],-1)-b[...,None]*s.Q+s.D; P=P+off*n/np.linalg.norm(n,axis=-1,keepdims=True)
        return P
    def lift(s,P): a,b,_=s.to(P); return s.ev(a,b)     # drop points onto the surface along D
    def hit(s,uv,t0=700,t1=2400): # camera ray against the surface, first hit
        uv=np.atleast_2d(np.asarray(uv,float)); d=ray(uv); t=np.arange(t0,t1,3.); P=C+d[:,None]*t[:,None]; a,b,h=s.to(P); g=h-s.f.ev(np.clip(a,s.x[0],s.x[-1]),np.clip(b,s.q[0],s.q[-1])); g=np.where((a<s.x[0])|(a>s.x[-1])|(b<s.q[0])|(b>s.q[-1]),1e3,g)
        k=np.argmax(g<0,1); k=np.maximum(k,1); r=np.arange(len(uv)); g0,g1=g[r,k-1],g[r,k]; tt=t[k-1]+3*g0/(g0-g1); return C+d*tt[:,None],(g<0).any(1)
def pw(tab): t=np.array(tab,float); return lambda x:np.interp(x,t[:,0],t[:,1])
def pts(rows,n=60):
    """rows of (u,v,'y'|'z'|'x',value): densify in the image, interpolate the depth value, back-project"""
    uv=np.array([r[:2] for r in rows],float); s=np.r_[0,np.cumsum(np.hypot(*np.diff(uv,axis=0).T))]; t=np.linspace(0,s[-1],n)
    if len(uv)>3: q=interp1d(s,uv,axis=0,kind='cubic')(t)
    else: q=np.c_[np.interp(t,s,uv[:,0]),np.interp(t,s,uv[:,1])]
    val=np.interp(t,s,[r[3] for r in rows]); return on(q,**{rows[0][2]:val})
