import sys;sys.path[:0]=['project/w/cad3/sheets','work']
import numpy as np,trimesh
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d
from sdfkit import *
from pan5 import tocar
from pipe5 import sweep
P=[(133,221.6,195.8),(136.5,222,212),(140,219,236),(136,212,254),(120,207,263),(100,206,264.8),(60,205.8,264.8),(-20,205.8,264.8),(-84,209,264),(-124,250,232),(-150,310,204.3),(-157,372,170.3),(-156,404,138.3),(-155,409,111.3)]
P=np.array([(u,q,h) for q,h,u in P],float);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];t=np.linspace(0,s[-1],500);c=np.c_[tuple(np.interp(t,s,P[:,k]) for k in range(3))];q0=c.copy();c=gaussian_filter1d(c,8,axis=0,mode='nearest');w=np.clip(np.minimum(t,s[-1]-t)/20,0,1)[:,None];c=q0*(1-w)+c*w
m=sweep(c,2.3,20);print(m.is_watertight,m.bounds.round(0).tolist());m.export('work/lo_vacuum-pipe.stl');save(tocar(m),'vacuum-pipe',12000,fine=20000)
