"""draft 3.1: where the stock airbox, air meter and growl airbox sit: dome and meter mouth from the owner's scan, lid corners from the listing photos, tab from the scan"""
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
a=lambda *q:np.array(q,float)
R0=Ro.from_euler('z',3.5,degrees=True).as_matrix();P0=a(341,27,703)
un=lambda q:(np.asarray(q,float)-P0-a(-5,7,0))@R0.T+P0     # back from the first move to the untouched copies
und=lambda q:np.asarray(q,float)@R0.T
C=a(400,-120,640)
def X(p,q,c=C):return Ro.from_rotvec(p[:3]).apply(np.asarray(q,float)-c)+c+p[3:]
def M(p,c=C):r=Ro.from_rotvec(p[:3]).as_matrix();return np.c_[r,c+p[3:]-r@c]
DOME=a(382,-169.5,468.5);MEET=a(333,-74,714);BOOT=a(341,37,703);TAB=a(520,-129,681)
leg=un([381.4,-168.1,483.3]);mnt=a(528,-128,681.5);sock=un([329.9,-80.5,726.9]);sax=und([-.018,1,-.026])
lid=a([404,-83,736],[491,-78,689],[511,-329,696],[424,-335,742]) if 0 else np.array([[404,-83,736],[491,-78,689],[511,-329,696],[424,-335,742]],float)
lidT=np.array([[392,-80,721],[463,-90,689],[470,-347,692],[381,-346,711]],float)
mi=un([335.4,-80.7,698.8]);mo=un([340.5,36.8,700.5]);max_=und([.044,.999,.014])
gl=a(378.9,-165.9,476.2);go=a(340.5,-88.9,723.6)
def res(p):
    b,m,g=p[:6],p[6:12],p[12:];r=[(X(b,leg)-DOME)/.8,(X(b,mnt)-TAB)/a(8,1.5,2.5),((X(b,lid)-lidT)/12).ravel(),(X(b,sock)-X(m,mi)+a(0,3.5,0))/a(.6,1.5,.6),(Ro.from_rotvec(b[:3]).apply(sax)-Ro.from_rotvec(m[:3]).apply(max_))/np.radians(.8),
       (X(m,mi)-MEET)/a(8,8,7),(X(m,mo)-BOOT)/a(1.8,1.5,1.8),b[:3]/np.radians(5),m[:3]/np.radians(6),
       (X(g,gl)-DOME)/2,(X(g,go)-X(m,mi)-a(0,-8,0))/a(3,6,3),g[:3]/np.radians(3)]
    return np.concatenate([np.ravel(q) for q in r])
s=least_squares(res,np.zeros(18),loss='soft_l1',x_scale=np.tile([.05]*3+[10]*3,3)).x;B,E,G=s[:6],s[6:12],s[12:]
if __name__=='__main__':
    for n,p in(('box',B),('meter',E),('growl',G)):print(n,np.degrees(p[:3]).round(2),p[3:].round(1))
    print('leg on dome',(X(B,leg)-DOME).round(1),'mount',(X(B,mnt)-TAB).round(1),'socket-meter',(X(B,sock)-X(E,mi)).round(1));print('lid',(X(B,lid)-lidT).round(1).tolist())
    print('meter mouth',(X(E,mi)-MEET).round(1),'boot',(X(E,mo)-BOOT).round(1),'growl leg',(X(G,gl)-DOME).round(1),'growl outlet',(X(G,go)-X(E,mi)).round(1))
