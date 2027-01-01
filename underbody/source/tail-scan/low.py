import numpy as np
from scipy.spatial import cKDTree
for n in 'RW':
    d=np.load(f'project/w/scan/{n}e.npz');P,C=d['P'].astype(float),d['C'].astype(int)
    k=(P[:,2]<70)&(np.abs(P[:,0])<650)&(P[:,1]>2950);p=P[k];h=np.histogram(p[:,2],60);
    A=np.c_[p[:,0],p[:,1]-3100,np.ones(len(p))];c=np.array([0,0,np.median(p[:,2])])
    for _ in range(20):
        r=p[:,2]-A@c;o=np.abs(r)<10;c=np.linalg.lstsq(A[o],p[o,2],rcond=None)[0]
    Z=P[:,2]-(P[:,0]*c[0]+(P[:,1]-3100)*c[1]+c[2]);print(n,'ground',c.round(4),'n',o.mean().round(2),'spread',np.percentile(p[:,2]-A@c,[5,50,95]).round())
    yel=(C[:,0]>C[:,2]*1.35)&(C[:,0]>70)
    print(' X   lowest yellow Z @Y | lowest any Z @Y  | rearmost Y')
    for x in range(-750,751,50):
        k=(np.abs(P[:,0]-x)<12)&(Z>70);a=k&yel
        i=np.where(a)[0];i=i[np.argsort(Z[i])][:40];j=np.where(k)[0];j=j[np.argsort(Z[j])][:40]
        f=lambda q:f'{Z[q].mean():6.0f} @{P[q,1].mean():5.0f}' if len(q) else '-'
        print(f'{x:5d} {f(i)} | {f(j)} | {P[k,1].max():.0f}')
    np.savez(f'project/w/scan/{n}g.npz',P=np.c_[P[:,:2],Z].astype('f4'),C=d['C'])
