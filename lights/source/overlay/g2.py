import sys; sys.path[:0]=['work/ov','work/w']
from newsurf import *
from newface import COVER
from shapely.geometry import Polygon,Point
from h2 import fair
import scipy.ndimage as nd
P0=fair(Polygon(COVER),3.); q=P0.exterior; L=q.length
t0=q.project(Point(273.5,508)); S_=np.arange(0,L,4.)
rows={}; IM={}
for LL,sd in (('z49a+z49b',-1),('z50b+z50a',1),('z17a',-1),('z17b',1)):
    r=[]
    for s_ in S_:
        a=np.array(q.interpolate(s_).coords[0]); b=np.array(q.interpolate((s_+1)%L).coords[0]); u=(b-a)/np.linalg.norm(b-a); n=np.array([-u[1],u[0]]); n=n if P0.contains(Point(*(a+n*.5))) else -n
        t=np.arange(-7,16,.1); g=np.zeros(len(t))
        for k in np.arange(-1.5,1.6,.5):
            pt=a+u*k+t[:,None]*n; 
            o=np.zeros(len(t))
            for nn in LL.split('+'):
                p,im=IM.setdefault(nn,None) or IM.__setitem__(nn,(lambda c:(c[0],np.asarray(c[1].convert('L'),float)))(cc(nn))) or IM[nn]
                uv=proj(p,np.c_[pt[:,0]*sd,Yn(pt[:,0],pt[:,1]),pt[:,1]]); v=nd.map_coordinates(im,[uv[:,1],uv[:,0]],order=1,cval=0); ok=(uv[:,0]>2)&(uv[:,0]<im.shape[1]-3)&(uv[:,1]>2)&(uv[:,1]<im.shape[0]-3); o=np.where((o==0)&ok,v,o)
            g+=o/7
        G=nd.gaussian_filter1d(g,6,order=1); i=np.argmax(np.where(t>-4,G,0)); r.append((t[i],G[i]))
    rows[LL]=np.array(r)
for i,s_ in enumerate(S_):
    a=q.interpolate(s_); print(round(a.x,1),round(a.y,1),*[f"{rows[k][i][0]:.1f}/{rows[k][i][1]*10:.0f}" for k in rows])
np.save('g2.npy',np.array([np.r_[q.interpolate(s_).coords[0],*[rows[k][i] for k in rows]] for i,s_ in enumerate(S_)]))
