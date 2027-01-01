import numpy as np
from car import *
from fa import P as AP,z as az
from scipy.interpolate import RBFInterpolator
from matplotlib.path import Path
from asm import px
from ed import hs
w=np.load('W.npz');W,c,o=w['W'],w['c'],w['o']
f=lambda n,q:(raw(TA(n,q))-c)@W.T-o
def skinpts(n,step=3.):
    P,bx=__import__('sf').SK[n];P=np.array(P,float);lo,hi=P.min(0),P.max(0);x,y=np.meshgrid(np.arange(lo[0],hi[0],step),np.arange(lo[1],hi[1],step));q=np.c_[x.ravel(),y.ravel()];q=q[Path(P).contains_points(q)]
    return f(n,np.c_[q,F[n](q)])
S1={n:skinpts(n) for n in 'EBCD'}
# front piece: flat face, then the raw scan on the bent face next to the inner edge
q=np.array([(x,y) for x in np.arange(33,113,3.) for y in np.arange(12,86,3.)]);poly=Path([(33,18),(50,24),(62,28),(97,28),(106,36),(88,66),(78,66),(68,72),(45,78),(30,76),(31,50)])
q=q[poly.contains_points(q)];S1['A']=f('A',np.c_[q,F['A'](q)])
rim=f('A',np.c_[px(AP,az),az])
S1['Ar']=rim[11:22]          # broken rim, up to the roof
S1['Ae']=rim[8:12]
if __name__=='__main__':
    np.set_printoptions(precision=1,suppress=True)
    P=np.vstack(list(S1.values()));np.save('pts.npy',P);print(len(P),P.min(0),P.max(0))
    i=np.random.default_rng(1).permutation(len(P))[:2500]
    g=RBFInterpolator(P[i,:2],P[i,2],smoothing=30,kernel='thin_plate_spline',neighbors=None);r=g(P[:,:2])-P[:,2]
    a=0
    for k,v in S1.items(): print(k,len(v),'rms %.2f max %.1f'%(np.sqrt((r[a:a+len(v)]**2).mean()),abs(r[a:a+len(v)]).max()));a+=len(v)
    X,Y=np.meshgrid(np.arange(-4,106,2.),np.arange(-172,6,2.));Z=g(np.c_[X.ravel(),Y.ravel()]).reshape(X.shape);np.savez('surf0.npz',X=X,Y=Y,Z=Z)
    import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
    fig,ax=plt.subplots(1,3,figsize=(20,9));cs=ax[0].contour(X,Y,Z,levels=range(-90,6,3),cmap='viridis');ax[0].clabel(cs);ax[0].set_aspect('equal')
    for k,v in S1.items(): ax[0].plot(v[:,0],v[:,1],'.',ms=2,label=k)
    ax[0].plot(rim[:,0],rim[:,1],'r-');[ax[0].plot(v[:,0],v[:,1],'k.-') for v in [f_ for f_ in []]]
    for k,v in pts.items(): v=(v-c)@W.T-o;ax[0].plot(v[:,0],v[:,1],'k.-')
    ax[0].legend()
    for y in range(-165,1,15): ax[1].plot(X[0],Z[np.argmin(abs(Y[:,0]-y))],label=str(y))
    ax[1].legend();ax[1].set_aspect('equal');ax[1].grid()
    for x in range(0,100,12): ax[2].plot(Y[:,0],Z[:,np.argmin(abs(X[0]-x))],label=str(x))
    ax[2].legend();ax[2].set_aspect('equal');ax[2].grid();plt.tight_layout();plt.savefig('surf.png',dpi=70)
