import sys,numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates as mc
v=np.load('work/camtd3.npy');im=np.asarray(Image.open('work/web/81bec184.png').convert('RGB'),float);H,W=im.shape[:2];W2,H2=2400,1400;f=v[0];cx,cy=1024+v[9],578+v[10]
X,Y=np.meshgrid(np.arange(W2),np.arange(H2));ox,oy=1200,700;x,y=(X-ox)/f,(Y-oy)/f;r=x*x+y*y;g=1+v[7]*r+v[8]*r*r;sx,sy=f*x*g+cx,f*y*g+cy
o=np.stack([mc(im[...,c],[sy,sx],order=1,cval=20) for c in range(3)],-1).clip(0,255).astype('u1');Image.fromarray(o).save('work/web/tdv.png');w=np.r_[v[:7],0.];np.save('work/camtdv.npy',w)
