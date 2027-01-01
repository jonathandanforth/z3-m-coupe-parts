"""all solved cameras: px(c,X), ray(c,xy), on(c,xy,axis,value), tri(...) for A B C D(2821) E(2905) F(1915)"""
import sys;sys.path[:0]=['work','project/w/s3']
import numpy as np,vm,cv2
from c1918 import rod
NV={'E':(np.load('work/v2905.npy'),4032,3024,'work/refx/img_2905.jpg'),'F':(np.load('work/v1915.npy'),2160,2880,'work/refx/img_1915.jpg')}
def px(c,X):
    if c not in NV:return vm.px(c,X)
    p,W,H,_=NV[c];R=rod(p[1:4]);w=np.atleast_2d(np.array(X,float))@R.T+p[4:7];x,y=w[:,0]/w[:,2],w[:,1]/w[:,2];r=1+p[7]*(x*x+y*y);f=p[0]*1000;return np.c_[f*x*r+W/2,f*y*r+H/2]
def ray(c,xy):
    if c not in NV:return vm.ray(c,xy)
    p,W,H,_=NV[c];f=p[0]*1000;X,Y=(xy[0]-W/2)/f,(xy[1]-H/2)/f;a,b=X,Y
    for _ in range(8):r=1+p[7]*(a*a+b*b);a,b=X/r,Y/r
    R=rod(p[1:4]);d=R.T@np.array([a,b,1.]);return -R.T@p[4:7],d/np.linalg.norm(d)
def on(c,xy,ax,v):o,d=ray(c,xy);return o+d*(v-o[ax])/d[ax]
def pl(c,xy,P0,N):o,d=ray(c,xy);return o+d*(np.dot(np.array(P0)-o,N)/np.dot(d,N))
def tri(*obs):
    A=np.zeros((3,3));b=np.zeros(3);rs=[ray(c,xy) for c,xy in obs]
    for o,d in rs:M=np.eye(3)-np.outer(d,d);A+=M;b+=M@o
    X=np.linalg.solve(A,b);return X,max(np.linalg.norm(np.cross(X-o,d)) for o,d in rs)
def rect(c,out,fn,a0,a1,b0,b1,s,st=10):
    """fn(a,b)->xyz; a grows to the left, b up"""
    im=cv2.imread(NV[c][3]);Q,H=np.meshgrid(np.arange(a1,a0,-1/s),np.arange(b1,b0,-1/s));p=px(c,fn(Q.ravel(),H.ravel())).astype('f4')
    k=cv2.remap(im,p[:,0].reshape(Q.shape),p[:,1].reshape(Q.shape),cv2.INTER_CUBIC);k=cv2.convertScaleAbs(k,alpha=1.3,beta=20)
    for a in range(int(np.ceil(a0/st))*st,int(a1)+1,st):x=int((a1-a)*s);cv2.line(k,(x,0),(x,k.shape[0]),(0,255,255),1);cv2.putText(k,str(a),(x+2,11),0,.42,(0,0,255),1)
    for a in range(int(np.ceil(b0/st))*st,int(b1)+1,st):y=int((b1-a)*s);cv2.line(k,(0,y),(k.shape[1],y),(0,255,255),1);cv2.putText(k,str(a),(2,y-3),0,.42,(0,0,255),1)
    cv2.imwrite(out,k)
