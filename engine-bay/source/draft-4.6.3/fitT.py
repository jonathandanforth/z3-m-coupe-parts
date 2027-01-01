from rc9 import *
from lo import CARV
import sys
sys.argv=['x'];import vm
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
np.set_printoptions(suppress=True,precision=1)
def pj(k,P):
    c=CM[k];q=(CARV(np.atleast_2d(np.array(P,float)))-[0,0,10]-np.array(c['C']))@np.array(c['R']).T;return (c['f']*q[:,:2]/q[:,2:]+[1024,682.5])[0]
IB=(274,136.4,380.8);FB=(298.3,-10.4,380.8)
O=[('0718',IB,(928.8,756)),('0718',FB,(775.5,852)),('0713',IB,(918.8,723)),('0713',FB,(765.5,818)),('0712',FB,(1649,853)),('0698',FB,(1099,735)),('0728',IB,(621,602)),('0739',IB,(561,635))]
C0=np.array([100,0,300.])
def T(x,P):return Ro.from_rotvec(x[3:]*1e-3).apply(np.atleast_2d(np.array(P,float))-C0)+C0+x[:3]
cap=lo('oil-filter-cap').vertices
def res(x,full=False):
    r=[(pj(k,T(x,P)[0])-np.array(o))/1. for k,P,o in O]
    inv=lambda P:Ro.from_rotvec(x[3:]*1e-3).inv().apply(np.atleast_2d(np.array(P,float))-C0-x[:3])+C0
    a=vm.px('A',inv(cap))-[130,700];r.append(((a.min(0)+a.max(0))/2-[808.5,508])*.9)
    for m,c in(((100.5,-3,430),(91.5,2.5,430)),((-263.8,-4.3,430),(-271,5.4,430))):r.append((T(x,m)[0]-c)[:2])
    for m,h in(((100.5,-3,413),425.6),((-263.8,-4.3,412.5),425.6)):r.append(np.array([T(x,m)[0][2]-h,0]))
    return np.array(r) if full else np.r_[np.ravel(r),x[3:]/15]
for loss in('linear','soft_l1'):
    s=least_squares(res,np.zeros(6),loss=loss,f_scale=3);print(loss,'shift',s.x[:3],'rot mrad',s.x[3:],'\n',res(s.x,True))
