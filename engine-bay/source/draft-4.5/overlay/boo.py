import sys;sys.path.insert(0,'/tmp')
from brz import *
from scipy.optimize import least_squares
AR=[(280,520),(440,390),(600,300),(760,245),(880,230),(1060,265),(1200,325),(1350,440)];AT=[(380,310),(500,240),(640,175),(760,140),(880,122),(1000,135),(1100,185)];AH=[(310,560),(370,420),(470,310),(580,235),(700,205)]
rays=[('R',R,(x/7+650,y/7+120),(12,3,0)) for x,y in AR]+[('T',T,(x/4+1480,y/4+180),(0,0,0)) for x,y in AT]+[('H',H,(x/6+1160,y/6+985),(0,0,0)) for x,y in AH]
def ax(t,a):t,a=np.radians(t),np.radians(a);return np.array([np.sin(a)*np.cos(t),-np.cos(a)*np.cos(t),np.sin(t)])   # points forward, nose up
def res(q,full=False):
    C=q[:3];n=ax(q[4],q[5]);o=[]
    for k,c,p,off in rays:
        e,d=ray(c,p);e=e+np.array(off);X=e+d*((C-e)@n)/(d@n);o.append((np.linalg.norm(X-C)-q[3])*abs(d@n)**.5)
    o=np.array(o)
    return o if full else np.r_[o,(q[5]-6)/3]
for t0 in(0,10,20,30):
    s=least_squares(res,[375,500,670,110,t0,6],loss='soft_l1',f_scale=3);r=res(s.x,True);print(t0,s.x.round(1),'rms',np.sqrt((r**2).mean()).round(2),r.round(1))
for t in(0,10,15,20,25,30):
    s=least_squares(lambda q:res(np.r_[q[:4],t,q[4]]),[375,500,670,110,6],loss='soft_l1',f_scale=3);q=np.r_[s.x[:4],t,s.x[4]];r=res(q,True);print('tilt',t,q.round(1),np.sqrt((r**2).mean()).round(2))
