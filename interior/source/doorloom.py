"""Branches of the door wiring that the M door panel needs. They start on the loom of the bare door (../door-inside, door_loom) and lie on the
door's inner steel: at every step the cable sits as close to the steel as its thickness allows (height map of door_shell.stl)."""
from base import *
import numpy as np
from scipy.interpolate import RegularGridInterpolator as _RG
from scipy.ndimage import minimum_filter,gaussian_filter
_f='work/w/build/door_steel.npz'
def _map():
    import trimesh,os
    if os.path.exists(_f): return np.load(_f)
    m=trimesh.load(os.environ.get('DOOR_SHELL','door-inside/stl/door_shell.stl')); y=np.arange(1040,1520,3.); z=np.arange(540,772,3.); A,B=np.meshgrid(y,z,indexing='ij'); X=np.full(A.size,np.nan); o=np.c_[np.full(A.size,640.),A.ravel()+.01,B.ravel()+.013]
    for k in np.array_split(np.arange(A.size),40): l,i,_=m.ray.intersects_location(o[k],np.tile([1.,0,0],(len(k),1)),multiple_hits=False); X[k[i]]=l[:,0]
    np.savez(_f,y=y,z=z,X=np.nan_to_num(X.reshape(A.shape),nan=712.)); return np.load(_f)
_d=_map(); _X=np.minimum(_d['X'],711.)
def steel(r):
    g=_RG((_d['y'],_d['z']),gaussian_filter(minimum_filter(_X,size=2*int(round((r+1.5)/3))+1),1.2),bounds_error=False,fill_value=None); return lambda a:float(np.ravel(g(a))[0])
GAP=2.2
def cable(p,r):          # p: (y,z) or (x,y,z) where the end leaves the steel
    f=steel(r); q=[]
    for a in p: q.append(np.array(a,float) if len(a)==3 else np.array([f(a)-r-GAP,*a]))
    q=np.array(q); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q[:,1:],axis=0),axis=1))]
    from scipy.interpolate import PchipInterpolator as PC
    t=np.linspace(0,s[-1],max(6,int(s[-1]/14))); u=PC(s,q)(t)
    for i in range(len(u)):                       # follow the steel between the given points too, unless the end leaves it
        j=np.searchsorted(s,t[i]); a,b=max(j-1,0),min(j,len(p)-1)
        if len(p[a])==2 and len(p[b])==2: u[i,0]=min(u[i,0],f(u[i,1:])-r-GAP)
    w=Spline(*[Vector(*map(float,v)) for v in u]); return sweep(Plane(origin=w@0,z_dir=w%0)*Circle(r),path=w)
T1=(706.,1084,651); T2=(702.5,1190,608); T3_=(701.,1238,601)
RUN=[[T1,(1090,672),(1102,700),(1120,722),(690,1126,743),(684,1129,758),(677,1118.8,768.5)],                    # up to the two loudspeakers behind the grille
     [(690,1126,743),(686,1141,756),(676,1156,766)],
     [T2,(1202,626),(1222,648),(1241,666),(696,1257,679),(686,1266,689)],                                     # mirror adjuster in the grab handle
     [T3_,(1262,588),(1300,583),(1345,584),(1400,588),(1450,592),(1476,590),(696,1494,594)]]                 # side airbag
R_=[2.3,1.9,2.2,2.2]
def wiring(): return [cable(p,r) for p,r in zip(RUN,R_)]
#      place and direction of each plug, (width, length, height, pins)
PL=[(Pos(673.5,1116.4,770)*Rot(0,86.9,0),(9,14,7,2)),(Pos(672.8,1158,767)*Rot(0,86.9,0),(9,14,7,2)),(Pos(679.,1268,690)*Rot(0,86.9,0),(14,18,9,6)),(Pos(691.5,1500,596)*Rot(90,0,0),(7,14,14,2))]
