import sys;sys.path.insert(0,'work')
import gsolve;from gsolve import *
from scipy.spatial.transform import Rotation as Ro
gsolve.W,gsolve.H=2048,1156
def lookd(e,t):
    e,t=np.array(e,float),np.array(t,float);z=(t-e)/np.linalg.norm(t-e);x=np.array((1.,0,0));x-=x@z*z;x/=np.linalg.norm(x);y=np.cross(z,x);return Ro.from_matrix(np.stack([x,y,z])).as_rotvec()
gsolve.look=lookd
P={'nut R inner':((-436,85,768),(539.1,436.3)),'nut R outer':((-540,86,790),(421.4,424.9)),'nut R front':((-494,3,780),(454.9,513.4)),
'nut L inner':((439,83,766),(1547,437)),'nut L outer':((540,86,790),(1677,424.8)),'nut L front':((494,3,780),(1642.7,521.7)),
'panel bolt R':((-672,-253,674),(279.0,824.2)),'panel bolt L':((672,-253,674),(1830.4,851.5)),'panel bolt front R':((-669,-319,645),(274.9,903.5)),'panel bolt front L':((669,-319,645),(1829,932)),
'knob R':((-676,-206,683),(270,763.7)),'knob L':((676,-206,683),(1833,786.5)),'ground stud L':((588,-91,712),(1693.8,802.4))}
S=[((0,-300,2000),(0,-100,700)),((0,-600,1900),(0,-100,700)),((0,100,2100),(0,-100,700)),((0,-900,1700),(0,-100,700))]
if __name__=='__main__':
    N=list(P);P3=np.array([P[n][0] for n in N],float);P2=np.array([P[n][1] for n in N]);best=None
    for k in(False,True):
        c,v=solve(P3[:12],P2[:12],starts=S,f0=1500,k=k);print('--',k,c,v[7]);report(v,N,P3,P2)
    np.save('work/camtd.npy',v)
