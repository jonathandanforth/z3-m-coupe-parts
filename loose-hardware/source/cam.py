import cv2,numpy as np
from scipy.optimize import minimize_scalar
def load(p):
    im=cv2.imread(p);d=cv2.aruco.ArucoDetector(cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50))
    d_=cv2.aruco.DetectorParameters();d_.cornerRefinementMethod=cv2.aruco.CORNER_REFINE_SUBPIX
    d=cv2.aruco.ArucoDetector(cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50),d_)
    c,i,_=d.detectMarkers(im);W,H=250,180;tl={0:(4,4),1:(W-22,4),2:(W-22,H-22),3:(4,H-22)};S=[];D=[]
    for q,k in zip(c,i.ravel()):
        x,y=tl[int(k)];S+=list(q[0]);D+=[(x,-y,0),(x+18,-y,0),(x+18,-y-18,0),(x,-y-18,0)]
    return im,np.array(S,np.float64),np.array(D,np.float64)
def solve(p,f=None):
    im,S,D=load(p);h,w=im.shape[:2]
    def go(f):
        K=np.array([[f,0,w/2],[0,f,h/2],[0,0,1.]]);_,r,t=cv2.solvePnP(D,S,K,None)
        e=np.linalg.norm(cv2.projectPoints(D,r,t,K,None)[0][:,0]-S,axis=1);return K,r,t,np.sqrt((e**2).mean())
    if f is None:
        m=minimize_scalar(lambda lf:go(np.exp(lf))[3],bounds=(np.log(800),np.log(6000)),method='bounded');f=np.exp(m.x)
    return (im,)+go(f)+(len(S),)
T='private/ed7e3d13-IMG_0961.jpeg';L='private/1ef3ebfb-20261230_215057.jpeg'
if __name__=='__main__':
    for p in (T,L):
        im,K,r,t,e,n=solve(p);R=cv2.Rodrigues(r)[0];print(p[-20:],im.shape,'f',K[0,0],'rms px',e,'n',n,'cam',(-R.T@t).ravel())
        for f in (1500,1860,2000,2300):print(f,solve(p,f)[4])
