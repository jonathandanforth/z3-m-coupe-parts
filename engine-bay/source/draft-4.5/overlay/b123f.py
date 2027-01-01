import sys;sys.path.insert(0,'work')
import bund123 as M
from bund123 import *
from fr12 import _p
# more readings: the two bosses in photo 2
G2=np.array([(1209,733),(1286,697.)])
def solve(f0,sf,use3=True,p0=None):
    def rr(p):
        f,v1,v2,pt,pl,X,G=un3(p);r,ax,g,top,ft=res3(p,True)
        o=[np.concatenate([a.ravel() for a in r]),np.concatenate(ax)*.7,g.ravel()*2,(pj(v2,f,G)-G2).ravel()*.5,[(f-f0)/sf,(G[0,1]-G[1,1])*2,(pt[0]-143.4)/3]]
        if use3:o+=[np.array(top)*1.5,np.array(ft)*1.]
        else:o+=[[X[N.index('flg RT'),1]-X[N.index('flg RB'),1]]]
        return np.concatenate([np.ravel(x) for x in o])
    s=least_squares(rr,p0,loss='soft_l1',f_scale=3,x_scale='jac',max_nfev=6000);return s
f0,_,_,pl0,cr0,X0=un(_p)
def cam(v):
    R=Ro.from_rotvec(v[:3]).as_matrix();c=np.cos(Z[2]);s=np.sin(Z[2]);M_=np.array([[1,0,0],[0,c,s],[0,-s,c]]);return np.r_[Ro.from_matrix(R@M_.T).as_rotvec(),eng(v[3:])[0]]
p0=np.r_[f0,cam(w1),cam(w2),eng([0,0,0])[0],eng([pl0])[0],eng(X0).ravel(),np.array([[-199,80,196],[-298,80,194.]]).ravel()]
for f0 in(1540,1657,1800):
    p=p0.copy();p[0]=f0
    for u3 in(False,True):
        s=solve(f0,10,u3,p);f,v1,v2,pt,pl,X,G=un3(s.x);r,ax,g,top,ft=res3(s.x,True)
        print(f0,u3,'cost',round(s.cost,1),'f',round(f),'ports',pt.round(1),'plugs',pl.round(1),'G',G.round(1).tolist(),'RT',X[N.index('flg RT')].round(1),'RB',X[N.index('flg RB')].round(1),'joint',X[N.index('jointF')].round(1),'corner',X[N.index('corner')].round(1),'top',np.round(top,0),np.round(ft,0),'eyes',v1[3:].round(),v2[3:].round())
s=solve(1540,10,True,p0);np.save('work/bund123.npy',s.x)
f,v1,v2,pt,pl,X,G=un3(s.x);r,ax,g,top,ft=res3(s.x,True)
for nm,a in zip(('ports1','ports2','plugs1','plugs2'),r):print(nm,a.round(1).tolist())
print('axis',ax[0].round(1),ax[1].round(1),'g',g.round(1).tolist(),(pj(v2,f,G)-G2).round(1).tolist())
for k,x,e1,e2 in zip(N,X,r[4],r[5]):print('%-8s'%k,x.round(1),e1.round(1),e2.round(1))
