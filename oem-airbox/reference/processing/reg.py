import numpy as np,itertools
from scipy.optimize import least_squares
d=np.load('car.npz');v=d['v']
L=np.load('L.npy',allow_pickle=True).item()
def ringfit(c,w,rad,name):
    # fit cylinder axis near mouth, report edge
    w=np.array(w,float);w/=np.linalg.norm(w);c=np.array(c,float)
    for it in range(6):
        q=v-c;h=q@w;r=np.linalg.norm(q-h[:,None]*w,axis=1)
        m=(r<rad+12)&(r>rad-14)&(abs(h)<40)
        he=np.percentile(h[m],99.3)
        m2=m&(h>he-9)&(h<he+1)
        P=q[m2];
        s=np.linalg.svd(P-P[h[m2]>he-4].mean(0) if (h[m2]>he-4).sum()>10 else P-P.mean(0),full_matrices=False)[2]
        # rim plane from outermost points per angular sector
        a=np.cross(w,[.3,.5,.8]);a/=np.linalg.norm(a);b=np.cross(w,a);q2=q[m];th=np.arctan2(q2@b,q2@a);k=((th+np.pi)/(2*np.pi)*48).astype(int);E=np.array([q2[k==j][np.argmax((q2@w)[k==j])] for j in range(48) if (k==j).sum()>3])
        med=np.median(E@w);E=E[abs(E@w-med)<6]
        C=E.mean(0);ww=np.linalg.svd(E-C)[2][2];ww*=np.sign(ww@w);rr=np.linalg.norm(E-C-((E-C)@ww)[:,None]*ww,axis=1)
        # algebraic circle
        a=np.cross(ww,[.3,.5,.8]);a/=np.linalg.norm(a);b=np.cross(ww,a);x=(E-C)@a;y=(E-C)@b
        sol=np.linalg.lstsq(np.c_[2*x,2*y,np.ones(len(x))],x*x+y*y,rcond=None)[0];R=np.sqrt(sol[2]+sol[0]**2+sol[1]**2)
        c=c+C+sol[0]*a+sol[1]*b;w=ww
    print(name,'c',c.round(1),'w',w.round(3),'rim R',R.round(1),'n',len(E),'resid',np.std(np.hypot(x-sol[0],y-sol[1])-R).round(2))
    # inner & outer radius profile
    q=v-c;h=q@w;r=np.linalg.norm(q-h[:,None]*w,axis=1)
    for z in range(-60,4,6):
        m=(abs(h-z)<3)&(r<65)&(r>25);
        if m.sum()>20:
            H,e=np.histogram(r[m],bins=np.arange(25,65,1.));t=np.argsort(-H)[:5];print('  ',z,[(int(e[i]),int(H[i])) for i in sorted(t)])
    return c,w,R
N=ringfit((148,76,48),(1,0,0),43,'nozzle');Pt=ringfit((-103,-88,-52),(-.9,-.35,-.1),40,'port')
def tip(c,r,w):
    c=np.array(c,float);w=np.array(w,float);w/=np.linalg.norm(w);m=np.linalg.norm(v-c,axis=1)<r;Q=v[m];h=(Q-c)@w;M=Q[h>np.percentile(h,85)];return M.mean(0)
C=tip((38,-57,-185),28,(0,-.3,-1));T=tip((69,-106,69),22,(.1,-.6,.8));print('cup',C,'peg',T)
np.save('S.npy',dict(N=N,P=Pt,C=C,T=T),allow_pickle=True)
