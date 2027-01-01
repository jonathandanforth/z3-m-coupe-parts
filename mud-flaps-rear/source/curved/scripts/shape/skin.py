import numpy as np
from scipy.spatial import cKDTree
import colorsys
E=np.load('/tmp/w/curved/edge.npy'); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(E,axis=0),axis=1))]; t=np.gradient(E,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True); N=np.c_[t[:,1],-t[:,0]]  # outward: down / out
print('len',s[-1],'normals',N[0],N[-1]); T=cKDTree(E)
def coords(A):
    # station by projecting along the local normal (iterate)
    q=A[:,[0,2]]; _,i=T.query(q)
    ang=None
    for _ in range(3):
        d=((q-E[i])*N[i]).sum(1); 
        sh=((q-E[i])*t[i]).sum(1); i=np.clip(np.searchsorted(s,s[i]+sh*.7),0,len(E)-1)
    d=((q-E[i])*N[i]).sum(1); sh=np.abs(((q-E[i])*t[i]).sum(1)); return s[i],-d,sh
SB=np.arange(0,s[-1]+1,15.); YB=np.arange(2790,2950,10.)
if __name__=='__main__':
    G={}
    for n in('old_left','whole_left','wheel'):
        d=np.load(f'/tmp/w/n/loc_{n}.npz'); A,c=d['A'],d['c'].astype(int); y=(c[:,0]-c[:,2]>50)&(c[:,1]-c[:,2]>30); A=A[y&(A[:,1]>2785)&(A[:,1]<2950)&(A[:,0]>600)&(A[:,2]>185)&(A[:,2]<400)]
        S,D,sh=coords(A); k=(sh<12)&(D>-15)&(D<90); S,D,Y=S[k],D[k],A[k,1]; g=np.full((len(SB),len(YB)),np.nan)
        for i,a in enumerate(SB):
            for j,b in enumerate(YB):
                q=(abs(S-a)<9)&(abs(Y-b)<6)
                if q.sum()>5: g[i,j]=np.percentile(D[q],25)
        G[n]=g; print(n,len(A)); print('      ',YB.astype(int)); 
        for i in range(0,len(SB),2): print(int(SB[i]),E[np.searchsorted(s,SB[i]).clip(0,299)].round().astype(int),['--' if np.isnan(v) else int(v) for v in g[i]])
    np.savez('skin.npz',**G)
