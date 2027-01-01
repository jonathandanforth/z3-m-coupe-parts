import sys;sys.path.insert(0,'work')
from gsolve import *
from dep import *
q=lambda X,Y:(660+X*1.53/1.45,640+Y*1.53/1.45)
h=places('work/camrd.npy','private/4e10117f-image.png',[q(271,267),q(332,324),q(379,383),q(427,429),q(470,487)]);print(h.round(0))
N=['hole a','hole b','hole c','bolt 1','bolt 2','knob','ground stud','strut ball'];P3=[*h,(-676,-206,683),(-588,-91,712),(-725,388,608)];P2=[B(1410,385),B(1462,463),B(1578,512),B(1770,655),B(1915,790),B(1640,555),B(1522,315),A(592,752)]
S=[((-1500,-300,1300),(-650,0,700)),((-1700,-600,1200),(-650,0,700)),((-1400,-700,1500),(-650,0,700)),((-1900,-200,1100),(-650,0,700))]
use=[3,4,5,6,7];c,v=solve([P3[i] for i in use],[P2[i] for i in use],starts=S);print(c);report(v,N,P3,P2);np.save('work/camgy.npy',v)
