import sys;sys.path.insert(0,'project/w/cad3')
from ray import *
import numpy as np
import p3_v as W;B,P2,TL,SL=W.B,W.P2,W.TL,W.SL
d=np.radians(4-2.2677);R=np.array([[1,0,0],[0,np.cos(d),-np.sin(d)],[0,np.sin(d),np.cos(d)]])
tf=lambda p:(np.asarray(p,float)-(0,75,690))@R.T+(0,72,690)
pr=lambda p:camr.proj(CR,back(np.atleast_2d(p)))[0]
def ph(x,y,s=5,o=(230,225)):return np.array([x/s+o[0],y/s+o[1]])
# cover points: right caps, left caps, stripe ends
T=[('Rcap f',tf(B(109.5,27.2)),ph(212,1520)),('Rcap r',tf(B(-252.3,27.2)),ph(370,340)),('Lcap f',tf(P2(111.7-200,86,TL(86))),ph(1088,1383)),('Lcap r',tf(P2(-250.5-200,86,TL(86))),ph(1113,183)),
 ('Lstr front v53',tf(P2(2.5,53.5,TL(53)-SL*(2.5+28))),ph(925,1800)),('Lstr front v118',tf(P2(2.5,53.5+9.75*6+5.9,TL(118)-SL*(2.5+28))),ph(1235,1795)),('Rstr f s0',tf(B(198.6,0)),np.array([225,960.])/2.5+(150,225)),('Rstr f s54',tf(B(198.6,54.5)),np.array([335,930.])/2.5+(150,225))]
for n,p,q in T:
    a=pr(p);J=np.array([pr(p+e)-a for e in np.eye(3)*5])/5;print(n,p.round(1),'photo-model',(q-a).round(1),'J',J.round(2).tolist())
A=[];b=[]
for n,p,q in T:
    a=pr(p);J=np.array([pr(p+e)-a for e in np.eye(3)*5])/5;A+=list(J.T);b+=list(q-a)
s,r,_,_=np.linalg.lstsq(np.array(A),np.array(b),rcond=None);print('shift',s.round(1),'rest',(np.array(A)@s-b).round(1))
