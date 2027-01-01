import sys;sys.path.insert(0,'work')
from tri2 import *
from ef2 import W,Fw,Q as QQ,H as HH
D=cam('work/camdru.npy');O=W(0.,0,0);loc=lambda P:np.array([(P-O)@Fw,(P-O)@QQ,(P-O)@HH]);px=lambda x,y:(x/3+1050,y/3+380)
eL=loc(D[2])
def atu(p,u):
    e,d=ray(D,p);dl=np.array([d@Fw,d@QQ,d@HH]);return eL+dl*(u-eL[0])/dl[0]
def ath(p,h):
    e,d=ray(D,p);dl=np.array([d@Fw,d@QQ,d@HH]);return eL+dl*(h-eL[2])/dl[2]
if __name__=='__main__':
    print('edge at u=')
    for p in((440,230),(460,360),(520,490),(600,540),(720,560),(840,560),(960,555),(1020,540),(1060,510),(1200,490),(1290,478),(1320,465),(1500,462),(1650,455),(1740,430),(1820,350)):
        print(p,[atu(px(*p),u).round(0)[1:].tolist() for u in(240,230,220,210,195)])
    print('features at h -110 / -100 / -90')
    for n,p in(('step line top',(950,60)),('step line mid',(1000,300)),('2nd line top',(1250,40)),('2nd line low',(1310,440)),('rib left',(1260,250)),('knob c',(1530,300)),('knob right',(1640,290)),('bolt1',(1840,120)),('bolt2',(1740,455)),('deep edge',(600,95)),('deep edge R',(1700,15)),('left wall',(430,200))):print(n,[ath(px(*p),h).round(0)[:2].tolist() for h in(-130,-115,-100,-80,-61)])
