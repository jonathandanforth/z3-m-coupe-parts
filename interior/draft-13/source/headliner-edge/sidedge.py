"""Headliner side edge over the door and the rear side window, draft 13.11: one smooth sweep. Lower edge read point by point from photo 0442 (camera solved on the roof edges) and 0484 (the other side), which agree within 6 mm; upper edge on the headliner."""
import sys; sys.path[:0]=['work/w/build','work/w/b1311']
import numpy as np, trimesh
from scipy.interpolate import UnivariateSpline as US, PchipInterpolator as Pc
import roofray as R, strips
from build123d import *; from surfmesh import fmesh
L=R.onx(R.LOW,R.XL); L[:,2]+=np.clip((L[:,1]-2080)/240,0,1.2)*3; L[:,1]+=np.interp(L[:,1],[1500,2000],[0,8.]);      # halfway to what photo 0484 shows on the other side
HL=trimesh.load('work/w/c13/all/headliner.stl'); Y0,Y1=1321.,2594.
# lower edge: front end as before (matches the photo within 1 mm), traced points, rear end runs into the rear pillar trim
f0=np.array([(584.5,1321,1103.6),(582.,1345,1115.5)]); r0=np.array([(528.,2530,1094.5),(526.,2594,1077.5)]); P=np.vstack([f0,L[:-1],r0]); w=np.r_[3,2,np.ones(len(L)-1),.7,2]
zl=US(P[:,1],P[:,2],w=w,s=len(P)*.5); xl=US(P[:,1],P[:,0],w=w,s=len(P)*.25); print('lower edge fit, worst z %.1f x %.1f'%(np.abs(zl(P[:,1])-P[:,2]).max(),np.abs(xl(P[:,1])-P[:,0]).max()))
old=trimesh.load('work/w/out/headliner_side_edge.stl')
def lin(y): v=np.array(HL.section([0,1,0],[0,min(max(y,1344),2588),0]).vertices); xo=v[:,0].max(); v=v[v[:,0]>xo-3]; return xo-4.,v[:,2].min()-.9
def otop(y): v=np.array(old.section([0,1,0],[0,y,0]).vertices); return v[v[:,2].argmax()][[0,2]]
ys=np.arange(1322,2593,18.); T=np.array([otop(y) for y in ys]); xt=US(ys,T[:,0],s=len(ys)*.03); zt=US(ys,T[:,1],s=len(ys)*.03); print('upper edge fit, worst x %.1f z %.1f'%(np.abs(xt(ys)-T[:,0]).max(),np.abs(zt(ys)-T[:,1]).max()))
TH=2.6; HOLLOW=5.; hh=Pc([1321,1400,1480,1700,2594],[11,9.5,8,8.5,9])
def sec(y,n=41,p=2.6):
    t=np.array([xt(y),zt(y)-.6]); b=np.array([xl(y),zl(y)]); D=b-t; ln=np.linalg.norm(D); u=D/ln; w=np.array([u[1],-u[0]]); w=w if w[0]<0 or w[1]<0 else -w
    s=.5-.5*np.cos(np.linspace(0,np.pi,n)); f=(1-np.abs(2*s-1)**p)**(1/p); f0=f; sm=lambda v:(lambda q:q*q*(3-2*q))(np.clip(v,0,1)); f=f-HOLLOW/hh(y)*sm((y-1543)/20)*sm((1832-y)/20)*sm((s-.1)/.14)*sm((.97-s)/.16)      # hollow for the grab handle, or the two caps on the driver's side
    A=t+np.outer(s*ln,u)+np.outer(hh(y)*f,w); si=TH/ln+s*(1-2*TH/ln); B=t+np.outer(si*ln,u)+np.outer(hh(y)*f-TH*f0,w); return A,B
Y=np.r_[np.linspace(Y0,1440,12)[:-1],np.linspace(1440,1535,7),np.arange(1540,1840,4.),np.linspace(1850,Y1,26)]
def grids(ys): 
    G=[sec(y) for y in ys]; return tuple(np.array([np.c_[g[k][:,0],np.full(len(g[k]),y),g[k][:,1]] for g,y in zip(G,ys)]) for k in(0,1))
if __name__=='__main__':
    A,B=grids(Y); s=strips.thin(A,B,[(0,40)]); print(s.is_valid,s.volume)
    m=fmesh(s,.06,.2); q=m.copy(); q.merge_vertices(digits_vertex=5); print(q.is_watertight,len(q.faces),round(q.volume)); m.export('new/headliner_side_edge_t.stl'); export_step(s,'sidedge0.step')
