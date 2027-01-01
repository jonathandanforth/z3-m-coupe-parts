from lin import *
from scipy.optimize import least_squares as LSQ
from scipy.spatial.transform import Rotation as Ro
B=np.array((150.,640.));lr=lambda x,y:np.array((x,y),float)/5+B
# name: (t,l,u) in the engine frame, picture point, weight
P=dict(low=((69,-55.5,81.5),lr(677,490)),up=((31.5,80.6,52.6),lr(1328,170)),c112=((39,-112,99.2),lr(322,352)),ramp=((39.5,-13.5,102.6),lr(782,226)),winL=((71.3,10,83.6),lr(893,386)),winR=((73,43,72),lr(1085,376)),ledR=((75.6,63.5,50),lr(1243,408)),far=((40,-172,78),lr(160,470)))
def f(p,names):
    R=Ro.from_rotvec(p[:3]).as_matrix();o=[]
    for n in names:
        X,uv=P[n];x=Q(*[np.array([q],float) for q in X])[0];c=Q(np.array([40.]),np.array([-10.]),np.array([80.]))[0];x=(x-c)@R.T+c+p[3:6];o.append(camr.proj(CR,x[None])[0]-uv)
    return np.array(o)
def tr(p,X):
    R=Ro.from_rotvec(p[:3]).as_matrix();c=Q(np.array([40.]),np.array([-10.]),np.array([80.]))[0];return (X-c)@R.T+c+p[3:6]
use=['low','up','c112','ramp'];pr=np.r_[np.full(3,.05),15,15,15]
s=LSQ(lambda p:np.r_[f(p,use).ravel(),p/pr*1.],np.zeros(6));p=s.x
if __name__=='__main__':
    print('turn deg',np.degrees(p[:3]).round(2),'shift',p[3:].round(1))
    for n in P:print(n,'before',f(p*0,[n])[0].round(1),'after',f(p,[n])[0].round(1),'(held out)' if n not in use else '')
