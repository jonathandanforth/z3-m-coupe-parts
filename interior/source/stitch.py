"""Stitching and welts laid on a surface: small raised thread blocks and a cord along a path."""
from base import *
def cord(P,N,r=2.0,k=6,lift=.4):
    P=np.array(P,float); N=np.array(N,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=N-(N*T).sum(1)[:,None]*T; N/=np.linalg.norm(N,axis=1)[:,None]; B=np.cross(T,N)
    return polyloft([[tuple(p+n*lift+r*(math.cos(a)*n+math.sin(a)*b)) for a in np.linspace(0,2*np.pi,k,endpoint=False)] for p,n,b in zip(P,N,B)])
def resample(P,N,step):
    P=np.array(P,float); N=np.array(N,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=np.linspace(0,s[-1],max(2,int(s[-1]/step)+1)); f=lambda A:np.c_[[np.interp(q,s,A[:,i]) for i in range(3)]].T
    return f(P),f(N)
def stitches(P,N,off=0,pitch=7.2,ln=4.6,w=1.1,h=.9,sink=.35):
    """off: sideways distance from the path, in the surface"""
    P,N=resample(P,N,pitch); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; o=[]
    for p,n,t in zip(P,N,T):
        n=n-np.dot(n,t)*t; n/=np.linalg.norm(n); b=np.cross(t,n); c=p+b*off+n*(h/2-sink); o.append(Plane(origin=tuple(c),x_dir=tuple(t),z_dir=tuple(n))*Box(ln,w,h))
    return o
def onmesh(m,pts,d):
    """Drop points onto a mesh along d. Returns points and outward normals."""
    pts=np.array(pts,float); d=np.array(d,float); d/=np.linalg.norm(d); l,i,t=m.ray.intersects_location(pts-d*400,np.tile(d,(len(pts),1)),multiple_hits=False); o=np.argsort(i); return l[o],m.face_normals[t[o]]*np.sign(-(m.face_normals[t[o]]@d))[:,None]
def tess(s,tol=.3):
    import trimesh; v,f=s.tessellate(tol,.3); return trimesh.Trimesh([tuple(p) for p in v],f)
