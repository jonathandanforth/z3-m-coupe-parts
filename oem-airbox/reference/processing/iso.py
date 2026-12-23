import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
d=np.load('scan/scan.npz');v=d['v']*1000;f=d['f'];c=d['c'].astype(float)
# weld duplicate verts
k,inv=np.unique(np.round(v/0.05).astype(np.int64),axis=0,return_inverse=True);inv=inv.ravel()
V=np.zeros((len(k),3));C=np.zeros((len(k),3));n=np.bincount(inv)
for i in range(3):V[:,i]=np.bincount(inv,v[:,i])/n;C[:,i]=np.bincount(inv,c[:,i])/n
F=inv[f]
# table plane: ransac-ish on tan pts, z<... 
tan=(C[:,0]>120)&(C[:,0]-C[:,2]>25)&(V[:,2]>0)
P=V[tan];h=np.histogram(P[:,1],bins=400);y0=h[1][h[0].argmax()]
P=P[abs(P[:,1]-y0)<12]
for _ in range(6):
    A=np.c_[P[:,0],P[:,2],np.ones(len(P))];s=np.linalg.lstsq(A,P[:,1],rcond=None)[0];r=P[:,1]-A@s;P=P[abs(r)<max(1.5,2*r.std())]
print('table',s,r.std(),len(P))
hgt=(V[:,1]-V[:,0]*s[0]-V[:,2]*s[1]-s[2])/np.sqrt(1+s[0]**2+s[1]**2)
keep=(hgt>3)&(V[:,2]>-60)&(V[:,2]<430)&(V[:,0]>-260)&(V[:,0]<250)
Fk=F[keep[F].all(1)]
e=np.r_[Fk[:,:2],Fk[:,1:]];g=coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(V),)*2)
nc,l=connected_components(g,False);cnt=np.bincount(l[Fk[:,0]],minlength=nc);b=np.argsort(-cnt)[:6]
for i in b:
    m=l==i;print(i,cnt[i],V[m].min(0).round(),V[m].max(0).round())
Fk=Fk[l[Fk[:,0]]==b[0]];u=np.unique(Fk);mp=np.full(len(V),-1);mp[u]=np.arange(len(u))
np.savez('scan/box.npz',v=V[u],f=mp[Fk],c=C[u])
