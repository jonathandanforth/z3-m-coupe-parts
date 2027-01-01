import numpy as np,sys
for f in sys.argv[1:]:
    b=open(f,'rb').read()
    if (len(b)-84)%50 or np.frombuffer(b,'<u4',1,80)[0]*50+84!=len(b):
        import base64;b=base64.b64decode(b)
    n=np.frombuffer(b,'<u4',1,80)[0];d=np.dtype([('n','<f4',3),('v','<f4',(3,3)),('a','<u2')])
    T=np.frombuffer(b,d,n,84)['v'].astype(float)
    V,i=np.unique(T.reshape(-1,3),axis=0,return_inverse=True);i=i.reshape(-1,3)
    N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);A=np.linalg.norm(N,axis=1);N=N/np.maximum(A,1e-30)[:,None]
    L=np.linalg.norm(T-np.roll(T,-1,1),axis=2).max(1);H=A/L
    E=np.sort(np.concatenate([i[:,[0,1]],i[:,[1,2]],i[:,[2,0]]]),1);fa=np.tile(np.arange(n),3)
    o=np.lexsort((E[:,1],E[:,0]));E=E[o];fa=fa[o]
    U,st,ct=np.unique(E,axis=0,return_index=True,return_counts=True)
    c=(N[fa[st]]*N[fa[st+1]]).sum(1);le=np.linalg.norm(V[U[:,0]]-V[U[:,1]],axis=1)
    h=np.minimum(H[fa[st]],H[fa[st+1]])
    bad=(c<.82)&(h<.05)
    print(f,'sharp edges beside slivers <0.05 mm:',bad.sum(),'length sum',round(le[bad].sum()),'mm, >10mm:',(bad&(le>10)).sum(),'sliver tris',(H<.05).sum(),(H<.01).sum())
