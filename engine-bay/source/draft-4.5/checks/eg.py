import numpy as np,sys,base64
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
f=sys.argv[1];out=sys.argv[2]
b=open(f,'rb').read()
if (len(b)-84)%50 or np.frombuffer(b,'<u4',1,80)[0]*50+84!=len(b):b=base64.b64decode(b)
n=np.frombuffer(b,'<u4',1,80)[0];d=np.dtype([('n','<f4',3),('v','<f4',(3,3)),('a','<u2')])
S=np.frombuffer(b,d,n,84);T=S['v'].astype(float)
N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);A=np.linalg.norm(N,axis=1);N=N/np.maximum(A,1e-30)[:,None]
print('stored normal vs geometry <0.9:',(np.abs((S['n']*N).sum(1))<.9).sum(), 'stored zero',(np.linalg.norm(S['n'],axis=1)<.5).sum())
V,i=np.unique(np.round(T.reshape(-1,3),4),axis=0,return_inverse=True);i=i.reshape(-1,3)
E=np.sort(np.concatenate([i[:,[0,1]],i[:,[1,2]],i[:,[2,0]]]),1);fa=np.tile(np.arange(n),3)
o=np.lexsort((E[:,1],E[:,0]));E=E[o];fa=fa[o]
U,st,ct=np.unique(E,axis=0,return_index=True,return_counts=True);print(np.bincount(ct))
c=np.where(ct==2,(N[fa[st]]*N[np.r_[fa,0][st+1]]).sum(1),-1)
s=U[c<=np.cos(np.radians(30))]
fig,ax=plt.subplots(figsize=(12,10));P=V
for a,b_ in s:ax.plot(P[[a,b_],0],P[[a,b_],1],'k-',lw=.6)
ax.set_aspect('equal');ax.invert_yaxis();fig.savefig(out,dpi=90)
