import sys;sys.path.insert(0,'work')
import gsolve;from gsolve import *
gsolve.W,gsolve.H=1466,1100
q=lambda X,Y:(440+X/3,80+Y/3)
N=['bracket R out','bracket R in','bracket L in','bracket L out','hole R','hole L','hole mid','brace R in','brace L in','brace R out','brace L out']
P3=np.array([(-420,339,191),(-387,339,191),(387,339,191),(420,339,191),(-110,43,139),(110,43,139),(0,44,139),(-133,69,131),(133,69,131),(-221,62,152),(221,62,152)],float)+(0,0,10.)
P2=[q(105,1300),q(168,1298),q(1848,1310),q(1912,1312),q(745,806),q(1335,808),q(1037,831),q(687,897),q(1388,898),q(465,845),q(1612,847)]
# from below: image up = car front, image right = car left
def lookb(e,t):
    e,t=np.array(e,float),np.array(t,float);z=(t-e)/np.linalg.norm(t-e);up=np.array((0,-1.,0));x=np.cross(up,z);x=-x/np.linalg.norm(x);x=x if x[0]>0 else -x;y=np.cross(z,x);return Ro.from_matrix(np.stack([x,y,z])).as_rotvec()
gsolve.look=lambda e,t:lookb(e,t)
S=[((0,-400,-900),(0,300,200)),((0,-700,-1000),(0,250,200)),((0,-200,-700),(0,300,200)),((0,-900,-700),(0,250,200))]
use=[0,1,2,3,4,5,6,9,10];c,v=solve(P3[use],[P2[i] for i in use],starts=S,f0=1000);print(c);report(v,N,P3,P2);np.save('work/camun.npy',v)
