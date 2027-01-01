import trimesh,numpy as np,json
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation as Ro
s=list(trimesh.load('scan/stack.glb').geometry.values())[0]; P,_=trimesh.sample.sample_surface(s,60000,seed=1); P=np.c_[-P[:,0],P[:,2],P[:,1]]*1000
I='interior/stl/'
L=lambda n:trimesh.load(I+n+'.stl')
for n in('shifter_surround','hazard_switch_frame','console_lid','shifter_ring'): print(n,L(n).bounds.round(0).tolist())
deck=[L(n) for n in('shifter_surround','console_body','hazard_switch_frame','console_lid')]
Q=np.vstack([trimesh.sample.sample_surface(m,60000,seed=2)[0] for m in deck]); T=cKDTree(Q)
b=L('shifter_surround').bounds; best=None
# scan deck: shifter ring about scan z -.13..0.03 -> choose region by scan y
d=P[(P[:,2]<215)&(P[:,2]>60)&(abs(P[:,0]-30)<125)&(P[:,1]>-140)]
for y0 in range(1250,1560,20):
    R=np.eye(3); t=np.array([-30.,y0,b[1,2]-150])
    for i in range(60):
        q=d@R.T+t; e,j=T.query(q); k=e<np.quantile(e,.6); A=d[k]; B=Q[j[k]]; ca,cb=A.mean(0),B.mean(0); U,S,W=np.linalg.svd((A-ca).T@(B-cb)); D=np.diag([1,1,np.sign(np.linalg.det(W.T@U.T))]); R=W.T@D@U.T; t=cb-R@ca
    e=np.sort(T.query(d@R.T+t)[0]); v=np.mean(e[:int(.6*len(e))]); print(y0,round(v,2),np.median(e).round(1),t.round(0),Ro.from_matrix(R).as_euler('xyz',True).round(1))
    if best is None or v<best[0]: best=(v,R,t)
v,R,t=best; np.savez('scan/align.npz',R=R,t=t); X=P@R.T+t
m=(abs(X[:,0])<15); q=X[m]; q=q[np.argsort(-q[:,2])]
print('scan mid column, car axes (Y,Z)'); 
for z in np.arange(820,560,-6): k=abs(q[:,2]-z)<3; print(z,q[k,1].mean().round(1) if k.any() else '-',end='; ')
