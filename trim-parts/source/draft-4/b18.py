import numpy as np,ovt,sys,io,contextlib
from f15 import *
from scipy.optimize import least_squares
P=dict(PT); del P['strk']
with contextlib.redirect_stdout(io.StringIO()): cam=solve(P)
S={'tubeTop':((391,144),(1534,105),(304,450),(1507,387)),'tubeBot':((373,209),(1551,171),(286,525),(1532,460)),'tip':((279,202),(1654,163),(180,524),(1638,450)),'low':((339,224),(1591,186),(244,543),(1577,474)),
'endTop':((396,133),(1525,92),(310,434),(1497,371)),'nsB':((498,138),(1436,105),(421,441),(1409,391)),'nsT':((498,125),(1432,91),(421,425),(1406,374)),'wire':((451,122),(1484,81),(376,420),(1454,363)),'bar':((400,136),(1525,98),(315,438),(1497,377))}
N=list(S)
G=np.array([(65,1087,550.5),(0,1087,550.5),(-65,1087,550.5),(252,2666,1160),(-252,2666,1160),(0,2682,1157),(300,2701,1137),(-300,2701,1137)],float);Gu=np.array([(858,331),(898,328),(937,329),(395,213),(1445,157),(915,245),(278,325),(1560,262)],float);GW=np.array([[1,1]]*3+[[.4,.4]]*2+[[.05,.6],[.05,.5],[.05,.5]])
A=np.array([v[1] for v in P.values()],float);Au=np.array([v[0] for v in P.values()],float)
def un(v):
    c1=(np.exp(v[0]),v[1:4],v[4:7]);c2=(np.exp(v[0]),v[7:10],v[10:13]);Q=v[14:].reshape(-1,3);return c1,c2,v[13],Q
def res(v,full=0):
    c1,c2,dx,Q=un(v);L=Q.copy();R=Q*[-1,1,1];L[:,0]+=dx;R[:,0]+=dx
    pr=lambda c,X:ovt.proj(*c,X,W,H)
    U=np.array([S[n] for n in N],float)
    r=[pr(c1,L)-U[:,0],pr(c1,R)-U[:,1],pr(c2,L)-U[:,2],pr(c2,R)-U[:,3]]
    a=pr(c1,A)-Au;g=(pr(c2,G)-Gu)*GW
    if full:return r,a,g
    return np.concatenate([x.ravel() for x in r]+[a.ravel()/2,g.ravel()/2,[dx/5]])
f,r,t=cam; v0=np.r_[np.log(f),r,t]
Q0=np.array([(535,2240,860),(535,2262,822),(640,2262,822),(590,2265,800),(530,2210,880),(430,2200,870),(430,2200,882),(480,2200,885),(530,2200,875)],float)
g=[ovt.pnp(np.r_[np.array([S[n][2] for n in N]),np.array([S[n][3] for n in N]),Gu],np.r_[Q0,Q0*[-1,1,1],G],W,H,f=f)][0]
o=least_squares(res,np.r_[v0,g[1],g[2],0,Q0.ravel()],loss='soft_l1',f_scale=2,x_scale='jac',max_nfev=2000)
c1,c2,dx,Q=un(o.x); r,a,gg=res(o.x,1)
if __name__=='__main__':
    print('f',np.exp(o.x[0]),'dx',dx,'anchor rms',np.sqrt((a**2).sum(1).mean()),np.round(a,1).tolist(),'g',np.round(gg,1).tolist()); 
    J=o.jac;cv=np.linalg.pinv(J.T@J);sd=np.sqrt(np.diag(cv))[14:].reshape(-1,3)
    for n,q,s,*e in zip(N,Q,sd,*r): print(n,q.round(1).tolist(),'sd/px',s.round(1).tolist(),'err',[x.round(1).tolist() for x in e])
    for c in(c1,c2): print('C',(-ovt.Ro.from_rotvec(c[1]).as_matrix().T@c[2]).round())
import os
if os.path.exists('ovl/b18_824.npy'): c1,c2,dx,Q=un(np.load('ovl/b18_824.npy'))
