"""One smooth face through the fitted panel (fitp.py), and the same face pulled back square to itself by any wall thickness."""
import sys; sys.path[:0]=['work/w/b1310','work/w/build']
import numpy as np,json
from fitp import surf,P0
from build123d import *
import bspl
P={**P0,**json.load(open('work/w/b1310/fit.json'))}
kh=np.r_[0,18,36,50,np.arange(58,106,4),np.arange(108,136,6),np.arange(138,240,11),np.arange(240,262,6),275,300,346]; kx=np.r_[-kh[:0:-1],kh]
ku=np.r_[-200,-185,-172,np.arange(-164,-131,3.),-126,-116,np.arange(-100,136,14),np.arange(138,232,4.),240,250]
def dens(k,n=3): return np.r_[np.concatenate([np.linspace(a,b,n,endpoint=False) for a,b in zip(k[:-1],k[1:])]),k[-1]]
gx,gu=dens(kx),dens(ku); XX,UU=np.meshgrid(gx,gu,indexing='ij')
def off(t):
    if t==0: return surf(XX,UU,P)
    z=surf(XX,UU,P)-t
    for r in np.linspace(.08,1,16)*t:
        for a in np.linspace(0,2*np.pi,32,endpoint=False): z=np.minimum(z,surf(XX+r*np.cos(a),UU+r*np.sin(a),P)-np.sqrt(max(t*t-r*r,0)))
    return z
def spl(k): return np.r_[[0]*4,(k[1:-1]-k[0])/(k[-1]-k[0]),[1]*4]
def face(t):
    Z=off(t); a=(gx-gx[0])/(gx[-1]-gx[0]); b=(gu-gu[0])/(gu[-1]-gu[0]); from scipy.interpolate import make_lsq_spline as L,BSpline as B
    A,C=spl(kx),spl(ku); q=L(a,Z,A,3).c; c=L(b,q.T,C,3).c.T; E=B(C,B(A,c,3)(a).T,3)(b).T-Z
    ga=np.array([A[i+1:i+4].mean() for i in range(len(c))])*(gx[-1]-gx[0])+gx[0]; gb=np.array([C[i+1:i+4].mean() for i in range(c.shape[1])])*(gu[-1]-gu[0])+gu[0]      # Greville points: x and u stay exact
    G=np.dstack([np.repeat(ga[:,None],len(gb),1),np.repeat(gb[None],len(ga),0),c]); print(f'face at {t}: {c.shape}, worst {abs(E).max():.2f} mm, mean {abs(E).mean():.3f}',flush=True); return bspl.face(G,A,C)
if __name__=='__main__':
    for t in(0,3.): f=face(t); print(f.is_valid,f.bounding_box())
