"""return hose of the coolant tank on a free way round the engine's front (found by a search round all parts), and the branch of the water pipe it goes to"""
import sys;sys.path[:0]=['project/w/cad3/sheets','work']
import numpy as np,trimesh
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d
from sdfkit import *
from ef2 import W,Fw,Q,H
from pipe5 import sweep
G=np.load('work/way1.npy');unit=lambda v:np.array(v,float)/np.linalg.norm(v)
C=np.ravel(W(162.,114.,201.));n=unit(np.array((30,-108,526.))-C);n=unit(n-Fw*(n@Fw));E=C+n*40
P=[np.array((-296,-284,465.6)),np.array((-296,-283,445.)),np.array((-296.,-282.5,430.))]+[p for p in G[3:] if np.linalg.norm(p-(E+n*34))>75 and np.linalg.norm(p-C)>120 and p[2]<425]+[E+n*34,E+n*17,E]
P=np.array(P);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];t=np.linspace(0,s[-1],320);q=np.c_[tuple(np.interp(t,s,P[:,k]) for k in range(3))]
R=gaussian_filter1d(q,13.,axis=0,mode='nearest');w=np.clip(np.minimum(t-14,s[-1]-14-t)/45,0,1)[:,None];w=w*w*(3-2*w);c=q*(1-w)+R*w
import pickle;lo,h,nn,D=pickle.load(open('work/free.pkl','rb'));from scipy.ndimage import map_coordinates as mc
Ds=__import__('scipy.ndimage',fromlist=['x']).gaussian_filter(D,1.);gr=np.gradient(Ds,h)
for it in range(900):
    x=((c-lo)/h).T;v=mc(Ds,x,order=1);g=np.c_[tuple(mc(z,x,order=1) for z in gr)];g/=np.linalg.norm(g,axis=1)[:,None]+1e-6;f=np.clip(19.5-v,0,6)[:,None]*g*.25;f[:18]=0;f[-26:]=0
    d=c+f;e=d.copy();e[1:-1]=(d[:-2]+2*d[1:-1]+d[2:])/4;e[2:-2]=.5*e[2:-2]+.5*(-d[:-4]+4*d[1:-3]+10*d[2:-2]+4*d[3:-1]-d[4:])/16;e[:12]=c[:12];e[-12:]=c[-12:];c=e
a=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))];k=np.linalg.norm(np.gradient(np.gradient(c,a,axis=0),a,axis=0),axis=1);j=np.argsort(-k[5:-5])[:1]+5;print('at',c[j].round(0).tolist(),'n',n.round(2),'E',E.round(0));print('length',round(a[-1]),'tightest bend',round(1/k[5:-5].max(),1))
import pickle;lo,h,nn,D=pickle.load(open('work/free.pkl','rb'));i=np.round((c-lo)/h).astype(int);r=D[i[:,0],i[:,1],i[:,2]];print('least room',r[12:-24].min().round(1),c[12+r[12:-24].argmin()].round(0))
ext=lambda c,e:np.vstack([c[0]-unit(c[1]-c[0])*e,c,c[-1]+unit(c[-1]-c[-2])*e])
m=unman(man(sweep(c,15.4,48))-man(sweep(ext(c,3),12.7,48)));print(m.is_watertight,m.bounds.round(0).tolist());save(m,'expansion-tank-return-hose',16000,fine=36000)
Z=np.eye(4)[:3]
def rev(p,d,prof):
    T=np.eye(4)[:3];T[:3,:3]=trimesh.geometry.align_vectors((0,0,1),d)[:3,:3];T[:,3]=p;K=M.CrossSection([np.array(prof,float)]);K=K if K.area()>0 else M.CrossSection([np.array(prof[::-1],float)]);return K.revolve(64).transform(T)
pipe=man(trimesh.load('work/n45/fine/heater-return-pipe.stl'))
b=rev(C,n,[(0,0),(12.6,0),(12.6,44),(12.65,60),(13.1,61),(13.1,63),(12.6,64.5),(0,64.5)])-rev(C-n*2,n,[(0,0),(10.8,0),(10.8,80),(0,80)])
b=b-man(trimesh.convex.convex_hull(pipe.to_mesh().vert_properties[:,:3])) if 0 else b-pipe
ax=Fw;b=b-man(trimesh.creation.cylinder(12.2,140,sections=64,transform=trimesh.geometry.align_vectors((0,0,1),ax)).apply_translation(C));m=big(unman(b));print('branch',m.is_watertight,m.bounds.round(0).tolist(),round(m.volume/1e3,1));save(m,'heater-return-pipe-branch',6000,fine=12000)
bs=trimesh.load('project/w/d3/stl/expansion-tank-return-hose-clamps.stl').split();cl=[]
top=lambda b:b.bounds.mean(0)[0]<-200
hx=[b for b in bs if not top(b)];base=[b for b in bs if top(b)]
o=np.array((-34,-190,617.)),np.array((-20,-142,597.)),np.array((-6,-139.5,577.));d0=unit(o[1]-o[2]);p0=o[2]+d0*8;T=trimesh.geometry.align_vectors(d0,n)[:3,:3]
for b in hx:b=b.copy();b.vertices=(b.vertices-p0)@T.T+E+n*9;base.append(b)
z=trimesh.util.concatenate(base);print('clamps',len(bs),z.is_watertight,z.bounds.round(0).tolist());z.export('work/n45/expansion-tank-return-hose-clamps.stl');z.export('work/n45/fine/expansion-tank-return-hose-clamps.stl')
