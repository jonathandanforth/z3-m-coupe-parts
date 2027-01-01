"new outline of the cover from g2.npy: four photos, each first moved so that its top and outer edges sit on the outline"
import numpy as np,sys
sys.path[:0]=["work/w","work/w/src31"]
import types; N=types.SimpleNamespace(**{k:v for k,v in __import__("importlib").import_module("newface_d3").__dict__.items()})
from shapely.geometry import Polygon,Point
from scipy.ndimage import gaussian_filter1d as g1
from h2 import fair
D=np.load('work/ov/g2.npy'); P0=fair(Polygon(N.COVER),3.); q=P0.exterior
xy=D[:,:2]; T=D[:,2::2]; A=[]
for k in range(4):
    top=(xy[:,1]>609)&(xy[:,0]>400)&(xy[:,0]<690); ou=(xy[:,0]>704)&(xy[:,1]<600)&(xy[:,1]>545); dz=-np.median(T[top,k]); dx=-np.median(T[ou,k]); d=.5
    n=[]
    for x,y in xy:
        s=q.project(Point(x,y)); a=np.array(q.interpolate(s).coords[0]); b=np.array(q.interpolate((s+1)%q.length).coords[0]); u=(b-a)/np.linalg.norm(b-a); m=np.array([-u[1],u[0]]); n.append(m if P0.contains(Point(*(a+m*.5))) else -m)
    n=np.array(n); A.append(T[:,k]-(n@np.array([dx,dz]))); print('view',k,'shift',dx.round(2),dz.round(2))
A=np.array(A).T
for i in range(2,34,2): print(xy[i].round(1),A[i].round(1),'mean',A[i].mean().round(1),'sd',A[i].std().round(1))
i=np.arange(1,34); m=A[i].mean(1); b=(xy[i,0]>309)&(xy[i,0]<323); m[b]=A[i][b][:,2:].mean(1)-.35   # there two photos show the round lens rim, not the edge
t=g1(np.r_[m,0*m[:8]],2.)[:len(i)]
sx=xy[i,0]; f=lambda x,z:np.where((np.asarray(z)>508.2)&(np.asarray(x)<395),np.interp(x,np.r_[273.5,sx[1:],385,395],np.r_[0,t[1:],t[-1]*.5,0]),0.)
o=[]; n0=n
for s in np.arange(0,q.length,1.):
    a=np.array(q.interpolate(s).coords[0]); b=np.array(q.interpolate((s+1)%q.length).coords[0]); u=(b-a)/np.linalg.norm(b-a); m=np.array([-u[1],u[0]]); m=m if P0.contains(Point(*(a+m*.5))) else -m
    d=float(f(a[0],a[1])) if m[1]<0 else 0.
    if a[1]>600: d-=1.*np.interp(a[0],[500,600,655,695],[0,1,1,0])
    o.append(a+m*max(d,-9))
# keep the old exact points where nothing moves
new=Polygon(o).buffer(0); print(new.is_valid,new.area,P0.area)
c=new.exterior.simplify(.06); pts=[(round(x,2),round(y,2)) for x,y in c.coords[:-1]]; print(len(pts)); print(pts)
np.save('ncov.npy',np.array(pts))
from shapely.geometry import LineString
h=LineString(N.HOOD_EDGE)
for x,z in pts:
    if x<420 and z>512: print((x,z),'gap to hood',round(h.distance(Point(x,z)),1),end='; ')
