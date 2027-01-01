import numpy as np,sys
for f in sys.argv[1:]:
    b=open(f,'rb').read()
    if b[:5]==b'solid' or not (len(b)-84)%50==0:
        import base64
        try:b=base64.b64decode(b)
        except Exception as e:print(f,'not raw',b[:60]);continue
    n=np.frombuffer(b,'<u4',1,80)[0];d=np.dtype([('n','<f4',3),('v','<f4',(3,3)),('a','<u2')])
    T=np.frombuffer(b,d,n,84)['v'].astype(float)
    V,i=np.unique(T.reshape(-1,3),axis=0,return_inverse=True);i=i.reshape(-1,3)
    deg=(i[:,0]==i[:,1])|(i[:,1]==i[:,2])|(i[:,0]==i[:,2])
    N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);A=np.linalg.norm(N,axis=1);N=N/np.maximum(A,1e-30)[:,None]
    E=np.sort(np.concatenate([i[:,[0,1]],i[:,[1,2]],i[:,[2,0]]]),1);fa=np.tile(np.arange(n),3)
    o=np.lexsort((E[:,1],E[:,0]));E=E[o];fa=fa[o]
    U,st,ct=np.unique(E,axis=0,return_index=True,return_counts=True)
    two=ct==2;c=(N[fa[st[two]]]*N[fa[st[two]+1]]).sum(1)
    print(f,'tri',n,'deg',deg.sum(),'zero area',(A<1e-9).sum(),'open',(ct==1).sum(),'multi',(ct>2).sum(),'sharp',(c<.82).sum(),'folded',(c<-.5).sum())
