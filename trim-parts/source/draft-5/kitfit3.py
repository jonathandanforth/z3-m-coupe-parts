"""tire kit measured with the settled cameras: pose and true size in mm from label edges, silhouettes and the plate's outline"""
import json,numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
D=json.load(open('overlay-check/cameras/right-rear-corner-3.json'))['cameras']
def P(v,X,dc=None):
    c=D['09%d'%v]; R=np.array(c['R']); q=(np.atleast_2d(X)-c['C'])@R.T
    if dc is not None: q=Ro.from_rotvec(np.radians(dc[:3])).apply(q)+dc[3:6]
    return np.c_[q[:,0]/q[:,2]*c['f']+c['cx'],q[:,1]/q[:,2]*c['f']+c['cy']]
LC={49:dict(TL=(1420.5,765.3),TR=(1794.2,803.7),pL=(1375.8,1190.5),pR=(1733.7,1231)),50:dict(TL=(877.3,550),TR=(1378.2,560.9),pL=(857.3,1347.3),pR=(1348.2,1207.3)),51:dict(TL=(1041.3,1153.3),TR=(1388.7,755.3),pR=(1498,1156.7))}
SI={(49,'l'):[(1311.6,737.9),(1292,848),(1282.6,980),(1274,1053.7),(1264,1111.6)],(49,'r'):[(1897.9,787.9),(1889,895.8),(1870.5,1001),(1849.5,1106),(1839,1206)],(50,'l'):[(561.8,745),(555.5,1109),(550,1291)],(50,'r'):[(1432.7,563.6),(1421,791),(1410,1018),(1402,1150)]}
SI[(51,'l')]=[(744,1225),(753,1240)]
LI={(49,'l'):(1321.6,648),(49,'r'):(1910,715),(50,'l'):(564.5,400),(50,'r'):(1439,445)}; CO={(51,'l'):(726,1197),(49,'l'):(1313.7,703.7),(49,'r'):(1906,753.7),(50,'l'):(561.8,472.7),(50,'r'):(1434.5,518)}
th=np.linspace(0,2*np.pi,181)
def stad(Y0,Y1,d,z,o=0.): # outline at height z, front plane x=0, body at -x
    r=d/2+o; a=np.c_[-d/2+r*np.cos(th),np.where(np.sin(th)>0,Y1-d/2+r*np.sin(th),Y0+d/2+r*np.sin(th))]; return np.c_[a,np.full(len(a),z)]
N=['yaw','lean','pitch','x','y','z','l0','l1','Y0','Y1','D','zp','zr','lid0','lid1','col']
def un(y): return dict(zip(N,y))
def sil(v,s,f,p,z0,z1,Y0,Y1,d,dc):
    zs=np.linspace(z0,z1,7); Q=[]
    for z in zs:
        q=P(v,f(stad(Y0,Y1,d,z)),dc); i=q[:,0].argmin() if s=='l' else q[:,0].argmax(); Q.append(q[i])
    Q=np.array(Q); o=Q[:,1].argsort(); return np.interp(p[1],Q[o,1],Q[o,0])-p[0]
def fun(y,rep=False):
    a=un(y[:16]); R=Ro.from_euler('zyx',np.radians([a['yaw'],a['lean'],a['pitch']])); f=lambda X:R.apply(np.atleast_2d(X))+[a['x'],a['y'],a['z']]; r={}; dc={49:y[16:22],50:y[22:28],51:y[28:34]}
    M=dict(TL=(0,a['l0'],0),TR=(0,a['l1'],0),pL=(0,a['l0'],a['zp']),pR=(0,a['l1'],a['zr']))
    for v,q in LC.items():
        for k,p in q.items(): r[v,k]=(P(v,f(M[k]),dc[v])[0]-p)/2
    for (v,s),L in SI.items():
        for i,p in enumerate(L): r[v,s,i]=[sil(v,s,f,p,-175,10,a['Y0'],a['Y1'],a['D'],dc[v])/2.5]
    for (v,s),p in LI.items(): r[v,s,'lid']=[sil(v,s,f,p,-10,60,a['Y0']-a['lid0'],a['Y1']+a['lid1'],a['D'],dc[v])/2.5]
    for (v,s),p in CO.items(): r[v,s,'col']=[sil(v,s,f,p,-20,40,a['Y0']-a['col'],a['Y1']+a['col'],a['D']+2*a['col'],dc[v])/2.5]
    r['pri']=np.array([a['lean']/1.,a['pitch']/3.,(a['D']-96)/8]); r['dc']=y[16:34]/np.tile([.1,.1,.1,1.5,1.5,1.5],3)
    return r if rep else np.concatenate([np.ravel(q) for q in r.values()])
if __name__=='__main__':
    y=np.r_[[0,0,0,-485,2811,606,0,114,-41,152,96,-145,-145,1,1,1],np.zeros(18)]; s=least_squares(fun,y,x_scale=np.r_[[1,1,1,3,3,3,2,2,2,2,2,2,2,1,1,1],np.tile([.1]*3+[1]*3,3)],loss='soft_l1'); a=un(s.x[:16]); print(round(s.cost,1),{k:round(float(q),2) for k,q in a.items()}); print('camera nudges',s.x[16:34].round(2).tolist()); print({str(k):np.round(np.ravel(q)*2.3,1).tolist() for k,q in fun(s.x,True).items() if k not in('dc',)})
    print('plate top z at the front',a['z']+a['zp'],'length',a['Y1']-a['Y0']); np.save('kitfit3.npy',s.x)
