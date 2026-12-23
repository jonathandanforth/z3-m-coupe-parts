import numpy as np
from scipy import ndimage as ni
d=np.load('box.npz');v,f=d['v'],d['f']
a,b,c=v[f[:,0]],v[f[:,1]],v[f[:,2]]
A=np.linalg.norm(np.cross(b-a,c-a),axis=1)/2
print('extent',np.ptp(v,axis=0).round(),'signed vol L',round((np.einsum('ij,ij->i',a,np.cross(b,c)).sum()/6)/1e6,2))
rng=np.random.default_rng(0);h=2.0
k=np.ceil(A/(.6*h*h/4)).astype(int).clip(1);i=np.repeat(np.arange(len(f)),k)
r=rng.random((len(i),2));m=r.sum(1)>1;r[m]=1-r[m]
P=a[i]*(1-r.sum(1))[:,None]+b[i]*r[:,:1]+c[i]*r[:,1:]
lo=v.min(0)-12;n=((v.max(0)+12-lo)/h).astype(int)+1
S=np.zeros(n,bool);S[tuple(((P-lo)/h).astype(int).T)]=1
def hits(S,ax):
    p=np.maximum.accumulate(S,ax);q=np.flip(np.maximum.accumulate(np.flip(S,ax),ax),ax);return p.astype(np.int8)+q
H=sum(hits(S,x) for x in range(3))
for need in(4,5,6):
    I=(H>=need);I=ni.binary_opening(I,iterations=3);l,_=ni.label(I);I=l==np.bincount(l.ravel())[1:].argmax()+1
    print('need',need,'L',round(I.sum()*h**3/1e6,2))
    for o in(15,20,25,30):
        dt=ni.distance_transform_edt(I)>o/h; core=ni.distance_transform_edt(~dt)<=o/h; print('   without necks thinner than',2*o,'mm:',round((core&I).sum()*h**3/1e6,2), 'inner -3mm wall:',round((ni.distance_transform_edt(core&I)>1.5).sum()*h**3/1e6,2))
    if need==5: np.save('I.npy',I)
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
I=np.load('I.npy');F,X=plt.subplots(3,4,figsize=(16,12))
for r in range(3):
    for j,q in enumerate((.25,.42,.58,.75)):
        z=int(n[r]*q);X[r,j].imshow(np.take(I,z,r)*1+np.take(S,z,r)*2.,origin='lower');X[r,j].set_title(f'ax{r} {z*h+lo[r]:.0f}')
plt.tight_layout();plt.savefig('vol.png',dpi=65)
