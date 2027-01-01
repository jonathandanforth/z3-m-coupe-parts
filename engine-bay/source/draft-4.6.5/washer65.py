"""4.6.5: washer hoses under the hood, from the hinge on the right to both nozzles. Nozzles measured by the master thread (bay heights = master + 10); the way of the hose follows the underside of the hood and its lining and is an estimate."""
import sys,os;sys.path[:0]=['project/w/cad3','project/w/cad3/sheets','work']
import numpy as np,trimesh,cadquery as cq
from p3_zg import barb,elbow,unit,big,compound,fuse,rbox,cut,bore,P3
from p3_zr import rev as rev2
S='m-coupe-master/for-other-threads-2027-01-01/engine-bay/'
H=[trimesh.load(S+n+'.stl') for n in('f_hood_inner','f_hood_mat')]
for t in H: t.apply_translation([0,0,10])
def low(x,y,r=4.5):
    """underside of hood and lining round (x,y)"""
    o=[]
    for dx,dy in((0,0),(r,0),(-r,0),(0,r),(0,-r)):
        for t in H:
            l,_,_=t.ray.intersects_location([[x+dx,y+dy,700.]],[[0,0,1.]])
            if len(l): o.append(l[:,2].min())
    return min(o) if o else None
NZ={'left':np.array([277.5,360.5,842.]),'right':np.array([-277.5,360.5,842.])}   # lower end of the nozzle
def line(pts,gap=4.6,n=26,wd=2):
    """a smooth way through (x,y) points, hanging under the hood by gap"""
    from scipy.interpolate import CubicSpline,make_interp_spline
    p=np.array([(x,y) for x,y in pts],float);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];q=np.linspace(0,s[-1],n);c=CubicSpline(s,p)(q) if len(p)>2 else np.c_[np.interp(q,s,p[:,0]),np.interp(q,s,p[:,1])]
    z=np.array([low(*a) or np.nan for a in c]);ok=~np.isnan(z);z=np.interp(q,q[ok],z[ok])
    k=np.array([min(z[max(0,i-wd):i+wd+1]) for i in range(n)]);k=np.convolve(np.r_[k[0],k[0],k,k[-1],k[-1]],[.1,.2,.4,.2,.1],'valid');return np.c_[c,k-gap]
def tube(pts,ro=3.9,ri=3.12):
    V=cq.Vector;q=[V(*map(float,p)) for p in pts]
    e=cq.Edge.makeSpline(q) if len(q)>2 else cq.Edge.makeLine(*q);w=cq.Wire.assembleEdges([e]);d=e.tangentAt(0)
    c=lambda r:cq.Wire.makeCircle(r,q[0],d)
    for fr in(False,True):
        try:
            h=cq.Solid.sweep(c(ro),[c(ri)],w,True,fr)
            if h.isValid() and h.Volume()>50: return h
        except Exception: pass
    print('sweep failed',[tuple(round(v) for v in p) for p in pts]);return None

def tmesh(pts,ro=3.9,ri=3.12,step=5.,ns=16):
    """smooth tube for the picture files: even rings along the same spline"""
    from scipy.interpolate import CubicSpline
    p=np.asarray(pts,float);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];n=max(3,int(s[-1]/step)+1);q=np.linspace(0,s[-1],n)
    c=CubicSpline(s,p)(q) if len(p)>2 else np.c_[[np.interp(q,s,p[:,k]) for k in range(3)]].T;t=np.gradient(c,axis=0);t/=np.linalg.norm(t,axis=1)[:,None]
    u=np.cross(t[0],[0,0,1.]);u/=np.linalg.norm(u);R=[]
    for i in range(n): u=u-t[i]*(u@t[i]);u/=np.linalg.norm(u);R.append((u.copy(),np.cross(t[i],u)))
    a=np.linspace(0,2*np.pi,ns,endpoint=False);V=np.array([[c[i]+r*(np.cos(k)*R[i][0]+np.sin(k)*R[i][1]) for k in a] for r in(ro,ri) for i in range(n)]).reshape(-1,3);F=[]
    I=lambda g,i,k:(g*n+i)*ns+k%ns
    for g in(0,1):
        for i in range(n-1):
            for k in range(ns):
                f=[(I(g,i,k),I(g,i+1,k),I(g,i+1,k+1)),(I(g,i,k),I(g,i+1,k+1),I(g,i,k+1))];F+=f if g==0 else [x[::-1] for x in f]
    for i in(0,n-1):
        for k in range(ns):
            f=[(I(0,i,k),I(0,i,k+1),I(1,i,k+1)),(I(0,i,k),I(1,i,k+1),I(1,i,k))];F+=f if i==0 else [x[::-1] for x in f]
    m=trimesh.Trimesh(V,F,process=False)
    if m.volume<0:m.invert()
    return m
