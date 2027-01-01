"""smooth base surface of the cowl cover from the old mesh, without tray, pockets and recesses"""
from cwc import *
from scipy.interpolate import RectBivariateSpline as RB,RBFInterpolator as RBF
import os
X=np.arange(-690,691,10.);Y=np.arange(480,831,10.)
if not os.path.exists('work/cwbase.npz'):
    g=np.array([(x,y) for y in Y for x in X]);k,ri,_=S.ray.intersects_location(np.c_[g,np.full(len(g),1200.)],np.tile([0,0,-1.],(len(g),1)),multiple_hits=True);z=np.full(len(g),-1e9);np.maximum.at(z,ri,k[:,2]);ok=z>0
    x,y=g.T;ex=((x>-150)&(x<160)&(y<592))|(np.hypot(abs(x)-601,y-656)<48)|((abs(x)>395)&(abs(x)<580)&(y>615)&(y<715))|(abs(x)>655)
    for c in C.values():ex|=(abs(x-c[0])<24)&(abs(y-c[1])<20)
    q=ok&~ex
    # symmetric about the middle
    p=np.r_[g[q],g[q]*(-1,1)];w=np.r_[z[q],z[q]];b=np.c_[np.round(p/10)*10,w];f=RBF(p[::1][:],w,neighbors=80,smoothing=60.,kernel='thin_plate_spline');Z=f(g).reshape(len(Y),len(X));np.savez('work/cwbase.npz',Z=Z,raw=z.reshape(Z.shape),ok=q.reshape(Z.shape));r=(f(g[q])-z[q]);print('rest',np.percentile(abs(r),(50,90,99)))
d=np.load('work/cwbase.npz');base=RB(Y,X,d['Z'],s=0)
def zb(x,y):return base.ev(y,x)
def ray(p,U,c):
    f,rx,ry,rz,tx,ty,tz,k1=p;u=(np.atleast_2d(U)-np.array(c))/f;w=u.copy()
    for _ in range(6):w=u/(1+k1*(w**2).sum(1,keepdims=True))
    return p[4:7],np.c_[w,np.ones(len(w))]@Ro.from_rotvec((rx,ry,rz)).as_matrix()
def plan(p,U,c,dz=0):
    """pixels -> x,y on the cover's surface"""
    o,d=ray(p,U,c);z=np.full(len(d),800.)
    for _ in range(12):q=o+d*((z-o[2])/d[:,2])[:,None];z=zb(np.clip(q[:,0],-690,690),np.clip(q[:,1],480,830))+dz
    return np.c_[q[:,:2],z]
def ortho(p,src,out,box=(-700,480,700,830),s=2.,c=None,dz=0):
    from PIL import Image;from scipy.ndimage import map_coordinates as mc
    im=np.asarray(Image.open(src).convert('RGB')).astype('f4');H,W=im.shape[:2];c=c or (W/2,H/2);xs=np.arange(box[0],box[2],1/s);ys=np.arange(box[3],box[1],-1/s);gx,gy=np.meshgrid(xs,ys);z=zb(np.clip(gx,-690,690),np.clip(gy,480,830))+dz;u=proj(p,np.c_[gx.ravel(),gy.ravel(),z.ravel()],c)
    o=np.stack([mc(im[...,k],(u[:,1],u[:,0]),order=1,cval=0).reshape(gx.shape) for k in range(3)],-1);Image.fromarray(o.clip(0,255).astype('u1')).save(out)
if __name__=='__main__':
    p=np.load('cam5.npy');ortho(p,'web/w5.png','web/o5.png',c=(1024,593.5));print(plan(p,[(1777,556),(1016,652)],(1024,593.5)).round(1))
