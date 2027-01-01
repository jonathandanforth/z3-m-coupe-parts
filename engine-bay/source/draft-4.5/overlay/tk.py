import sys;sys.path[:0]=['project/w/s2','work']
import numpy as np
from scipy.spatial.transform import Rotation as Ro
v=np.load('project/w/s2/camr2p.npy');f,rx,ry,rz,tx,ty,tz,k1,cx,cy=v;R=Ro.from_rotvec((rx,ry,rz)).as_matrix();e=np.array((tx,ty,tz));print('cam',e.round(),'k1',k1)
def ray(px):
    d=R.T@np.array(((px[0]-cx)/f,(px[1]-cy)/f,1.));return d/np.linalg.norm(d)
def rz_(px,z):d=ray(px);return e+d*(z-e[2])/d[2]
def ry_(px,y):d=ray(px);return e+d*(y-e[1])/d[1]
if __name__=='__main__':
    for z in(700,716,730,740,750,760):print('cap centre at z',z,rz_((175.7,765.7),z).round(1),'vent',rz_((225.9,803.2),z).round(1))
