"""outline of the kit's base plate read on its own sloping plane, kit drawing units; uses the settled cameras without nudges"""
import os; os.environ['CAR']='1'
import json,numpy as np; from place import KIT_CAR,KS
D=json.load(open('overlay-check/cameras/right-rear-corner-3.json'))['cameras']
T=KIT_CAR.wrapped.Transformation(); M=np.array([[T.Value(i,j) for j in(1,2,3,4)] for i in(1,2,3)]); R,t=M[:,:3],M[:,3]
ZT,TL=-150.3,np.tan(np.radians(2.2))
def rd(v,p):
    c=D[v]; n=np.array([(p[0]-c['cx'])/c['f'],(p[1]-c['cy'])/c['f']]); u=n.copy()
    for _ in range(8): r=u@u; u=n/(1+c['k']*r+c.get('k4',0)*r**2+c.get('k6',0)*r**3)
    d=R.T@(np.array(c['R']).T@np.array([*u,1.])); o=R.T@(np.array(c['C'])-t)/KS
    s=(ZT+TL*(o[1]-58)-o[2])/(d[2]-TL*d[1]); return (o+s*d)[:2].round(1)
A=lambda x,y:(1060+x/1.9,580+y/1.9); B=lambda x,y:(130+x/1.1,200+y/1.1); C=lambda x,y:(700+x/1.5,480+y/1.5)
P={'0949':(A,dict(c0=(32,1335),e1=(500,1385),e2=(1000,1440),e3=(1400,1475),r1=(1600,1485),r2=(1700,1445),tip=(1760,1385),t2=(1755,1300),t3=(1690,1200),t4=(1600,1110),t5=(1520,1060),l1=(50,1260),l2=(130,1090),l3=(155,970),b=(395,950))),
'0950':(B,dict(fl0=(185,1330),fl1=(190,1220),fl2=(410,1145),f2=(1300,1370),f1=(1600,1230),tip=(1770,1185),t2=(1760,1145),t3=(1690,1070),t4=(1530,1000),t5=(1420,970))),
'0951':(C,dict(e2=(1430,1430),e=(1540,1225),t2=(1660,1030),tip=(1685,960),d=(1620,820),c=(1550,750),b=(1400,690),a=(1230,655))),
'0948':(lambda x,y:(280+x/2.2,480+y/2.2),dict(c=(480,1120),c2=(465,1138),c3=(330,1140),e1=(450,900),e2=(430,500),e3=(405,120),top=(385,85),t2=(300,100)))}
if __name__=='__main__':
    for v,(f,q) in P.items(): print(v,{k:rd(v,f(*p)).tolist() for k,p in q.items()})
