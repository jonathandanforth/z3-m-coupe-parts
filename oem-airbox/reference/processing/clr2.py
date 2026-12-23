import numpy as np,sys
from scipy.ndimage import label
o=np.loadtxt('/tmp/q.txt.out');d,X=o[:,0],o[:,1:4];b=o[:,4].astype(int)
lim=float(sys.argv[1])
m=d<lim;k=np.round(X[m]/10).astype(int);k-=k.min(0);G=np.zeros(k.max(0)+1,bool);G[tuple(k.T)]=1;l,n=label(G,np.ones((3,3,3)));L=l[tuple(k.T)]
C=[]
for i in range(1,n+1):
    q=L==i;Y=X[m][q];D=d[m][q];j=D.argmin();C.append((D[j],q.sum(),Y[j].round(),Y.min(0).round(),Y.max(0).round(),b[m][q][j]))
for c in sorted(C,key=lambda c:c[0])[:14]:print(*c)
