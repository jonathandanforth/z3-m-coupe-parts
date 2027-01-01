"""engine photos 1 and 2 solved together: 91 mm port pitch sets the scale, everything else free"""
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
W,H=1536,2048
F=lambda x,y:(250+x/1.5,650+y/1.5)
def pj(v,f,X):R=Ro.from_rotvec(v[:3]).as_matrix();q=(np.asarray(X,float)-v[3:6])@R.T;return f*q[:,:2]/q[:,2:]+(W/2,H/2)
ports=[((258,407),(806,752)),((503,407),(951,700)),((746,407),(1071,655)),((995,407),(1169,613)),((1248,407),(1253,588)),((1508,407),(1322,558))]
plugs=[((570,723),(934,999)),((1021,724),(1128,879)),((1492,725),(1273,794))]
FREE={'b1':((521,631),(933,920)),'flg RT':((330,793),(918,1118)),'flg RB':((397,992),(941,1285)),'flg FB':((205,975),(832,1357)),'low1':((228,1140),(843,1513)),'low2':((403,1140),(940,1415)),
'a1':((457,1072),(971,1325)),'a2':((463,1162),(969,1403)),'c1':((683,1073),(1073,1237)),'c2':((684,1168),(1068,1310)),'d1':((838,1074),(1133,1180)),'e1':((936,1077),(1166,1145)),'e2':((936,1172),(1160,1220)),
'g1':((641,996),(1060,1185)),'g2':((937,1000),(1173,1090)),'k':((1030,878),(1178,980)),'corner':((182,1185),(797,1583)),'pad12':((353,365),(862,710)),'jointF':((208,552),(832,896)),'circ':((757,665),(1015,890))}
N=list(FREE);a1=np.array([F(*FREE[n][0]) for n in N]);a2=np.array([FREE[n][1] for n in N],float)
P1=np.array([F(*p[0]) for p in ports]);P2=np.array([p[1] for p in ports],float);Q1=np.array([F(*p[0]) for p in plugs]);Q2=np.array([p[1] for p in plugs],float)
AX1=np.array([(270,1259),(335,1259)],float);AX2=np.array([(392,1485),(505,1424)],float)
PX=np.array([(-91.*i,0,0) for i in range(6)]);n=len(N)
def line(v,f,q,h,pts):
    p=pj(v,f,[(150,q,h),(20,q,h)]);d=p[1]-p[0];d/=np.linalg.norm(d);return (pts-p[0])@np.array((-d[1],d[0]))
def un(p):return p[0],p[1:7],p[7:13],p[13:16],p[16:18],p[18:].reshape(-1,3)
def res(p,out=False):
    f,v1,v2,pl,cr,X=un(p);PL=np.array([(pl[0]-182*i,pl[1],pl[2]) for i in range(3)])
    r=[pj(v1,f,PX)-P1,pj(v2,f,PX)-P2,pj(v1,f,PL)-Q1,pj(v2,f,PL)-Q2,pj(v1,f,X)-a1,pj(v2,f,X)-a2]
    if out:return r,line(v1,f,*cr,AX1),line(v2,f,*cr,AX2)
    return np.r_[np.concatenate([a.ravel() for a in r]),line(v1,f,*cr,AX1),line(v2,f,*cr,AX2),(f-1540)/40,X[N.index('flg RT'),1]-X[N.index('flg RB'),1]]    # flange rear holes set the upright
def look(eye,to,up=(0,0,1.)):
    fw=np.array(to,float)-eye;fw/=np.linalg.norm(fw);rt=np.cross(fw,up);rt/=np.linalg.norm(rt);return np.r_[Ro.from_matrix(np.array((rt,np.cross(fw,rt),fw))).as_rotvec(),eye]
if __name__=='__main__':
    # frame: u forward, q to the intake side, h up; zero at the middle of port 1
    c1=look(np.array((-200.,850,230)),(-200,0,-80));c2=look(np.array((560.,560,400)),(-40,-40,-130))
    X0=np.array([(-(F(*FREE[k][0])[0]-420)/1.8,-60.,-(F(*FREE[k][0])[1]-921)/1.7) for k in N])
    p0=np.r_[1540,c1,c2,-100,-60,-150,-130,-290,X0.ravel()]
    s=least_squares(res,p0,loss='soft_l1',f_scale=4,x_scale='jac',max_nfev=3000);p=s.x;np.save('work/bund12.npy',p)
    f,v1,v2,pl,cr,X=un(p);r,l1,l2=res(p,True);print('f',round(f),'cost',round(s.cost,1),'eye1',v1[3:].round(),'eye2',v2[3:].round())
    for nm,a in zip(('ports1','ports2','plugs1','plugs2'),r):print(nm,a.round(1).tolist())
    print('axis',l1.round(1),l2.round(1));print('plug row',pl.round(1),'crank q,h',cr.round(1))
    for k,x,e1,e2 in zip(N,X,r[4],r[5]):print('%-8s'%k,x.round(1),e1.round(1),e2.round(1))
