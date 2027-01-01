import sys;sys.path.insert(0,'work')
import gsolve;from gsolve import *
import numpy as np
gsolve.W,gsolve.H=1466,1100
exec(open('work/ucam.py').read().split('S=[')[0].split('N=[')[0].replace("q=lambda","q0=lambda"))
q=lambda X,Y:(400+X/2,250+Y/2)
def lookb(e,t):
    e,t=np.array(e,float),np.array(t,float);z=(t-e)/np.linalg.norm(t-e);up=np.array((0,-1.,0));x=np.cross(up,z);x=x/np.linalg.norm(x);x=x if x[0]>0 else -x;y=np.cross(z,x);return Ro.from_matrix(np.stack([x,y,z])).as_rotvec()
gsolve.look=lambda e,t:lookb(e,t)
N=['hole R','hole L','hole mid','brace R in','brace L in','brace R out','brace L out']
P3=np.array([(-110,43,139),(110,43,139),(0,44,139),(-133,69,131),(133,69,131),(-221,62,152),(221,62,152)],float)+(0,0,10.)
P2=[q(560,258),q(1415,240),q(983,268),q(475,365),q(1480,347),q(160,283),q(1795,255)]
S=[((0,-400,-900),(0,200,200)),((0,-700,-700),(0,200,200)),((0,-900,-400),(0,250,200)),((0,-200,-900),(0,300,200)),((0,-900,-200),(0,250,200))]
def go():
    b=None
    c,v=solve(P3,P2,starts=S,f0=938);print(c);report(v,N,P3,P2);np.save('work/camlf.npy',v);return v
if __name__=='__main__':
    v=go()
    from tri2 import ray
    U=np.load('work/camun.npy');u=lambda X,Y:(440+X/3,80+Y/3)
    def tri(a,b):
        d1=ray(U,u(*a),1466,1100);d2=ray(v,q(*b),1466,1100);A=np.stack([d1,-d2],1);t=np.linalg.lstsq(A,v[4:7]-U[4:7],rcond=None)[0];p1=U[4:7]+t[0]*d1;p2=v[4:7]+t[1]*d2;return ((p1+p2)/2).round(0).tolist(),round(float(np.linalg.norm(p1-p2)),1)
    for n,a,b in (('brace end L',(1825,1478),(1782,780)),('brace mid cross',(1235,1155),(1220,600)),('drain?',(1415,1290),(1390,668)),('floor rear fins right end',(1390,1410),(1310,742)),('rear fins left',(1200,1425),(1010,765)),('upper right corner',(1610,985),(1690,440)),('fin front left',(1160,1080),(1020,515)),('bell bracket hole',(815,1275),(655,580)),('floor left front',(1005,1235),(890,650))):print(n,*tri(a,b))
