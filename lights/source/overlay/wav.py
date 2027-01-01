import sys; sys.path[:0]=['work/ov','work/w']
from crops import *
import h2
c=pickle.load(open('hb4.pkl','rb'))[0]
def ray(c,uv,zp=507.):
    R=Ro.from_rotvec(c[:3]).as_matrix(); o=[]
    for u in uv:
        d=np.r_[(np.array(u)-c[7:9])/c[6],1.]; d=R@d if abs(proj(c,(c[3:6]+R@d*300)[None])-u).max()<2 else R.T@d
        t=(zp-c[5])/d[2]; o.append(c[3:6]+d*t)
    return np.array(o)
E1=np.array([(240,742),(345,690),(470,720),(600,745),(690,768),(770,735),(860,680),(935,655),(1000,645),(1060,660),(1130,685),(1200,690),(1270,668),(1350,630),(1410,600),(1490,560),(1520,550)])*1.024
E5=[(30+a/4.6,55+b/4.6) for a,b in ((230,700),(320,665),(420,685),(520,705),(610,740),(690,772),(770,745),(870,690),(960,630),(1015,600),(1100,620),(1200,655),(1310,700),(1400,670),(1510,600),(1600,540),(1620,490))]
s=c[:36]
for q,E in ((s[:9],E1),(s[18:27],E5)):
    P=ray(q,E); print(np.c_[P[:,:2],h2.F(P[:,0],np.full(len(P),512.))+h2.DEPTH(P[:,0],np.full(len(P),512.))].round(0).tolist())
print('flange'); from h2 import L0,YRF; from shapely.geometry import LineString
zb=lambda x:L0.intersection(LineString([(x,560),(x,400)])).bounds[1]
print([ (x,round(zb(x),1)) for x in range(290,720,25)])
G1=np.array([(445,540),(470,590),(520,632),(640,658),(760,640),(900,615),(1040,592),(1130,580),(1300,550),(1440,535),(1530,505),(1558,440)])*1.024
G5=[(30+a/4.6,55+b/4.6) for a,b in ((435,510),(480,550),(560,572),(680,566),(870,545),(1100,520),(1340,485),(1510,460),(1620,445),(1655,410))]
for q,E in ((s[:9],G1),(s[18:27],G5)):
  for z in (508,516): P=ray(q,E,z); print(z,np.c_[P[:,:2],YRF(P[:,0])].round(0).tolist())
