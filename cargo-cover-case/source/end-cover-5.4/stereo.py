import numpy as np,cv2
from loc import f,F,px
from scipy.optimize import least_squares
H=np.load('H.npy');k=1449/1125
def sh(p): p=np.atleast_2d(np.array(p,float));q=((p/[3.2,3.2]+[55,970])*k)[None];return cv2.perspectiveTransform(q,H)[0]
q1=lambda p:(np.array(p,float)/2+[380,40]);q2=lambda p:(np.array(p,float)/2+[130,860])
CP=[('rimF',(1945,372),q1((80,40)),None),('rimR',(1897,1332),q1((1515,185)),None),('tip',(22,35),q2((40,1080)),None),('longF',(815,395),q2((625,95)),20.) if 0 else ('seamL',(1040,598),q1((525,1450)),None),('stamp',(1545,995),q1((1045,745)),None),('tabin',(350,718),q2((1050,780)),None),('PC',(1722,1155),q1((1250,490)),None),('ribfoot',(120,455),q2((600,1055)),None)]
def skin(p):
    s=sh(p);z=np.array([5.])
    for _ in range(50): z=.5*z+.5*F['E'](px(s,z))
    q=px(s,z);return np.c_[q,z][0]
X=np.array([skin(c[1]) for c in CP]);U=np.array([c[2] for c in CP])
FL=np.array([1,-1,1.])
def proj(p,X):
    X=X*FL
    R=cv2.Rodrigues(p[:3])[0];Y=X@R.T+p[3:6];return Y[:,:2]/Y[:,2:]*p[6]+[1000,795]
best=None
for rz in np.arange(0,6.3,.7):
    A=np.diag([1.,-1,-1])@cv2.Rodrigues(np.array([0,0,rz]))[0];t=-(A@(X*FL).mean(0))+[0,0,250]
    o=least_squares(lambda p:np.r_[(proj(p,X)-U).ravel()/10,(p[6]-1700)/600],np.r_[cv2.Rodrigues(A)[0].ravel(),t,1700],loss='soft_l1')
    if best is None or o.cost<best.cost: best=o
p=best.x
np.set_printoptions(precision=1,suppress=True)
if __name__=='__main__':
    print('sheet handed? cost',best.cost,'f',p[6]);print(np.c_[X,proj(p,X)-U])
R=cv2.Rodrigues(p[:3])[0];C2=(-R.T@p[3:6])*FL
from asm import C as Cq
def tri(a,b):
    s=sh(a)[0];z0=px(s[None],np.array([0.]))[0];z1=px(s[None],np.array([10.]))[0];o=np.r_[z0,0];d=np.r_[z1,10]-o;d/=np.linalg.norm(d)
    e=(R.T@np.r_[(np.array(b)-[1000,795])/p[6],1])*FL;e/=np.linalg.norm(e)
    A=np.array([[d@d,-d@e],[d@e,-e@e]]);w=C2-o;s_,t_=np.linalg.solve(A,[w@d,w@e]);P,Q=o+s_*d,C2+t_*e;return (P+Q)/2,np.linalg.norm(P-Q)
from importlib import import_module
if __name__=='__main__':
    from cov import Zi
    print('cam2',C2,'cam1',Cq)
    for n,a,b in [('Lleft in',(1645,352),q1((125,540))),('Lleft out',(1255,435),q1((100,1100))),('LrightA in',(1640,530),q1((400,545))),('LrightA out',(1535,575),q1((395,715))),('LrightB',(1165,520),q1((420,1240))),
     ('Lweb F',(1450,405),q1((140,825))),('Lweb R',(1445,545),q1((375,860))),('Lbar F',(1200,400),q1((155,1215))),('Lbar R',(1210,512),q1((360,1220))),
     ('Rleft in',(1415,1148),q1((1290,960))),('Rleft mid',(1205,1217),q1((1312,1280))),('Rright in',(1350,1350),q1((1560,1080))),('Rright out',(935,1472),q1((1610,1685))),
     ('Rweb F',(1130,1217),q1((1330,1375))),('Rweb R',(1125,1385),q1((1535,1385))),('long start',(815,395),q2((625,95))),('long end',(240,470),q2((575,910))),('tab F',(235,770),q2((1060,950))),('stamp',(1545,995),q1((1045,745))),('PC',(1722,1155),q1((1250,490))),('seam',(1040,598),q1((525,1450))),
('Rleft out',(880,1172),q1((1290,1770))),('Rleft out b',(880,1172),q1((1330,1760))),('LwebTop F',(1570,385),q1((150,655))),('LwebTop R',(1570,515),q1((370,662))),('RwebTop F',(1355,1190),q1((1330,1060))),('RwebTop R',(1305,1345),q1((1545,1145))),
('gusset end',(940,1540),q1((1805,1712))),('gusset top',(925,1440),q1((1650,1725))),('RrightB glue',(1210,1405),q1((1605,1290))),('LbarTop',(1190,390),q1((155,1070))),('tab F in',(350,718),q2((1050,780))),('tab R lip',(300,1010),q2((1435,885))),('neck',(985,350),q1((125,1420))),('Lneck corner',(1185,375),q1((85,1190)))]:
        P,g=tri(a,b);l=f('E',P[None])[0];print(f'{n:11s} local {l.round(1)} gap {g:.1f}  height above skin {Zi(l[0],l[1])-l[2]:.1f}')
