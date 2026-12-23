import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
B=np.load('B.npy',allow_pickle=True).item();z=np.load('bs.npz');P=z['P'].astype(float);N=z['N'].astype(float)
# tab plate plane
m=(abs(P[:,0]-153)<12)&(P[:,1]>318)&(P[:,1]<342)&(abs(P[:,2]-41)<20);Q=P[m];c=np.median(Q,0)
for i in range(8):
    q=Q-c;n=np.linalg.svd(q[(abs(q@(n if i else [1,0,0]))<(20 if i==0 else 3))],full_matrices=False)[2][2];k=abs(q@n)<3;c=Q[k].mean(0)
n*=np.sign(n[0]);print('tab plate normal',n.round(3),'at',c.round(1),'thick',np.ptp(np.percentile((Q-c)[k]@n,[5,95])).round(1),'n',k.sum())
y=327;zz=42;x=c[0]-(n[1]*(y-c[1])+n[2]*(zz-c[2]))/n[0];B['tab']=np.array([x,y,zz]);B['tabn']=n;print('slot',B['tab'].round(1))
asm=dict(dome=[68,32,0],maf=[-75,142,228],fun=[84,-101,134],tab=[116,67,263])
ax=dict(mafw=[-.084,-.9946,.06],funw=[-.17,.91,.38])
w=dict(dome=1,maf=2,fun=2,tab=1)
Rg=np.array([[1,0,0],[0,0,-1],[0,1,0.]])  # bay y-up -> z-up
def F(p):
    R=Ro.from_rotvec(p[:3]).as_matrix()@Rg;e=[w[k]*(R@B[k]+p[3:]-np.array(asm[k])) for k in asm]
    e+=[25*(R@B[k]-np.array(ax[k])) for k in ax];return np.concatenate(e)
best=min((least_squares(F,[a,b,g,0,0,0]) for a in(0,.5) for b in(0,.5) for g in(-1,-.5,0,.5,1)),key=lambda s:s.cost)
p=best.x;R=Ro.from_rotvec(p[:3]).as_matrix()@Rg;t=p[3:]
for k in asm:print(k,'car at',(R@B[k]+t).round(1),'design',asm[k],'err',(R@B[k]+t-asm[k]).round(1),np.linalg.norm(R@B[k]+t-asm[k]).round(1))
for k in ax:print(k,(R@B[k]).round(3),ax[k],np.degrees(np.arccos(np.clip(R@B[k]@ax[k]/np.linalg.norm(ax[k]),-1,1))).round(1))
print('tabn',(R@B['tabn']).round(3),'car up in design',R[:,1].round(3),'tilt',np.degrees(np.arccos(R[2,1])).round(1),'car fwd-ish(+Z)',R[:,2].round(3))
np.savez('Tb.npz',R=R,t=t);np.save('B.npy',B,allow_pickle=True)
np.savez('bayA.npz',P=(P@R.T+t).astype(np.float32),C=z['C'],N=(N@R.T).astype(np.float32))
