import numpy as np,base64
b=base64.b64decode(open('project/w/0224a615/project/front_apron_right.stl.txt').read())
n=np.frombuffer(b,'<u4',1,80)[0];d=np.dtype([('n','<f4',3),('v','<f4',(3,3)),('a','<u2')])
T=np.frombuffer(b,d,n,84)['v'].astype(float)
N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);A=np.linalg.norm(N,axis=1);N/=A[:,None]
L=np.linalg.norm(T-np.roll(T,-1,1),axis=2)
V,i=np.unique(T.reshape(-1,3),axis=0,return_inverse=True);i=i.reshape(-1,3)
from collections import defaultdict
e=defaultdict(list)
for k,t in enumerate(i):
    for a in range(3):e[tuple(sorted((t[a],t[(a+1)%3])))].append(k)
P=np.array([-443.,-215.])
def inside(t,p):
    a,b_,c=t[:,:2];s=[((q-p0)[0]*(p-p0)[1]-(q-p0)[1]*(p-p0)[0]) for p0,q in((a,b_),(b_,c),(c,a))];return all(x>=0 for x in s) or all(x<=0 for x in s)
for k in range(n):
    if inside(T[k],P):
        print('tri',k,np.round(T[k],2).tolist(),'area',round(A[k]/2,1),'n',np.round(N[k],3))
        for a in range(3):
            q=[m for m in e[tuple(sorted((i[k][a],i[k][(a+1)%3])))] if m!=k]
            for m in q:print('    nb',m,'dot',round(N[k]@N[m],5),'area',round(A[m]/2,2),'maxL',round(L[m].max(),1),'orient', )
