import numpy as np
from scipy.optimize import least_squares
cr=np.array((-97.,-284.1))
P=dict(cover=((-12.7,74.7),(119,352.6),(4,1.5)),lc=(np.array((123.9,-34.4))+cr,(108,-51),(5,5)),low=(np.array((104.7,30))+cr,(110,20),(6,6)),corner=((33.2,-330.9),(118,-60),(6,4)),port=((0,0),(119.5,290),(8,30)))
def tr(z,p):d=np.array(p)-z[:2];c,s=np.cos(z[2]),np.sin(z[2]);return np.array((d[0]*c+d[1]*s,d[1]*c-d[0]*s))*z[3]
def r(z,o=False):
    q=[(tr(z,p[0])-p[1])/p[2] for p in P.values()];ray=(z[1]-(-284.1+.643*(z[0]+97)))/3
    return np.r_[np.concatenate(q),ray,(z[3]-1)/.008]
for use in(None,'cover','lc','corner'):
    Q=dict(P)
    if use:P={k:v for k,v in P.items() if k!=use}
    s=least_squares(r,np.r_[cr,0,1.],x_scale=[10,10,.1,.01]);print('without',use,'crank',s.x[:2].round(1),'turn',np.degrees(s.x[2]).round(2),'scale',s.x[3].round(3));P=Q
    if use is None:
        z=s.x
        for k,p in P.items():print('  ',k,tr(z,p[0]).round(1),p[1])
        E=dict(plug=(-18.3,-141.2),flgRT=(34.7,-145.5),flgRB=(34.7,-235.8),b1=(-7.8,-95.8),hx=np.array((-75.1,88.5))+cr,hy=np.array((-62.8,123.5))+cr,cav=np.array((100,155.3))+cr,headlip=(15.2,-52),rib=(-13.3,-133.2),a1=(36.5,-270.7),k=(13.7,-191.9),ledge=(-2.6,21.1),step=(49.6,-15.4),h1=np.array((142.5,186.5))+cr,h2=np.array((154.7,155.7))+cr,h5=np.array((79.8,92.7))+cr,h6=np.array((51.8,120.2))+cr)
        for k,p in E.items():print('     ',k,tr(z,p).round(1))
