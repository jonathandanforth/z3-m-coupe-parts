import json,numpy as np; from scipy.optimize import least_squares
D=json.load(open('overlay-check/cameras/right-rear-corner-3.json'))['cameras']
def P(v,X):
    c=D[v]; q=(np.atleast_2d(X)-c['C'])@np.array(c['R']).T; a,b=q[:,0]/q[:,2],q[:,1]/q[:,2]; r=a*a+b*b; s=1+c['k']*r+c.get('k4',0)*r**2+c.get('k6',0)*r**3; return np.c_[a*s*c['f']+c['cx'],b*s*c['f']+c['cy']]
EL={'0949':[(1150,1297),(1300,1310),(1500,1328),(1700,1346),(1850,1359)],'0950':[(1680,1300),(1500,1365),(1350,1418)],'0951':[(1800,1180),(1740,1290),(1690,1375)],'0948':[(461,520),(471,655),(484,806),(494,958)]}
CO={'0949':(1077,1283),'0948':(498,996)}
def fun(y,use,rep=False):
    A,B=np.array([y[0],2735,y[2]]),np.array([y[1],2960,y[3]]); r={}
    for v in use:
        a,b=P(v,[A,B]); t=(b-a)/np.linalg.norm(b-a); q=np.array(EL[v])-a; r[v]=q[:,0]*t[1]-q[:,1]*t[0]
    return r if rep else np.r_[np.concatenate(list(r.values())),(y[2]-463)/3,(y[3]-466)/3]
for use in (['0949','0950','0951','0948'],['0949','0950','0951'],['0949','0948'],['0950','0951'],['0950','0951','0948']):
    s=least_squares(fun,[-400,-410,463,466],args=(use,),loss='soft_l1'); print(use,s.x.round(1),{k:v.round(1).tolist() for k,v in fun(s.x,use,True).items()})
