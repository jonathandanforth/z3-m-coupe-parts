"""plan.py cam photo x0,x1,y0,y1 z s out : photo laid flat at height z beside the scan and the model's edges, same window, 50 mm grid"""
import sys;sys.path.insert(0,'work')
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import map_coordinates as mc
from scipy.spatial.transform import Rotation as Ro
def rect(v,photo,b,z,s,zf=None):
    im=np.asarray(Image.open(photo).convert('RGB'),float);H,W=im.shape[:2];w,h=int((b[1]-b[0])*s),int((b[3]-b[2])*s);X,Y=np.meshgrid(b[0]+(np.arange(w)+.5)/s,b[3]-(np.arange(h)+.5)/s);Z=np.full(X.shape,float(z)) if zf is None else zf
    R=Ro.from_rotvec(v[1:4]).as_matrix();q=(np.stack([X,Y,Z],-1)-v[4:7])@R.T;x,y=q[...,0]/q[...,2],q[...,1]/q[...,2];r=x*x+y*y;g=1+v[7]*r+(v[8]*r*r if len(v)>10 else 0);u,t=v[0]*x*g+W/2+(v[9] if len(v)>10 else 0),v[0]*y*g+H/2+(v[10] if len(v)>10 else 0)
    return np.stack([mc(im[...,c],[t,u],order=1,cval=0) for c in range(3)],-1).clip(0,255).astype('u1')
def model(b,s):
    from ovpic import meshes
    from vq import allm
    import pyvista as pv
    M=allm();w,h=int((b[1]-b[0])*s),int((b[3]-b[2])*s);P=pv.Plotter(off_screen=True,window_size=(w,h));P.add_mesh(M,scalars='rgb',rgb=True,ambient=.4,diffuse=.7);P.set_background('black')
    c=P.camera;c.position=((b[0]+b[1])/2,(b[2]+b[3])/2,2000);c.focal_point=((b[0]+b[1])/2,(b[2]+b[3])/2,0);c.up=(0,1,0);c.parallel_projection=True;c.parallel_scale=(b[3]-b[2])/2;c.clipping_range=(1000,1900);I=P.screenshot(return_img=True)[...,:3].copy();Z=2000+P.get_image_depth(fill_value=np.nan).copy();P.close();return I,Z
def scan(b,s):
    import zs;I,Z,g=zs.hm(b[0],b[1],b[2],b[3],s=s);return I,Z
def grid(I,b,s,st=50):
    o=Image.fromarray(I);d=ImageDraw.Draw(o)
    for x in range(int(np.ceil(b[0]/st)*st),int(b[1])+1,st):d.line([((x-b[0])*s,0),((x-b[0])*s,o.size[1])],fill=(0,200,200) if x%100==0 else (0,80,80));d.text(((x-b[0])*s+2,2),str(x),fill=(255,60,60))
    for y in range(int(np.ceil(b[2]/st)*st),int(b[3])+1,st):d.line([(0,(b[3]-y)*s),(o.size[0],(b[3]-y)*s)],fill=(0,200,200) if y%100==0 else (0,80,80));d.text((2,(b[3]-y)*s+2),str(y),fill=(255,60,60))
    return o
if __name__=='__main__':
    a=sys.argv;b=list(map(float,a[3].split(',')));s=float(a[5]);v=np.load(a[1]);mI,mZ=model(b,s);sI,sZ=scan(b,s)
    zf=np.where(np.isfinite(mZ)&(mZ>300),mZ,float(a[4])) if a[4].endswith('m') is False and a[4]!='model' else np.where(np.isfinite(mZ),mZ,700.)
    if a[4] not in('model',):zf=None
    p=rect(v,a[2],b,700 if a[4]=='model' else float(a[4]),s,zf);L=[grid((np.minimum(255,p*float(a[7]) if len(a)>7 else p)).astype('u1'),b,s),grid(sI,b,s),grid(mI,b,s)];w,h=L[0].size
    if w>h:o=Image.new('RGB',(w,3*h+12));[o.paste(q,(0,i*(h+6))) for i,q in enumerate(L)]
    else:o=Image.new('RGB',(3*w+12,h));[o.paste(q,(i*(w+6),0)) for i,q in enumerate(L)]
    o.save(a[6]);print(o.size)
