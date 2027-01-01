from covfit import *
from ray import v as VV
import ray
def prB(p):
    pp=VV[8:16];f,rx,ry,rz,tx,ty,tz,k1=pp;R_=Ro.from_rotvec((rx,ry,rz)).as_matrix();q=(np.atleast_2d(p)-(tx,ty,tz))@R_.T;u=q[:,:2]/q[:,2:];r2=(u**2).sum(1,keepdims=True);return (u*(1+k1*r2)*f+(750,1000))[0]
bb=lambda x,y:(np.array([x/2.6+330,y/2.6+250])*1500/1536)
print('--- B')
TT=[('Lcap f',tf(P2(111.7-200,86,TL(86))),bb(1025,572)),('Lstr v53',T[4][1],bb(870,752)),('Lstr v118',T[5][1],bb(1140,757)),('Rstr s0',T[6][1],bb(178,920)),('Rstr s54',T[7][1],bb(358,838)),
('filler cap top',np.array([-138.5,-30.9,769.5]),bb(652,545)),('ofcap',None,None)]
for n,p,q in TT[:-1]:
    a=prB(p);J=np.array([prB(p+e)-a for e in np.eye(3)*5])/5;print(n,p.round(1),'photo-model',(q-a).round(1),'J',J.round(2).tolist())
print('cam B',VV[12:15])
