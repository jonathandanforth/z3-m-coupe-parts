import sys; sys.path.insert(0,'work/w/build')
import numpy as np, doorfield as F
from doorfield import *
from scipy.optimize import least_squares
a=np.load('work/w/nt/hs.npz'); H0=a['H']; sy,sz=a['ys'],a['zs']
YY,ZZ=np.meshgrid(sy,sz); ok=np.isfinite(H0)&(YY>=942)&(ZZ<=500)&(ZZ>=396)
# leave out the opening's inside (rear wall seen)
ok&=~((H0<-5)|((ZZ>=488)&(YY>985))|((ZZ>470)&(YY>1034)))
Yp,Zp,Hp=YY[ok],ZZ[ok],H0[ok]
def make(par,Yq,Zq,full=False):
    R=[list(r) for r in F.RIDGE]; n=len(R)
    dh=par[:6]; ex=par[6:12]
    for k in range(6): R[n-7+k][2]+=dh[k]; R[n-7+k][4]=ex[k]
    fy,fz=par[12],par[13]
    r=np.array(curve(R,14)); RL=np.array([D(u,v,668-h) for u,v,h in r[:,:3]]); RP=r[:,2:]
    FD=SP(M([(246,520),(268,562),(340,590),(450,600),(590,606),(680,650),(760,690),(960,686)])+[(958+fy,402+fz),(944+fy,424+fz),(940+fy,470),(940+fy,507),(947+fy,545),(958+fy,575)]+M([(1000,400),(262,400),(250,470)])).buffer(0)
    _d,_i=KD(RL).query(np.c_[Yq.ravel(),Zq.ravel()],k=6); w=1/(_d+.5)**2; w/=w.sum(1)[:,None]; HH,SL,EX=[(RP[_i,k]*w).sum(1).reshape(Yq.shape) for k in(0,1,2)]
    P=shapely.points(Yq,Zq); ins=lambda g:shapely.contains(g,P); dist=lambda g:shapely.distance(P,g); din=dist(LS(RL)); PIN=SP([tuple(q) for q in RL]+[D(1090,300),D(262,300)]).buffer(0)
    dout=np.where(ins(FD),dist(FD.exterior),0); t=din/(din+dout+1e-6); h=np.where(ins(PIN),HH,np.where(ins(FD),HH*(1-S3(np.clip(t,0,1)**EX)),0)); return (h,HH,SL,ins(PIN),RL,R,FD) if full else h
p0=np.r_[np.zeros(6),[1.,1,1,1,1,1],0,0]
if __name__=='__main__':
    print('points',len(Hp),'now rms',np.sqrt(np.mean((make(p0,Yp,Zp)-Hp)**2)).round(2))
    def res(p): return np.r_[make(p,Yp,Zp)-Hp,(p[:6])/4,(p[6:12]-1.1)*2,p[12:]/6]
    r=least_squares(res,p0,diff_step=.02,max_nfev=25,bounds=(np.r_[-12*np.ones(6),.5*np.ones(6),-8,-20],np.r_[8*np.ones(6),2.2*np.ones(6),14,20]),x_scale=np.r_[np.ones(6)*3,np.ones(6)*.3,4,6])
    print(r.x.round(2).tolist()); e=make(r.x,Yp,Zp)-Hp; print('rms',np.sqrt(np.mean(e**2)).round(2),'max',abs(e).max().round(1)); np.save('par.npy',r.x)
    h=make(r.x,YY,ZZ)
    for j,z in enumerate(sz):
        if z<=524: print(int(z),' '.join(f'{h[j,i]:4.0f}' for i in range(len(sy))),'|',' '.join('  . ' if not np.isfinite(H0[j,i]) else f'{H0[j,i]:4.0f}' for i in range(len(sy))))
