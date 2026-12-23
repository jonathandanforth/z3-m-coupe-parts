import numpy as np
from scipy.optimize import least_squares
d=np.load('bs.npz');P=d['P'].astype(float);C=d['C'].astype(int);N=d['N'].astype(float)
B={}
# dome
c=np.array([-1,122-18,31.])
for i in range(8):
    q=P-c;r=np.linalg.norm(q,axis=1);m=(r<26)&(q[:,1]>2)&(r>10)
    s=least_squares(lambda p:np.linalg.norm(P[m]-p[:3],axis=1)-p[3],[*c,17],loss='soft_l1',f_scale=1.);c=s.x[:3]
m2=(np.hypot(P[:,0]-c[0],P[:,2]-c[2])<6)
print('dome centre',c.round(1),'r',s.x[3].round(1),'top',np.percentile(P[m2,1],97).round(1),'rms',np.sqrt(np.mean((np.linalg.norm(P[m]-c,axis=1)-s.x[3])**2)).round(2))
for y in range(96,124,3):
    k=abs(P[:,1]-y)<1.2;h=np.hypot(P[k,0]-c[0],P[k,2]-c[2]);h=h[h<34];print('  y',y,'radii',np.percentile(h,[10,50,90]).round(1),len(h))
B['dome']=np.array([c[0],np.percentile(P[m2,1],97),c[2]])
def cyl(c,w,R,z0,z1,out,name):
    c=np.array(c,float);w=np.array(w,float);w/=np.linalg.norm(w)
    for it in range(12):
        q=P-c;h=q@w;rv=q-h[:,None]*w;r=np.linalg.norm(rv,axis=1);nn=(N*rv).sum(1)/r;tol=12 if it<4 else 5
        m=(abs(r-R)<tol)&(h>z0)&(h<z1)&(abs(N@w)<.4)&((nn*out)>.7)
        a=np.cross(w,[.3,.5,.8]);a/=np.linalg.norm(a);b=np.cross(w,a)
        def F(p):
            W=w+p[2]*a+p[3]*b;W/=np.linalg.norm(W);Q=P[m]-(c+p[0]*a+p[1]*b);return np.linalg.norm(Q-(Q@W)[:,None]*W,axis=1)-p[4]
        s=least_squares(F,[0,0,0,0,R],loss='soft_l1',f_scale=1.);p=s.x;c=c+p[0]*a+p[1]*b;w=w+p[2]*a+p[3]*b;w/=np.linalg.norm(w);R=p[4]
    q=P-c;h=q@w;rv=q-h[:,None]*w;r=np.linalg.norm(rv,axis=1);k=abs(r-R)<4
    th=np.arctan2(rv@b,rv@a);bins=((th+np.pi)/(2*np.pi)*24).astype(int);cov=len(np.unique(bins[m]))
    tip=[np.percentile(h[k&(bins==j)&(h<z1+15)],98) for j in range(24) if (k&(bins==j)&(h<z1+15)).sum()>15];t=np.median(tip)
    print(name,'axis',w.round(3),'R',round(R,1),'n',m.sum(),'arc',cov,'/24 rms',np.std(F(p)).round(2),'tip',t.round(1),'spread',np.std(tip).round(1),'mouth',(c+t*w).round(1))
    return c+t*w,w,R
B['maf'],B['mafw'],B['mafR']=cyl([-11,368,-62],[-.26,.05,.96],40,-18,10,1,'maf')
B['fun'],B['funw'],B['funR']=cyl([35,208,180],[0,.4,-.9],38,-18,10,1,'fun')
np.save('B.npy',B,allow_pickle=True)
