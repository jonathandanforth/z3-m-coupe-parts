import sys;sys.path.insert(0,'/tmp')
from dbelt import *
for sl in(2.27,):
    F,U=ax(sl)
    for h in(0,-20,-40):
        a=pl(front,P0+F*(h+10.4),F);b=pl(rear,P0+F*(h-10.4),F);print(h,'front',a[:,[0,2]].round(0).tolist(),'rear',b[:,[0,2]].round(0).tolist())
teeth=np.array([(1395,588),(1425,597),(1455,604),(1482,609),(1512,612),(1545,612),(1577,609),(1607,604),(1640,592),(1658,578)],float)
F,U=ax(2.27)
for zc in(346,357):
    for y in(-200,-210,-220,-230,-240):
        P=np.array((-6,y,zc));q=pl(teeth,P,F);xz=np.c_[q[:,0],(q-P)@U];f=lambda s:np.hypot(xz[:,0]-s[0],xz[:,1]-s[1])-s[2];s=least_squares(f,(-6,0,80));r=np.hypot(xz[:,0]+6,xz[:,1]);g=least_squares(lambda s:np.hypot(xz[:,0]-s[0],xz[:,1])-s[1],(-6,80))
        print(zc,y,'free',s.x.round(1),'rms',np.sqrt((s.fun**2).mean()).round(2),'z fixed',g.x.round(1),np.sqrt((g.fun**2).mean()).round(2))
