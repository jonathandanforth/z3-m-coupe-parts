"""Stiffer floor fit: a real pinhole camera (7 unknowns) in place of a free homography. Unit: one tile."""
import numpy as np,cv2
from scipy.optimize import least_squares
from grid import G
from rect import load
def fit(k,extra=0):
    s,g=G[k]; im=load(k); hh,w=im.shape[:2]; p=np.array(list(g.values()),float)*s; q=np.array(list(g),float); q3=np.c_[q,np.zeros(len(q))]
    def pr(v,X):
        f=v[0]*1000; K=np.array([[f,0,w/2],[0,f,hh/2],[0,0,1.]]); r,_=cv2.Rodrigues(v[1:4]); Y=X@r.T+v[4:7]; u=Y@K.T; return u[:,:2]/u[:,2:]
    b=None
    for f0 in(1.2,1.6,2.2):
        K=np.array([[f0*1000,0,w/2],[0,f0*1000,hh/2],[0,0,1.]]); _,r,t=cv2.solvePnP(q3,p,K,None); r=r.ravel();t=t.ravel()
        o=least_squares(lambda v:(pr(v,q3)-p).ravel(),np.r_[f0,r,t],loss='soft_l1',f_scale=4,x_scale=np.r_[.3,.1,.1,.1,.3,.3,.3]); b=o if b is None or o.cost<b.cost else b
    v=b.x; f=v[0]*1000; K=np.array([[f,0,w/2],[0,f,hh/2],[0,0,1.]]); r,_=cv2.Rodrigues(v[1:4]); C=-r.T@v[4:7]
    def back(px,z=0.): # px in full image pixels, z height above the floor in tiles
        d=(np.linalg.inv(K)@np.c_[px,np.ones(len(px))].T).T@r; t=(-abs(z)*np.sign(-C[2])-C[2])/d[:,2]; return (C+t[:,None]*d)[:,:2]
    return dict(f=f,C=C,res=pr(v,q3)-p,back=back,s=s,w=w)
if __name__=='__main__':
    F={k:fit(k) for k in 'abd'}
    for k,o in F.items(): print(k,'f',round(o['f']),'image w',o['w'],'cam tiles',o['C'].round(2),'rms px',np.sqrt((o['res']**2).sum(1).mean()).round(2),'max',np.abs(o['res']).max().round(1))
    a=F['a']; z=2048/1229; h=lambda x,mm:mm/310
    def D(o,p,q,mm,sc): r=o['back'](np.array([p,q],float)*sc,mm/310); return np.linalg.norm(r[0]-r[1])
    t=D(a,(736,113),(714,291),4,z); print('triangle tiles',t.round(4),'-> tile',(150/t).round(1))
