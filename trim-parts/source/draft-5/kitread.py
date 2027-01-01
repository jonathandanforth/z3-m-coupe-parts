"""read points on the kit's front face in mm (kit axes, real size) with the fitted pose"""
import numpy as np,json,sys,cv2
from scipy.spatial.transform import Rotation as Ro
import kitfit as K
y=np.load('kitfit3.npy'); N2=['yaw','lean','pitch','x','y','z','l0','l1','Y0','Y1','D','zp','zr','lid0','lid1','col']; a=dict(zip(N2,y)); dcs={49:y[16:22],50:y[22:28],51:y[28:34]}
R=Ro.from_euler('zyx',np.radians([a['yaw'],a['lean'],a['pitch']])).as_matrix(); T=np.array([a['x'],a['y'],a['z']])
def rd(v,px,x0=0.):
    c=K.D['09%d'%v]; d=np.array([(px[0]-c['cx'])/c['f'],(px[1]-c['cy'])/c['f'],1.]); dc=dcs[v]; A=Ro.from_rotvec(np.radians(dc[:3])).as_matrix()
    # cam: q=A(Rc(X-C))+t ; X=Rc^T A^T(q-t)+C
    Rc=np.array(c['R']); D_=Rc.T@A.T@d; O=np.array(c['C'])-Rc.T@A.T@dc[3:6]
    o=R.T@(O-T); u=R.T@D_; s=(x0-o[0])/u[0]; p=o+s*u; return np.round([p[1]-a['l0'],p[2]],1)
if __name__=='__main__':
    for v,x0,l in ((49,2.,dict(s1=[(1500,925),(1500,983)],s2=[(1650,943),(1650,998)],s3=[(1750,955),(1750,1006)],bk=[(1342,890),(1392,973)])),(50,2.,dict(s1=[(900,828),(900,935)],s2=[(1000,819),(1000,918)],s3=[(1200,802),(1200,895)],s4=[(1350,790),(1350,880)],bk=[(747,801),(848,958)])),(50,0.,dict(nl=[(577,520),(756,684)],scr=[(756,466)],notch=[(1220,495),(1310,480)],lidb=[(900,450)],lidt=[(900,352)],seam=[(900,530)],coll=[(900,505)],cb=[(1000,500)])),(49,0.,dict(nl=[(1365,820)],scr=[(1375,712),(1867,760)],notch=[(1580,722),(1662,746)],seam=[(1500,760)]))):
        for k,q in l.items(): print(v,k,[rd(v,p,x0).tolist() for p in q])
    def ray(v,px):
        p0=rd(v,px,0.); p1=rd(v,px,-50.); return np.array([0,*p0]),np.array([-50,*p1])
    def tri(*o):
        A=np.zeros((3,3)); b=np.zeros(3)
        for v,p in o:
            p0,p1=ray(v,p); u=(p1-p0)/np.linalg.norm(p1-p0); M=np.eye(3)-np.outer(u,u); A+=M; b+=M@p0
        X=np.linalg.solve(A,b); return X.round(1).tolist()
    print('screw front',tri((49,(1375,712)),(50,(752,466)))); print('notch a',tri((49,(1580,722)),(50,(1116,470)))); print('notch b',tri((49,(1662,746)),(50,(1212,490))))
    print('buckle TL',tri((49,(1342,890)),(50,(750,801)))); print('buckle BR',tri((49,(1380,973)),(50,(840,955)))); print('buckle BL',tri((49,(1347,965)),(50,(745,950)))); print('name TR',tri((49,(1363,745)),(50,(756,535)))); print('name BR',tri((49,(1357,822)),(50,(752,680)))); print('name TL',rd(50,(580,518),-28),'BL',rd(50,(577,655),-28))
