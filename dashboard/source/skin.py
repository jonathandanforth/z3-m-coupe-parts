import pickle,numpy as np,cv2; from relief import *; from view import actor,shot
d,p=pickle.load(open('pods.pkl','rb')); A=[]
oD=np.array([[616,891,794],[525,866,826],[544,919,795]],float); PK=[d.hit(np.array(q,float))[0] for q in([(394,804),(476,800),(485,832),(413,840)],[(754,790),(838,787),(836,816),(764,822)])]
for g,rel,sx in((d,rel_driver(d,oD,oD,PK),1),(p,rel_pass(p,oD*[-1,1,1],oD*[-1,1,1],p.lid),-1)):
    n=resample(g,rel); X,Q_=np.meshgrid(n.x,n.q,indexing='ij'); P=np.stack([X,0*X,0*X],-1)+Q_[...,None]*n.Q+n.H[...,None]*n.D; a,b=X.shape; i=np.arange(a*b).reshape(a,b); F=np.vstack([np.c_[i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel()],np.c_[i[:-1,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel()]]); V=P.reshape(-1,3); ok=(np.abs(V[:,0])>104)&(V[:,2]>690)&(V[:,1]<1100); F=F[ok[F].all(1)]
    if (np.cross(V[F[0,1]]-V[F[0,0]],V[F[0,2]]-V[F[0,0]])@n.D)<0: F=F[:,::-1]
    A.append(actor(V,F,'54585e',60))
cv2.imwrite('/tmp/ph/skin.png',np.vstack([shot(A,((0,1700,900),(0,1000,790)),(1500,650),fov=26),shot(A,((0,1750,1300),(0,980,770)),(1500,700),fov=36)])[...,::-1])
