import sys;sys.path[:0]=['work']
import numpy as np
from c1918 import rod,proj
from scipy.optimize import least_squares
V={'A':np.load('work/v1913.npy'),'B':np.load('work/v1917.npy'),'C':np.load('work/v1918.npy'),'D':np.load('work/v2821.npy')};kk=np.load('work/vk.npy');KK={'A':kk[0],'B':kk[1],'C':0.,'D':kk[2]}
def ray(c,xy):
    p=V[c];f=p[0]*1000;x,y=(xy[0]-p[7])/f,(xy[1]-p[8])/f;x0,y0=x,y
    for _ in range(8):r=1+KK[c]*(x*x+y*y);x,y=x0/r,y0/r
    R=rod(p[1:4]);d=R.T@np.array([x,y,1.]);return -R.T@p[4:7],d/np.linalg.norm(d)
def on(c,xy,ax,v):o,d=ray(c,xy);return o+d*(v-o[ax])/d[ax]
def px(c,X):
    p=V[c];W=np.atleast_2d(np.array(X,float))@rod(p[1:4]).T+p[4:7];x,y=W[:,0]/W[:,2],W[:,1]/W[:,2];r=1+KK[c]*(x*x+y*y);f=p[0]*1000;return np.c_[f*x*r+p[7],f*y*r+p[8]]
def tri(*obs):
    A=np.zeros((3,3));b=np.zeros(3);rs=[ray(c,xy) for c,xy in obs]
    for o,d in rs:M=np.eye(3)-np.outer(d,d);A+=M;b+=M@o
    X=np.linalg.solve(A,b);return X,max(np.linalg.norm(np.cross(X-o,d)) for o,d in rs)
if __name__=='__main__':
    np.set_printoptions(suppress=True,precision=1)
    o=np.round
    print('bottom A');
    for c in((205,610),(225,632),(280,671),(340,712),(345,832),(420,885),(480,930),(540,937),(600,932),(690,932),(735,918),(758,908)):print(c,on('A',c,2,351.4)[:2].round(1))
    print('P1',[ (h,on('A',(343,672),2,h)[:2].round(1)) for h in(366,370,374)],'vs',on('A',(340,712),2,351.4)[:2].round(1))
    for h in(366,370,374):print('top A',h,[on('A',c,2,h)[:2].round(1).tolist() for c in((198,565),(343,672),(342,790),(460,872),(490,888),(550,895),(620,897),(690,893),(745,876),(758,870))])
