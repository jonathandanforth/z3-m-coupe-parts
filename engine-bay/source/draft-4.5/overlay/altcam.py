import sys;sys.path.insert(0,'work')
import numpy as np,trimesh
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
W,H=1536,2048
def pj(v,X):R=Ro.from_rotvec(v[1:4]).as_matrix();q=(np.asarray(X,float)-v[4:7])@R.T;return v[0]*q[:,:2]/q[:,2:]+(W/2,H/2)
P={'idler LF':((103,-260,528),(478,1192)),'idler RF':((182,-260,528),(771,1191)),'idler LR':((103,-232,528),(478,1096)),'idler RR':((182,-232,528),(771,1096))}
# oil filter lid rim
c=trimesh.load('project/w/d3/light/oil-filter-cap.stl');b=c.bounds;print(b.round(1))
v=c.vertices
P['lid R']=((110,-171.5,673),(389,745));P['lid front']=((56,-226,672),(85,1060));P['lid rear']=((56,-117,672),(85,446))
P['alt pulley RF']=((253,-264,490),(993,1192));P['alt pulley RR']=((253,-236,490),(990,1096))
P['alt ear LR']=((118,-131,528),(557,868));P['alt ear LF']=((118,-206,528),(560,1010))
if __name__=='__main__':
    X=np.array([p[0] for p in P.values()],float);U=np.array([p[1] for p in P.values()],float)
    R0=np.array([[1,0,0],[0,-1,0],[0,0,-1.]]);v0=np.r_[1600,Ro.from_matrix(R0).as_rotvec(),130,-190,964]
    best=None
    for d in np.random.default_rng(0).normal(0,.08,(30,3)):
        s=least_squares(lambda q:np.r_[(pj(q,X)-U).ravel(),(q[0]-1600)/30],v0+np.r_[0,d,0,0,0],x_scale=[100,.1,.1,.1,30,30,50],loss='soft_l1',f_scale=6)
        if best is None or s.cost<best.cost:best=s
    q=best.x;print(best.cost,q.round(3));E=pj(q,X)-U
    for n,e in zip(P,E):print(n,e.round(1))
    np.save('work/camalt0.npy',np.r_[q,0])
