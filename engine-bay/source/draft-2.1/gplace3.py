import trimesh,numpy as np
from gplace import R24,G
from scipy.spatial import cKDTree
z=np.load('growl_T.npz');T={k:z[k] for k in z}
m=trimesh.load(G+'assembly.stl');t=cKDTree(m.vertices);rng=np.random.default_rng(0)
g0=dict(tub=(5,-25,111),lid=(5,-25,237),horn=(69,-122,101),runner=(57,-80,118))
for n,g in g0.items():
    p=trimesh.load(G+n+'.stl');c=p.bounds.mean(0);V=p.vertices[rng.permutation(len(p.vertices))[:400]];best=(0,)
    for r in R24:
        Q=(V-c)@r.T+g;D=[]
        for q,l in zip(Q,t.query_ball_point(Q,9)):D.append(t.data[l]-q)
        D=np.concatenate(D) if D else np.zeros((0,3))
        if not len(D):continue
        k,ct=np.unique(np.round(D/.1).astype(int),axis=0,return_counts=True);j=ct.argmax()
        x=D[(abs(D-k[j]*.1)<.12).all(1)].mean(0);s=(t.query(Q+x)[0]<.05).mean()
        if s>best[0]:best=(s,r,np.array(g)+x)
    s,r,x=best;print(n,'exact vertex matches %.2f'%s,x.round(3),r.tolist());T[n]=np.c_[r,x-r@c]
np.savez('growl_T.npz',**T)
