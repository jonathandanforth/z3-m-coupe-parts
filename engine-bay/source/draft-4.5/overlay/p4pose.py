import sys;sys.path.insert(0,'work')
from p4rec import *
from fr123 import f as F0

def pose(H,f):
    K=np.array([[f,0,1024],[0,f,768],[0,0,1.]]);M=np.linalg.inv(K)@H;s=2/(np.linalg.norm(M[:,0])+np.linalg.norm(M[:,1]));M*=s
    if M[2,2]<0:M*=-1
    r1,r2=M[:,0],M[:,1];r3=np.cross(r1,r2);U,_,V=np.linalg.svd(np.c_[r1,r2,r3]);R=U@V;return R,M[:,2],-R.T@M[:,2],np.linalg.norm(r1)/np.linalg.norm(r2),r1@r2
if __name__=='__main__':
    for L,t in((LOW,0),(TOP,1)):
        p,r,H,pr=solve(L,t)
        for f in(F0,1300,1500,1700,1900):
            R,T,C,a,b=pose(H,f);print(t,round(f),'eye',C.round(0),'scale ratio %.4f skew %.4f'%(a,b))
