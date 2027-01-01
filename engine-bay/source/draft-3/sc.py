"""parts drawn on a view frame of the scan: x right, y up, z toward the viewer"""
import sys;sys.path.append('/home/user/w/s2')
from hlp import *
from fld import grid
class VF:
    """view frame; same axes as the scan views (obl.py)"""
    def __init__(s,o,n,u):
        n=unit(n);u=np.array(u,float);u=unit(u-n*(u@n));s.o=np.array(o,float);s.n=n;s.u=u;s.v=np.cross(n,u);s.pl=cq.Plane(origin=tuple(s.o),xDir=tuple(u),normal=tuple(n))
    def P(s,x,y,z):return s.o+x*s.u+y*s.v+z*s.n
    def put(s,w):return cq.Workplane(obj=w.val().moved(s.pl.location))
    def grid(s,lim,**k):return grid(s.o,s.n,s.u,lim,**k)
    def sheet(s,P,outer,holes,t):return s.put(patchsheet(P,[tuple(map(float,p)) for p in outer],[[tuple(map(float,q)) for q in h] for h in holes],t))
    def wp(s,z=0):return cq.Workplane(cq.Plane(origin=tuple(s.P(0,0,z)),xDir=tuple(s.u),normal=tuple(s.n)))
    def poly(s,p,z0,z1,r=0):
        p=[tuple(map(float,q)) for q in p];p=rnd(p,r) if r else p;return s.wp(z0).polyline(p).close().extrude(z1-z0)
    def cyl(s,x,y,z0,z1,r,r2=None):return cyl(s.P(x,y,z0),s.n,z1-z0,r,r2)
    def path(s,p):return [tuple(s.P(*q)) for q in p]
def zat(P,x,y):
    i=np.interp(y,P[:,0,1],range(P.shape[0]));j=np.interp(x,P[0,:,0],range(P.shape[1]));a,b=int(i),int(j);a=min(a,P.shape[0]-2);b=min(b,P.shape[1]-2);f,g=i-a,j-b;Z=P[...,2];return float((Z[a,b]*(1-g)+Z[a,b+1]*g)*(1-f)+(Z[a+1,b]*(1-g)+Z[a+1,b+1]*g)*f)
def over(P,line,h=0):return [(x,y,zat(P,x,y)+h) for x,y in line]
def smo(poly,n=80,closed=True):
    """smooth closed curve through points"""
    from scipy.interpolate import splprep,splev
    a=np.array(poly+poly[:1] if closed else poly,float);t,_=splprep(a.T,s=0,per=closed,k=3);q=np.array(splev(np.linspace(0,1,n,endpoint=not closed),t)).T;return [tuple(p) for p in q]
def compound(o):return cq.Workplane(obj=cq.Compound.makeCompound([w.val() if hasattr(w,'val') else w for w in o]))
