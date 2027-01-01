import sys;sys.path[:0]=['work/w/ov','work/w/src','work/w']
from orth import *
z=np.load('work/w/ov/cams7_good.npz')
# lower wall flattened on X=768 ; vertical face
f=lambda x:(lambda Y,Z:np.full_like(Y,x))
ims=[orth(k,z,820,1130,280,480,4.,0,f(768)) for k in 'hd']
cv2.imwrite('ov/o_low_front.png',np.vstack(ims))
ims=[orth(k,z,1280,1900,280,460,2.4,0,f(765)) for k in 'ldrb']
cv2.imwrite('ov/o_low_rear.png',np.vstack(ims))
# front wall: plane Y=875, axes X,Z
def wall(k,y,x0,x1,z0,z1,s):
    xs=np.arange(x0,x1,1/s);zz=np.arange(z1,z0,-1/s);X,Z=np.meshgrid(xs,zz);Y=np.full_like(X,y);p=z[k]
    q=R.from_rotvec(p[:3]).apply(np.c_[X.ravel(),Y.ravel(),Z.ravel()]-[740,1385,560])+p[3:6];W,H=PH[k][2]
    u=(q[:,0]/q[:,2]*p[6]+W/2).reshape(X.shape).astype(np.float32);v=(q[:,1]/q[:,2]*p[6]+H/2).reshape(X.shape).astype(np.float32)
    im=cv2.remap(photo(k,1),u,v,cv2.INTER_LINEAR,borderValue=(90,90,90))
    for t in range(int(np.ceil(x0/20)*20),int(x1),20): i=int((t-x0)*s);cv2.line(im,(i,0),(i,10),(255,0,255),1);cv2.putText(im,str(t),(i-10,22),0,.4,(255,0,255),1)
    for t in range(int(np.ceil(z0/20)*20),int(z1),20): i=int((z1-t)*s);cv2.line(im,(0,i),(10,i),(255,0,255),1);cv2.putText(im,str(t),(12,i+4),0,.4,(255,0,255),1)
    cv2.putText(im,k,(im.shape[1]-24,im.shape[0]-8),0,.8,(255,0,255),2);return im
cv2.imwrite('ov/o_wall.png',np.hstack([wall(k,872,670,800,290,720,3.) for k in 'hda']))
