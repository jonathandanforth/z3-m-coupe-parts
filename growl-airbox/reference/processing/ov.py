import numpy as np,cv2,pycolmap as pc
d=np.load('car.npz');v,f=d['v'],d['f'];T=np.load('T.npy',allow_pickle=True).item();R=pc.Reconstruction('sp/0');cam=list(R.cameras.values())[0]
W=((v-T['t'])@T['R'])/T['s'];n=np.cross(W[f[:,1]]-W[f[:,0]],W[f[:,2]]-W[f[:,0]]);n/=np.linalg.norm(n,axis=1)[:,None]+1e-12
out=[]
for i in R.images.values():
    if i.name[:4] not in('0832','0831','0829'):continue
    M=i.cam_from_world().matrix();Y=W@M[:,:3].T+M[:,3];fo,cx,cy,k=cam.params;u=Y[:,:2]/Y[:,2:];p=(u*(1+k*(u**2).sum(1,keepdims=True))*fo+[cx,cy])
    im=cv2.imread('img/'+i.name);L=im.copy();c=Y[f].mean(1);o=np.argsort(-c[:,2]);nc=n@M[:,:3].T
    P=(p[f]*8).astype(int);s=(60+190*abs(nc[:,2])).astype(int)
    for j in o:
        if c[j,2]>0:cv2.fillConvexPoly(L,P[j],(int(s[j]),int(s[j]*.6),40),shift=3)
    out.append(cv2.resize(cv2.addWeighted(im,.45,L,.55,0),(660,1173)))
cv2.imwrite('ov.png',np.hstack(out))
