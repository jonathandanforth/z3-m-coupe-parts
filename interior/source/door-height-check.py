import sys; sys.path[:0]=['work/w/build','work/w/d11']; sys.argv=['x']
import numpy as np, cam, trimesh
from scipy.spatial.transform import Rotation as R
A=np.load('work/w/d12/ba.npy')[:7]; c=np.load('door-inside/source/cams.npz'); K=c['a']; Rm=R.from_rotvec(K[:3])
def black(P): P=np.atleast_2d(P)-[740,1385,560]; q=Rm.apply(P)+K[3:6]; q=np.c_[K[6]*q[:,0]/q[:,2]+768,K[6]*q[:,1]/q[:,2]+1024]; return q*.75-[420,150]
C=Rm.inv().apply(-K[3:6])+[740,1385,560]; print('black camera',C.round())
def bback(u,X): # display px -> car at X
    f=(np.array(u,float)+[420,150])/.75; d=Rm.inv().apply([(f[0]-768)/K[6],(f[1]-1024)/K[6],1.]); return (C+d*(X-C[0])/d[0]).round(1)
yb=lambda u,X:[round(float(np.ravel(q)[0]),1) for q in cam.back(A,u,X)]
S=trimesh.load('door-inside/stl/door_shell.stl'); sk=trimesh.load('m-coupe-master/body-update-2026-12-27/door.stl')
if __name__=='__main__':
    print('yellow camera',cam.back(A,(605,454),0) )
    r=lambda x,y:(620-y/2,150+x/2)       # rotated crop -> display
    z=lambda x,y:(170+x*980/1540,600+(y-580)*980/1540)
    for X in(700,720,740,760):
        print(X,'apex black',[bback(r(*q),X)[1:].tolist() for q in((415,180),(960,270),(1445,340))],'yellow',[yb(z(*q),X) for q in((1240,745),(880,760),(450,775))])
    for X in(690,700,710): print(X,'holes',[bback(q,X)[1:].tolist() for q in((485,203),r(107,270),r(972,378),r(1256,410),r(1470,458),r(1513,455))])
    for X in(680,690,700): print(X,'card edge',[yb(z(*q),X) for q in((1240,712),(880,725),(450,740))])
    print('door bottom edge black',[bback(r(*q),790)[1:].tolist() for q in((370,100),(900,178),(1370,245))])
    for Y in(1130,1400,1650):
        q=S.section([0,1,0],[0,Y,0]).vertices; print('steel at Y',Y,[(z_,int(q[abs(q[:,2]-z_)<3][:,0].min())) for z_ in range(305,440,8) if (abs(q[:,2]-z_)<3).any()])
