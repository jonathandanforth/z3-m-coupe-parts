import numpy as np,trimesh,json
from scipy.spatial import cKDTree as T
B='m-coupe-master/body-update-2026-12-27/'
rng=np.random.default_rng(0)
D=np.array(json.load(open('ducktail-spoiler/fitted/scan-to-ducktail.json'))['matrix'])
def dense(i,n):
    s=trimesh.load(''+i,file_type='glb');g=s.graph.nodes_geometry[0];T0,k=s.graph[g];m=s.geometry[k].copy();m.apply_transform(T0)
    p,f=trimesh.sample.sample_surface(m,n,seed=0);b=trimesh.triangles.points_to_barycentric(m.triangles[f],p);uv=(m.visual.uv[m.faces[f]]*b[:,:,None]).sum(1)
    t=np.asarray(m.visual.material.baseColorTexture.convert('RGB'));return p,t[((1-uv[:,1])%1*(t.shape[0]-1)).astype(int),(uv[:,0]%1*(t.shape[1]-1)).astype(int)],m.face_normals[f]
P,C,N=dense('d0334af9-d449-4250-bdba-1969ec64c24b',3000000)
C=C.astype(int);y=(C[:,0]>110)&(C[:,1]>75)&(C[:,2]<C[:,0]*.62)
Q=[];QN=[]
for n,m in(('rear_bumper',0),('quarter',1),('hatch',0)):
    M=trimesh.load(B+n+'.stl');p,f=trimesh.sample.sample_surface(M,40000,seed=1);nn=M.face_normals[f];Q.append(p);QN.append(nn)
    if m:Q.append(p*[-1,1,1]);QN.append(nn*[-1,1,1])
Q=np.vstack(Q);QN=np.vstack(QN);k=(QN*np.stack([Q[:,0]/900,(Q[:,1]-2500)/700,0*Q[:,0]+.1],1)).sum(1)>.15;Q=Q[k];QN=QN[k]
t=T(Q)
best=None
for y0 in range(3000,3301,50):
    F=np.diag([-1.,-1,1,1]);F[:3,3]=[0,y0,809];M=F@D;Z=P@M[:3,:3].T+M[:3,3]
    k=y&(np.abs(Z[:,0])<950)&(Z[:,1]>2350)&(Z[:,1]<3500)&(Z[:,2]>220)&(Z[:,2]<1300);Y=P[k];Y=Y[rng.choice(len(Y),min(40000,len(Y)),0)]
    for i in range(100):
        s0=2 if i>50 else 8;Z=Y[::s0]@M[:3,:3].T+M[:3,3];e,j=t.query(Z,workers=-1);o=e<max(9,150*.94**i);q,n=Q[j[o]],QN[j[o]];z=Z[o]
        c0=np.array([0,2900,600.]);r=((q-z)*n).sum(1);J=np.c_[np.cross(z-c0,n),n]/1.;J[:,:3]/=500
        if i>60: J=np.c_[J,((z-c0)*n).sum(1)/500]
        x=np.linalg.lstsq(J.T@J+np.eye(J.shape[1])*1e-3*len(z)*1e-3,J.T@r,rcond=None)[0];w=x[:3]/500;th=np.linalg.norm(w)
        R=trimesh.transformations.rotation_matrix(th,w)[:3,:3] if th>1e-12 else np.eye(3);R=R*(1+(x[6]/500 if len(x)>6 else 0))
        K=np.eye(4);K[:3,:3]=R;K[:3,3]=c0+x[3:6]-R@c0;M=K@M
    e,_=t.query(Y@M[:3,:3].T+M[:3,3]);q=np.percentile(e,[50,80,95]);print(y0,q.round(1),'scale',(np.cbrt(abs(np.linalg.det(M[:3,:3])))/1000).round(4),len(Y))
    if best is None or q[0]<best[0]:best=(q[0],M)
M=best[1];np.save('project/w/scan/MR.npy',M);print(M.round(3))
