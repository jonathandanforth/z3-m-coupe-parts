import sys;sys.path.insert(0,'/tmp')
import gsolve;from gsolve import *
from scipy.spatial.transform import Rotation as Ro
gsolve.W,gsolve.H=2936,1427
# from below, front of the car at the bottom of the picture: image up = rear, image right = car right
def lookb(e,t):
    e,t=np.array(e,float),np.array(t,float);z=(t-e)/np.linalg.norm(t-e);x=np.array((-1.,0,0));x-=x@z*z;x/=np.linalg.norm(x);y=np.cross(z,x);return Ro.from_matrix(np.stack([x,y,z])).as_rotvec()
gsolve.look=lookb
P={'plate L in':((133,69,131),(937,135)),'plate L out':((221,62,152),(720,130)),'plate R in':((-133,69,131),(1772,66)),'plate R out':((-221,62,152),(2053,29)),'hole L':((110,43,139),(1045,205)),'hole mid':((0,44,139),(1361,156)),'hole R':((-110,43,139),(1702,157))}
if __name__=='__main__':
    N=list(P);P3=np.array([P[n][0] for n in N],float)+(0,0,10.);P2=[P[n][1] for n in N]
    S=[((0,-300,-500),(0,0,200)),((0,-600,-500),(0,-50,200)),((0,-100,-700),(0,0,200)),((0,-500,-900),(0,-100,200))]
    for f in(None,1700,2000,2300,2700):
        c,v=solve(P3,P2,starts=S,f0=2000,ff=f);print(f,round(c,2));report(v,N,P3,P2)
    print('--- with ball joints, tray holes')
    P.update({'joint L':((336,40,205.5),(473,213)),'joint R':((-336,40,205.5),(2430,59)),'tray hole L':((120,-420,160),(1177,1130)),'tray hole R':((-120,-420,160),(1963,1141)),'sway L':((230,-148,126),(980,745)),'sway R':((-230,-148,126),(2010,715))})
    N=list(P);P3=np.array([P[n][0] for n in N],float)+(0,0,10.);P2=[P[n][1] for n in N]
    for idx,t in((list(range(9)),'joints'),(list(range(9))+[11,12],'+sway')):
        for f in(None,2000):
            c,v=solve(P3[idx],[P2[i] for i in idx],starts=S,f0=2000,ff=f);print(t,f,round(c,2));report(v,N,P3,P2)
