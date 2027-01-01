import numpy as np
from scipy.interpolate import RBFInterpolator
from matplotlib.path import Path
from ed import h,C,rs,E_
W=np.load('w.npy') if 0 else None
# inside polygons of each piece's skin at scan (true plan) coords, y down, and boxes to leave out
yy,xx=np.mgrid[0:180:.5,0:250:.5];H=h[::2,::2]
def px(P,z): P=np.array(P,float);k=1-np.array(z)/C[2];return C[:2]+(P-C[:2])*np.c_[k,k]
SK={
'A':([(35,20),(60,28),(97,28),(110,38),(118,45),(113,52),(103,58),(98,64),(86,64),(80,66),(73,71),(60,79),(45,84),(38,84),(29,74),(33,50),(35,35)],[]),
'B':([(112,98),(107,146),(100,147),(88,144),(72,143),(66,143),(50,143),(47,141),(60,122),(64,108),(85,102)],[]),
'C':([(137.5,25),(158,36),(150,42),(135,53),(134,45)],[((132,36),(143,52))]),
'D':([(200,27),(204,29),(208,42),(214,56),(208,57),(196,49),(189,40),(192,34)],[]),
'E':([(146,73),(192,76),(196,90),(199,98),(206,112),(209,128),(199,138),(192,150),(187,162),(130,168),(133,152),(137,135),(139,122),(143,100)],
  [((139,84),(158,116)),((138,114),(150,172)),((186,97),(206,136)),((160,152),(186,167))]),
}
def skin(n,sm=None):
    P,bx=SK[n];m=Path(P).contains_points(np.c_[xx.ravel(),yy.ravel()]).reshape(xx.shape)
    for a,b in bx: m&=~((xx>a[0])&(xx<b[0])&(yy>a[1])&(yy<b[1]))
    if n=='E': # strip outside the long rib back in
        m|=(xx>129)&(xx<140)&(yy>140)&(yy<168)&(xx>(140-(yy-138)*.24+1.5))
    m&=np.isfinite(H);q=np.c_[xx[m],yy[m]];z=H[m]
    i=np.random.default_rng(0).permutation(len(z))[:900]
    f=RBFInterpolator(q[i],z[i],smoothing=dict(A=40,B=40,C=400,D=60,E=60)[n],kernel='thin_plate_spline',degree=1)
    r=f(q)-z;print(n,m.sum(),'fit rms %.2f'%r.std());return f
F={n:skin(n) for n in SK}
def lift(n,p):
    z=np.full(len(p),3.)
    for _ in range(20): q=px(p,z);z=.5*z+.5*np.clip(F[n](q),0,30)
    return np.c_[px(p,z),z]
if __name__=='__main__':
    for k,P in E_.items():
        Q=lift(k[0],rs(P,50));print(k,'len %.1f chord %.1f'%(np.linalg.norm(np.diff(Q,axis=0),axis=1).sum(),np.linalg.norm(Q[-1]-Q[0])),'z',Q[::7,2].round(1))
    import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
    fig,a=plt.subplots(figsize=(15,11));a.imshow(H,cmap='gray',extent=(0,250,180,0),vmin=-1,vmax=25)
    for k,P in E_.items(): Q=lift(k[0],rs(P,50));a.plot(Q[:,0],Q[:,1],lw=2,label=k)
    for n,(P,b) in SK.items():
        a.plot(*np.array(P+P[:1]).T,'w--',lw=.7)
        c=np.full(xx.shape,np.nan);lo,hi=np.min(P,0)-6,np.max(P,0)+6;m=(xx>lo[0])&(xx<hi[0])&(yy>lo[1])&(yy<hi[1]);c[m]=F[n](np.c_[xx[m],yy[m]]);a.contour(xx,yy,c,levels=range(0,26,2),colors='y',linewidths=.6)
    a.legend();plt.tight_layout();plt.savefig('sf.png',dpi=85)
