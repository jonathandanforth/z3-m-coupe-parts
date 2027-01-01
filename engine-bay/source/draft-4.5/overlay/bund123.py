"""photos 1, 2 and 3 in one frame: loc of ef2 (u forward, bore 1 at 143.4; q to the intake side; h up from the crankshaft)."""
import sys;sys.path.insert(0,'work')
import bund12 as B
from bund12 import *
import cam3
p3=np.load('work/cam3.npy')[:7];U0,H0=143.4,212.8
def px3(E):E=np.atleast_2d(np.asarray(E,float));return cam3.proj(np.c_[E[:,0]-U0,E[:,1],E[:,2]-H0],p3)
g1=[(1059,1012.5),(1206,1014.5)]
# g200, g300 in photo 1: pixel of the hole centers
def un3(p):return p[0],p[1:7],p[7:13],p[13:16],p[16:19],p[19:19+3*n].reshape(-1,3),p[19+3*n:].reshape(-1,3)
G1=None
def res3(p,out=False):
    f,v1,v2,pt,pl,X,G=un3(p);PO=np.array([(pt[0]-91*i,pt[1],pt[2]) for i in range(6)]);PL=np.array([(pl[0]-182*i,pl[1],pl[2]) for i in range(3)])
    r=[pj(v1,f,PO)-P1,pj(v2,f,PO)-P2,pj(v1,f,PL)-Q1,pj(v2,f,PL)-Q2,pj(v1,f,X)-a1,pj(v2,f,X)-a2]
    ax=[lin(v1,f,AX1),lin(v2,f,AX2)]
    g=pj(v1,f,G)-G1;top=[px3([[u,q,h+rr]])[0,1]-y for (u,q,h),rr,y in zip(G,(10,10),(878.5,881.5))]
    RT=X[N.index('flg RT')];ft=[px3([[RT[0]+30,RT[1],RT[2]+10]])[0,1]-866.5]
    if out:return r,ax,g,top,ft
    return np.r_[np.concatenate([a.ravel() for a in r]),np.concatenate(ax),g.ravel()*2,np.array(top)*1.5,np.array(ft)*1.5,(f-1540)/40,(G[0,1]-G[1,1])*2,(pt[0]-143.4)/3]
def lin(v,f,pts):
    p=pj(v,f,[(260,0,0),(330,0,0)]);d=p[1]-p[0];d/=np.linalg.norm(d);return (pts-p[0])@np.array((-d[1],d[0]))
sys.argv=['x']
from fr12 import px,eng,v1 as w1,v2 as w2,_p,Z
G1=px([[-198.5,88,198.5],[-297.5,88,196.5]])
if __name__=='__main__':
    f0,_,_,pl0,cr0,X0=un(_p)
    def cam(v):
        R=Ro.from_rotvec(v[:3]).as_matrix();c=np.cos(Z[2]);s=np.sin(Z[2]);M=np.array([[1,0,0],[0,c,s],[0,-s,c]]);return np.r_[Ro.from_matrix(R@M.T).as_rotvec(),eng(v[3:])[0]]
    p0=np.r_[f0,cam(w1),cam(w2),eng([0,0,0])[0],eng([pl0])[0],eng(X0).ravel(),np.array([[-199,80,196],[-298,80,194.]]).ravel()]
    s=least_squares(res3,p0,loss='soft_l1',f_scale=3,x_scale='jac',max_nfev=4000);p=s.x;np.save('work/bund123.npy',p)
    f,v1,v2,pt,pl,X,G=un3(p);r,ax,g,top,ft=res3(p,True)
    print('f',round(f),'cost',round(s.cost,1),'eyes',v1[3:].round(),v2[3:].round())
    for nm,a in zip(('ports1','ports2','plugs1','plugs2'),r):print(nm,a.round(1).tolist())
    print('axis',ax[0].round(1),ax[1].round(1),'g',g.round(1).tolist(),np.round(top,1),np.round(ft,1));print('ports',pt.round(1),'plugs',pl.round(1),'bosses',G.round(1).tolist())
    for k,x,e1,e2 in zip(N,X,r[4],r[5]):print('%-8s'%k,x.round(1),e1.round(1),e2.round(1))
