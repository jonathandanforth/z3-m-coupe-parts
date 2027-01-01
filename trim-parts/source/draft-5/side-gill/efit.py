from bar import *
from scipy.interpolate import CubicSpline, PchipInterpolator
ref=lambda y:779.5+(np.asarray(y)-330)*(816-779.5)/480
T,L,R,CT,CL,PU,PL=[o[k] for k in('TF','L','R','CT','CL','PU','PL')]
p=np.load('bar.npy'); B3=surf(p)
def poly(y,z,c,ni=6,nj=3): u=(np.asarray(y)-565)/250; w=(np.asarray(z)-657)/48; return sum(c[nj*i+j]*u**i*w**j for i in range(ni) for j in range(nj))
TO=CubicSpline(np.r_[0,np.cumsum(np.linalg.norm(np.diff(T[:,1:],axis=0),axis=1))],T[:,1:])
iT=np.argsort(T[:,1]); up=T[T[:,2]>690]; up=up[np.argsort(up[:,1])]; zT=lambda y:np.polyval(ZT,(np.asarray(y)-565)/250)
m=up[:,1]>350; ZT=np.polyfit((up[m,1]-565)/250,up[m,2],3)
LT,LB=3.5,8.
def sxp(v): return np.where(v<.4,np.exp(np.minimum(v,.4)),np.exp(.4)*(1+(v-.4)+(v-.4)**2*.0))
def Ef(y,z,c): 
    u=(np.asarray(y)-565)/250; r=c[18]+c[19]*u+c[20]*u*u; s=c[21]+c[22]*u+c[23]*u*u
    return poly(y,z,c)-r*sxp((np.asarray(z)-zT(y))/LT)-s*sxp(-(np.asarray(z)-610)/LB)
bd=[PTS.index(k) for k in('TL','BL','TR','BR','bf','br')]; PT=z[SL['pt']].reshape(-1,3)[bd]
if PT[0,0]<600: PT=np.array([o['pt'][i] for i in bd]) if 'pt' in o else PT
data=[(T[::4],1.),(L[::3],1.),(R[::3],1.),(CT[::4],5.),(CL[::4],1.2),(PT[:4]-[.6,0,0],.8),(PT[4:]-[2.5,0,0],1.)]+[(B3[i_,j_][None]-[.3,0,0],1.) for i_ in np.flatnonzero(((yy>371)&(yy<386))|((yy>705)&(yy<797)))[::3] for j_ in(0,-1)]
def rs2(c,full=0):
    r=[(Ef(D[:,1],D[:,2],c)-D[:,0]+ref(D[:,1]))/s for D,s in data]; 
    if full: return [(a*s).round(1) for a,(D,s) in zip(r,data)]
    return np.r_[np.concatenate(r),c[18:]*.03,c[6:12]*.1,c[12:18]*.15]
if __name__=='__main__':
    print('PT',(PT-np.c_[ref(PT[:,1]),0*PT[:,1:]]).round(1).tolist()); print('zT',ZT)
    best=None
    for LT in(2.5,3.5,5):
        for LB in(5,8,12):
            s=least_squares(rs2,np.zeros(24),loss='soft_l1'); 
            if best is None or s.cost<best[0]: best=(s.cost,LT,LB,s.x)
            print(LT,LB,round(s.cost,2))
    _,LT,LB,c=best; np.savez('efit.npz',c=c,LT=LT,LB=LB,ZT=ZT)
    for k,a in list(zip('T L R CT CL badge bar'.split(),rs2(c,1)))+[('bar foot',[np.round(float(q[0]),1) for q in rs2(c,1)[7:]])]: print(k,list(map(float,a)))
    for y in(330,360,400,450,500,580,660,740,800): print(y,[(zz,round(float(Ef(y,zz,c)),1)) for zz in(612,624,634,645,657,670,685,695,700,705)])
    for k in range(0,len(yy),8):
        b=B3[k]; print('bar y',yy[k].round(0),'zc',b[12,2].round(1),'half',((b[0,2]-b[-1,2])/2).round(1),'base u',(b[0,0]-ref(yy[k])).round(1),'base l',(b[-1,0]-ref(yy[k])).round(1),'crown',(b[:,0].max()-ref(yy[k])).round(1),'E',Ef(yy[k],b[12,2],c).round(1))
    for n_,Q in(('PU',PU),('PL',PL)): print(n_,[(a[1].round(0),a[2].round(1),(a[0]-ref(a[1])).round(1),Ef(a[1],a[2],c).round(1)) for a in Q[::8]])
    for n_ in('CT','CL'): print(n_,[(a[1].round(0),a[2].round(1)) for a in o[n_][::8]])
    for n_ in('G1','G2','G3'): print(n_,[(a[1].round(0),a[2].round(1),(a[0]-ref(a[1])).round(1),Ef(a[1],a[2],c).round(1)) for a in o[n_][::8]])
