import numpy as np,pycolmap as pc
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
d=np.load('car.npz');D=lambda p:np.stack([-p[...,1],p[...,0],p[...,2]],-1)
v=D(d['v']);f=d['f'];T=np.load('T.npy',allow_pickle=True).item();R=pc.Reconstruction('sp/0')
im={i.image_id:i for i in R.images.values()}
Q=np.array([p.xyz for p in R.points3D.values() if p.error<2 and p.track.length()>=3]);Q=D(T['s']*Q@T['R'].T+T['t'])
C=np.array([p.color for p in R.points3D.values() if p.error<2 and p.track.length()>=3])/255
print(len(Q));np.savez('bay.npz',q=Q,c=C)
def cut(ax,z,a,b,A):
    t=v[f];s=t[:,:,ax]-z;m=(s.min(1)<0)&(s.max(1)>0);t=t[m];s=s[m]
    for i,j in((0,1),(1,2),(2,0)):
        k=s[:,i]*s[:,j]<0;w=(s[k,i]/(s[k,i]-s[k,j]))[:,None];p=t[k,i]+w*(t[k,j]-t[k,i]);A.plot(p[:,a],p[:,b],'k.',ms=1.2)
F,Ax=plt.subplots(3,4,figsize=(20,16));Ax=Ax.ravel()
for A,z in zip(Ax[:8],(75,50,20,-10,-45,-75,-100,-150)):
    cut(2,z,0,1,A);m=abs(Q[:,2]-z)<22;A.scatter(Q[m,0],Q[m,1],c=C[m]*.8,s=14);A.set_title(f'Z={z}')
    A.set_xlim(-230,260);A.set_ylim(190,-190);A.grid(alpha=.3);A.set_aspect('equal')
for A,y in zip(Ax[8:],(-90,-40,20,80)):
    cut(1,y,0,2,A);m=abs(Q[:,1]-y)<22;A.scatter(Q[m,0],Q[m,2],c=C[m]*.8,s=14);A.set_title(f'Y={y}');A.set_xlim(-230,260);A.set_ylim(-260,200);A.grid(alpha=.3);A.set_aspect('equal')
plt.tight_layout();plt.savefig('sec.png',dpi=95)
