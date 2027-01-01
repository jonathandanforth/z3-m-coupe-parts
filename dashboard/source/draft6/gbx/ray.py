import sys; sys.path[:0]=['project/dash/gbx','project/dash']
import numpy as np
from scipy.spatial.transform import Rotation as Ro
from scipy.optimize import brentq
P=np.load('project/dash/gbcam.npy'); R=Ro.from_rotvec(P[:3])
C=P[3:6]
def ray(u,v): d=R.inv().apply([(u-1024)/P[6],(v-768)/P[6],1.]); return d/np.linalg.norm(d)
import consoleside as CS
xs=np.arange(-650,-245,10)
from gbprof import E_
F=np.array([(3,6),(12,28),(36,62),(66,96),(88,112),(112,118)],float)
def hit(u,v,f):
    d=ray(u,v); t=np.linspace(250,900,1300); q=C+d*t[:,None]; w=np.array([f(*p) for p in q]); i=np.where((w[:-1]>0)&(w[1:]<=0))[0]
    return q[i[0]].round(1).tolist() if len(i) else None
def lid(x,y,z): e,h=E_(x); a=np.interp(h-z,F[:,1],F[:,0]); return y-(e-a) if h-z>0 else y-e
def con(x,y,z): return x+CS.HL(y,z)          # <0 inside console (x=-HL)
con2=lambda x,y,z:-(x+CS.HL(y,z))
if __name__=='__main__':
    for n,u,v in(('tip',358,978),('arc1',380,946),('arc2',420,916),('arc3',480,900),('arc4',536,896),('b1',400,1000),('b2',448,1026),('b3',480,1036),('b4',538,1034),('lidL',556,915),('lidLb',556,1060),('lidR',1598,985),('lidRb',1582,1162),('outTL',1620,962),('outTR',1848,975),('outBR',1800,1140),('outB',1700,1172),('h0',911,998),('h1',1193,1094),('h2',911,1090),('h3',1190,1015),('lock',1044,1036),('btn',482,943)):
        print(n,'lid',hit(u,v-29,lid),'console',hit(u,v-29,con2))
