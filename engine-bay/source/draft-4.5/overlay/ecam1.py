"""camera of engine photo 1 in the engine's own frame (u forward, q to the intake side, h up the bores)"""
import numpy as np,sys
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
W,H=1536,2048;COIL=None
def pj(v,X):R=Ro.from_rotvec(v[1:4]).as_matrix();q=(np.asarray(X,float)-v[4:7])@R.T;return v[0]*q[:,:2]/q[:,2:]+(W/2,H/2)
u0=196.5-45.5-0.          # first bore, engine frame: middle of the first two head bolts
CYL=[u0-91*i for i in range(6)]
F=lambda x,y:(250+x/1.5,650+y/1.5)
ports=[F(258,407),F(503,407),F(746,407),F(995,407),F(1248,407),F(1508,407)]
plugs=[F(570,723),F(1021,724),F(1492,725)]
jl=[F(200,551),F(900,552),F(1620,553)];vc=[F(200,206),F(900,200),F(1700,193)]
def res(p,full=False):
    v=p[:7];up,hp,qp,ucp,hcp,hport=p[7:13];o=[]
    P=pj(v,[(u+up,qp,hport) for u in CYL])-ports
    C=pj(v,[(ucp-182*i,72.,hcp) for i in range(3)])-plugs
    J=[];ln=lambda q,h,pts:[(np.interp(x,*np.array(sorted(map(tuple,pj(v,[(u,q,h) for u in np.linspace(260,-400,60)])))).T)-y) for x,y in pts]
    J=ln(82.,212.,jl);V=ln(119.,351.4,vc);N=ln(0.,0.,[(270,1259),(335,1259)])
    r=np.r_[P.ravel(),C.ravel(),J,V,N]
    if full:return dict(P=P.round(1),C=C.round(1),J=np.round(J,1),V=np.round(V,1),N=np.round(N,1))
    return np.r_[r,(v[0]-1550)/60,(up)/10,(qp-119.5)/3,(hport-303)/6]
def start(pitch):
    p=np.radians(pitch);fw=np.array((0,-np.cos(p),-np.sin(p)));rt=np.array((-1.,0,0));dn=np.cross(fw,rt);R=np.array((rt,dn,fw));C=np.array((-20.,75,250))-fw*850;return np.r_[1550,Ro.from_matrix(R).as_rotvec(),C,0,0,119.5,105,104,303]
if __name__=='__main__':
    b=None
    for pt in(5,15,25,35,45):
        s=least_squares(res,start(pt),x_scale=[100,.1,.1,.1,50,50,50,10,10,5,10,10,10],loss='soft_l1',f_scale=4)
        print(pt,round(s.cost,1))
        if b is None or s.cost<b.cost:b=s
    q=b.x;print(q.round(3));[print(k,x.tolist()) for k,x in res(q,1).items()];np.save('work/ecam1.npy',q)
    R=Ro.from_rotvec(q[1:4]).as_matrix();print('looks along',R[2].round(3))
