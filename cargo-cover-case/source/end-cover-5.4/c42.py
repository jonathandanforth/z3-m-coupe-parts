import numpy as np,cv2,sys
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as R
im=cv2.imread('private/2e368e2b-IMG_0942.jpeg');k=2576/1500
# right side of the car: X negative
K=[((-600,2262,833),(414,534)),((-606,2194,833),(615,532)),((-541.5,2219,853.5),(511,297)),((-544,2177,854.6),(632,291)),((-593.5,2278,823),(355,531)),((-600,2262,825),(431,538)),((-606,2194,825),(621,537))]
P=np.array([a for a,b in K],float);U=np.array([b for a,b in K],float)*k
c=np.array([im.shape[1]/2,im.shape[0]/2])
def pr(q,X):
    Y=R.from_rotvec(q[:3]).apply(np.atleast_2d(X)-q[3:6]);return c+q[6]*Y[:,:2]/Y[:,2:]
def go(f0,fix):
    best=None
    for h in(500,900):
      for t in np.radians((0,25,50)):
        # camera above and outboard, looking down; image right = -Y, image down = -X
        cp=np.array([-600-h*np.sin(t),2200,830+h*np.cos(t)]);z=np.array([-580,2200,835])-cp;z/=np.linalg.norm(z);x=np.array([0,-1.,0]);y=np.cross(z,x)
        q=np.r_[R.from_matrix(np.array([x,y,z])).as_rotvec(),cp,f0]
        r=least_squares(lambda p:np.r_[(pr(p,P)-U).ravel()/5,(p[6]-f0)/f0*fix],q,loss='soft_l1',x_scale=np.r_[.1,.1,.1,50,50,50,200])
        if best is None or r.cost<best.cost: best=r
    return best
if __name__=='__main__':
    for f in(1500,1900,2400): 
        b=go(f,30);print(f,round(b.cost,1),b.x[3:].round(0),np.linalg.norm(pr(b.x,P)-U,axis=1).round(0))
