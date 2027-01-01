# samples the solved functions for the CAD grid
from hfit import *
import gcad0 as G
q=np.load('hfit.npy'); YY,ZZ=np.meshgrid(G.GY,G.GZ,indexing='ij')
def X(y,z): return Ff(y,z,q)+ref(y)
F0=X(YY,ZZ); t=2.5; B0=np.full(F0.shape,1e9); th=np.linspace(0,2*np.pi,20,endpoint=False)
for r in np.linspace(0,1,9)*t*.9995:
    for a in(th if r>0 else [0]): B0=np.minimum(B0,X(YY+r*np.cos(a),ZZ+r*np.sin(a))-np.sqrt(t*t-r*r))
th2=lambda P,n:P[np.linspace(0,len(P)-1,n).round().astype(int)]
k=dict(F=F0,B=B0,T=T[:,1:],L=L[:,1:],R=R[:,1:],bar=B3,yy=yy,PU=PU,PL=PL,pt=z[SL['pt']].reshape(-1,3),hq=q)
for i in(1,2,3): k[f'G{i}']=o[f'G{i}']
f=np.load('feet.npz')
# paint edge: where the wall function passes one level
np.savez('gillshape.npz',**k); print(F0.shape,abs(F0).max(),(F0-B0).min(),(F0-B0).max())
