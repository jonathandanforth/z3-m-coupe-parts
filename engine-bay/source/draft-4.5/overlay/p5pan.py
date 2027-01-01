import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
F5=1510.
NR=np.array([(35,1441),(151,1451),(318,1463),(481,1474),(645,1485),(809,1496),(972,1510),(1138,1522),(1302,1535)],float)
FR=np.array([(1183,1186),(1060,1176),(938,1168),(818,1159),(688,1150),(540,1138)],float)
def pj(p,Y,f=F5):
    c=np.atleast_2d(np.asarray(Y,float))@Ro.from_rotvec(p[:3]).as_matrix().T+p[3:6];return np.c_[768+f*c[:,0]/c[:,2],1024+f*c[:,1]/c[:,2]]
if __name__=='__main__':
    # plane h=0, near row along -u with equal pitch 1 from hole 1 on, far row same pitch, free offset and distance
    def f(p):
        P=p[6:]  # near offset implicit, width, far offset, far pitch ratio
        a=np.c_[-np.arange(1,9.),np.zeros(8),np.zeros(8)];b=np.c_[-(P[1]+np.arange(6)*P[2]),np.full(6,-P[0]),np.zeros(6)]
        return np.r_[(pj(p[:6],a)-NR[1:]).ravel(),(pj(p[:6],b)-FR[::-1]).ravel()]
    best=None
    for i in range(60):
        p0=np.r_[Ro.random(random_state=i).as_rotvec(),0,0,10,4,3,1]
        s=least_squares(f,p0,loss='soft_l1',f_scale=2)
        if s.x[5]>1 and s.x[8]>0 and s.x[6]>0 and (best is None or s.cost<best.cost):best=s
    s=best;print(s.cost,s.x.round(3),f(s.x).round(1));np.save('work/p5pan.npy',s.x);R=Ro.from_rotvec(s.x[:3]).as_matrix();e=-R.T@s.x[3:6];print('eye',e)
    def on(xy,z=0):
        d=R.T@np.array([(xy[0]-768)/F5,(xy[1]-1024)/F5,1.]);t=(z-e[2])/d[2];return e+d*t
    for n,a in dict(h0=(35,1441),rc=(1436,1500),r2=(1444,1420),r3=(1383,1293),r4=(1312,1218),far1=(207,1135),far0=(108,1139),front=(48,1215),nearedge=(809,1510),faredge=(818,1150),corner=(1483,1490),corner2=(1482,1515)).items():print(n,on(a).round(2))
