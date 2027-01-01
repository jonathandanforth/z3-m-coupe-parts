import sys;sys.path[:0]=['work/w/ov','work/w/src','work/w']
from rend import *;from geo import L
def orth(k,z,y0,y1,z0,z1,s=2.,d=16.,surf=None):
    y=np.arange(y0,y1,1/s);zz=np.arange(z1,z0,-1/s);Y,Z=np.meshgrid(y[::-1],zz)   # seen from the cabin: front of the left door on the right
    X=(691+L(Z,Y)+d) if surf is None else surf(Y,Z); p=z[k]; q=R.from_rotvec(p[:3]).apply(np.c_[X.ravel(),Y.ravel(),Z.ravel()]-[740,1385,560])+p[3:6]; W,H=PH[k][2]
    u=(q[:,0]/q[:,2]*p[6]+W/2).reshape(Y.shape).astype(np.float32);v=(q[:,1]/q[:,2]*p[6]+H/2).reshape(Y.shape).astype(np.float32)
    im=cv2.remap(photo(k,1),u,v,cv2.INTER_LINEAR,borderValue=(90,90,90))
    for t in range(int(np.ceil(y0/50)*50),int(y1),50): x=int((y1-t)*s); cv2.line(im,(x,0),(x,8),(255,0,255),1); cv2.putText(im,str(t),(x-14,20),0,.38,(255,0,255),1)
    for t in range(int(np.ceil(z0/50)*50),int(z1),50): x=int((z1-t)*s); cv2.line(im,(0,x),(8,x),(255,0,255),1); cv2.putText(im,str(t),(10,x+4),0,.38,(255,0,255),1)
    cv2.putText(im,k,(im.shape[1]-20,im.shape[0]-8),0,.7,(255,0,255),2); return im
if __name__=='__main__':
    z=np.load(sys.argv[1] if len(sys.argv)>1 else 'work/w/ov/cams7.npz'); d=float(sys.argv[2]) if len(sys.argv)>2 else 16.
    cv2.imwrite('work/w/ov/orth_al.png',np.vstack([orth('a',z,1130,1800,380,720,2.2,d),orth('l',z,1130,1800,380,720,2.2,d)]))
