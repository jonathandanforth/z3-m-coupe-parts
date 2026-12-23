import numpy as np,sys
o=np.loadtxt('/tmp/q.txt.out');d,X=o[:,0],o[:,1:4];b=o[:,4].astype(int);fc=o[:,5].astype(int)
B=np.load('B.npy',allow_pickle=True).item();T=np.load('Tb.npz');R,t=T['R'],T['t'];g=lambda k:R@B[k]+t
far=np.ones(len(d),bool)
for k,r in(('maf',70),('fun',62),('tab',34)):far&=np.linalg.norm(X-g(k),axis=1)>r
print('closest (away from ports and tab):',np.percentile(d[far],[0,.1]).round(1),'points inside',(d[far]<0).sum(),'<5mm',(d[far]<5).sum(),'<10',(d[far]<10).sum())
m=far&(d<12)
if m.any():
    from scipy.ndimage import label
    k=np.round(X[m]/12).astype(int);k-=k.min(0);G=np.zeros(k.max(0)+1,bool);G[tuple(k.T)]=1;l,n=label(G,np.ones((3,3,3)));L=l[tuple(k.T)]
    for i in np.argsort(-np.bincount(L)[1:])[:10]+1:
        q=L==i;Y=X[m][q];D=d[m][q];j=D.argmin();print('cluster',q.sum(),'min',D[j].round(1),'at',Y[j].round(),'box',Y.min(0).round(),Y.max(0).round(),'body',np.unique(b[m][q]),'faces',np.unique(fc[m][q])[:8])
