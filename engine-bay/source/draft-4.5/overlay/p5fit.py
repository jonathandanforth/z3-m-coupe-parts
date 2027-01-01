import sys;sys.path.insert(0,'work')
import numpy as np,trimesh
from p5in import *
from ef2 import loc
from scipy.optimize import least_squares
import p5in
m=trimesh.load('work/n45/intake-manifold.stl');V=loc(m.vertices);far=V[(V[:,1]>300)];run=V[(V[:,1]>120)&(V[:,1]<290)&(V[:,2]>330)]
p0=np.load('work/p5in.npy')
def res(p,w=1.,ends=True):
    a=(pj(p,X)-x).ravel()/2
    P=pj(p,far);e=[(P[:,0].min()-372)/6,(P[:,0].max()-1268)/6,(P[:,1].min()-701)/6]
    r=pj(p,run)[:,1].max();fl=pj(p,np.array([(u,83.9,289.) for u in (143,-38,-220)]))[:,1].max()
    return np.r_[a,e if ends else [], max(0,(r-fl)/5) if ends else 0]
for dt in(-30,-15,0,15,30):
    Rm=Ro.from_rotvec(p0[:3]);q=p0.copy();q[:3]=(Rm*Ro.from_euler('x',dt,degrees=True)).as_rotvec()
    s=least_squares(res,q,x_scale=np.r_[.1,.1,.1,30,30,100]);p=s.x;P=pj(p,far)
    print(dt,'cost',s.cost.round(1),'pt err',np.hypot(*(pj(p,X)-x).T).round(1),'plenum',P[:,0].min().round(),P[:,0].max().round(),P[:,1].min().round(),'run',pj(p,run)[:,1].max().round(),pj(p,np.array([(-38,83.9,289.)]))[0,1].round(),'view',Ro.from_rotvec(p[:3]).as_matrix()[2].round(2),'d',p[5].round())
    if dt==-30 or s.cost<best[0]:best=(s.cost,p)
np.save('work/p5in2.npy',best[1]);print('old view',Ro.from_rotvec(p0[:3]).as_matrix()[2].round(2))
