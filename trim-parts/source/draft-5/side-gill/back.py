import sys
from gs import *
z=np.load('gC.npy'); o,P,S,kn=model(z); ref=lambda y:779.5+(y-330)*(816-779.5)/480; Ms=lambda X:X@MX
T=o['TF']; L=o['L']; R=o['R']; B_,C_,D_=L[0],L[-1],T[0]
V2=dict(c=[((363,197),D_),((334.4,249.6),C_),((50,120.4),B_)],t=[(60,74.4),(89.6,79),(180,117),(283,159.4),(340,182),(52,82),(50.5,100)],l=[(115,152),(200,190),(300,235)],r=[(349,223)])
V1=dict(c=[((326,242.4),D_),((282,276),C_),((88,57.4),B_)],t=[(109,20.6),(140,42),(220,128),(300,208),(100,32)],l=[(140,118),(200,185),(250,241)],r=[(304,259)])
c0=np.array([200,150.])
def fit(A):
    best=None
    for az in np.arange(0,2*np.pi,np.pi/3):
        for s_ in(1,-1):
            # look from behind (+x of the mirrored part)
            f=lambda q:np.r_[np.concatenate([cam(q[6]*1000,q[:3],q[3:6]*100,Ms(p)[None],c0)-np.array(u) for u,p in A['c']]).ravel(),dist(np.array(A['t']),cam(q[6]*1000,q[:3],q[3:6]*100,Ms(T),c0)),dist(np.array(A['l']),cam(q[6]*1000,q[:3],q[3:6]*100,Ms(L),c0)),dist(np.array(A['r']),cam(q[6]*1000,q[:3],q[3:6]*100,Ms(R),c0)),(q[6]-.9)/.15]
            fw=np.array([-1.,0,0]) # camera looks toward -x (outward side of the right gill is -x)
            up=np.array([0,np.sin(az),np.cos(az)]); right=np.cross(fw,up); Rm=np.array([right,-up,fw]); r=cv2.Rodrigues(Rm)[0].ravel(); c=Ms(T).mean(0); t=-Rm@c+np.array([0,0,1400.])
            try: s=least_squares(f,np.r_[r,t/100,.9],max_nfev=150)
            except Exception: continue
            Y=Ms(T)@cv2.Rodrigues(s.x[:3])[0].T+s.x[3:6]*100
            if Y[:,2].min()<100: continue
            if best is None or s.cost<best[0].cost: best=(s,f(s.x))
    return best
b1,b2_=fit(V1),fit(V2); 
for b in(b1,b2_): print('cost',round(b[0].cost,2),'f',b[0].x[6]*1000,'res',b[1].round(1))
Q1,Q2=b1[0].x,b2_[0].x; np.savez('back.npz',Q1=Q1,Q2=Q2)
pr=lambda Q,X:cam(Q[6]*1000,Q[:3],Q[3:6]*100,X@MX,c0)
top={'U1':((128,32),(80,76)),'U2':((240,147),(239,142.4)),'U3':((311,208.4),(333,170.4)),'L1':((117,68.4),(83,118.4)),'L2':((184,143),(182,164.4)),'L3':((266,234.4),(300,215))}
for k,(a,b) in top.items():
    f=lambda X:np.r_[(pr(Q1,X[None])[0]-a),(pr(Q2,X[None])[0]-b)]; s=least_squares(f,np.array([770,560,657.])); X=s.x; print(k,'top y',X[1].round(1),'z',X[2].round(1),'x-ref',(X[0]-ref(X[1])).round(1),'res',s.fun.round(1))
