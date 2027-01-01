# cameras of the three close-ups of the yellow right door (mirrored), from points placed by other photos
import sys;sys.path[:0]=['work/w/src','work/w']
import numpy as np,cv2,json,trimesh
from scipy.spatial.transform import Rotation as R
from scipy.optimize import least_squares
C0=np.array([740.,1385.,560.])
def pj(p,P): q=R.from_rotvec(p[:3]).apply(np.atleast_2d(P)-C0)+p[3:6]; return np.c_[q[:,0]/q[:,2],q[:,1]/q[:,2]]*p[6]
sk=trimesh.load('work/w/m/Door_left.stl')
def edge(z=None,y=None):
    if z is not None: v=sk.section([0,0,1],[0,0,z]).vertices; return v[v[:,1]<v[:,1].min()+1].mean(0)
    v=sk.section([0,1,0],[0,y,0]).vertices; return v[v[:,2]<v[:,2].min()+1].mean(0)
def m(u,v): return (2048-u*1.024-1024,v*1.024-768)
from geo import L; f=lambda y,z,d=0:(691+float(L(z,y))+d,y,z)
S={'h':dict(nl_up=((765.5,873,440),(700,597)),nl_lo=((765.5,873,406),(825,712)),nu_lo=((753.5,879,661),(87,38)),slot=((770,858,310),(1212,1058)),clip2=(f(937,412),(1130,212)),
   corner=((769,831,295),(1187,1240)),dome_f=((732,1070,343),(1625,215))),
 'l':dict(tab1=(f(1347,440,16),(1047,355)),tab0=(f(1507,442,16),(1685,365)),tab2=(f(1215,425,16),(438,392)),low0=(f(1324,402),(1000,385)),low1=(f(1477,402),(1675,397)),dome=((725,1333,346),(985,580)),foot=((768,1295,306),(978,968))),
 'r':dict(corner=((776,1844,297),(1415,1225)),slot=((769,1815,315),(1222,1025)),em_f=((702,1707,344),(590,235)),em_rt=((681,1809,416),(1590,20)),em_lo=(f(1775,351),(1100,378)))}
if __name__=='__main__':
    out={}
    for k,d in S.items():
        X=np.array([v[0] for v in d.values()],float);u=np.array([m(*v[1]) for v in d.values()]);best=None
        for f0 in(1500,):
            for ok_flag in(cv2.SOLVEPNP_SQPNP,cv2.SOLVEPNP_EPNP):
                ok,rv,tv=cv2.solvePnP(X-C0,u,np.array([[f0,0,0],[0,f0,0],[0,0,1.]]),None,flags=ok_flag)
                p0=np.r_[rv.ravel(),tv.ravel(),f0]
                s=least_squares(lambda p:np.r_[((pj(p,X)-u)).ravel(),(p[6]-1500)/20],p0,x_scale=[.05]*3+[50]*4,loss='soft_l1',f_scale=8)
                if best is None or s.cost<best.cost: best=s
        p=best.x; out[k]=p; e=pj(p,X)-u; print(k,'cost',round(best.cost,1),'f',round(p[6]),'dist',round(np.linalg.norm(p[3:6])),{n:np.round(q).astype(int).tolist() for n,q in zip(d,e)})
    np.savez('work/w/ov/cam3.npz',**out)
