import sys;sys.path.insert(0,'work')
from sump import *
from ef2 import W
cu=np.load('work/camun.npy');un=lambda x,y:(x/6+660,y/6+90)
def tr(a,b):
    e1,d1=ray(D,px(*a));d2=ray(cu,un(*b),1466,1100);e2=cu[4:7];A=np.stack([d1,-d2],1);t=np.linalg.lstsq(A,e2-e1,rcond=None)[0];p,q=e1+t[0]*d1,e2+t[1]*d2;return (p+q)/2,np.linalg.norm(p-q)
P={'bolt1':((1840,120),(360,370)),'knob right/left edge':((1640,290),(510,250)),'knob c':((1520,300),(625,258)),'line2 @rib rear':((1310,440),(800,420)),'line2 mid':((1290,300),(822,300)),'line1 mid':((1000,300),(1035,300)),'line1 low':((1040,470),(1030,480)),'line1 up':((965,120),(1040,140)),'slit':((1330,340),(765,230)),'rib rear edge':((1340,195),(740,355))}
for n,(a,b) in P.items():
    x,g=tr(a,b);print('%-22s'%n,'car',x.round(0),'engine',loc(x).round(0),'gap %.1f'%g)
print('bolt expected',W(167.,-110.,-76.).round(0),W(234.,-83.,-76.).round(0),W(105.,-112.,-76.).round(0))
print('--- shifted by the bolt')
S=np.array([11.,0,-27.])
def ps(p,y):
    e,d=ray(D,px(*p));e=e+S;X=e+d*(y-e[1])/d[1];return X
for n,p in (('bulge left',(460,360)),('bulge corner',(520,490)),('bulge',(600,540)),('bulge',(720,560)),('bulge',(840,560)),('bulge',(960,555)),('b right',(1020,540)),('mid',(1060,510)),('mid',(1200,490)),('mid',(1290,478)),('low',(1320,465)),('low',(1500,462)),('low',(1650,455)),('low',(1740,430)),('low R',(1820,350))):
    print(n,p,[(y,ps(p,y).round(0)[[0,2]].tolist(),loc(ps(p,y)).round(0).tolist()) for y in(-165,-180,-195)])
import sys
def onz2(p,z):
    e,d=ray(D,px(*p));e=e+S;return (e+d*(z-e[2])/d[2]).round(0)
def onz3(p,z):
    d=ray(cu,un(*p),1466,1100);e=cu[4:7]+S;return (e+d*(z-e[2])/d[2]).round(0)
for n,p in(('line1 rear',(950,60)),('line1 front',(1045,490)),('line2 rear',(1250,40)),('line2 front',(1310,440)),('rib L',(1262,250)),('rib rear',(1340,195)),('rib front',(1340,335)),('knob R',(1640,290)),('knob rear',(1480,190)),('knob front',(1510,415))):print('dru',n,onz2(p,212)[:2])
for n,p in(('line1',(1040,140)),('line1',(1030,500)),('line2',(825,200)),('line2',(810,500)),('rib rear',(740,350)),('knob R',(510,250)),('knob rear',(640,365)),('knob front',(690,145)),('face/side edge',(600,260)),('bulge left wall',(1540,300)),('bulge left edge2',(1395,400)),('right edge',(365,250)),('flange edge',(280,250))):print('uf ',n,onz3(p,212)[:2])
