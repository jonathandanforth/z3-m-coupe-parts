"""und.py cam photo out.png outcam.npy grow: photo without its lens bend, so that a plain camera fits it"""
import sys,numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates as mc
a=sys.argv;v=np.load(a[1]);im=np.asarray(Image.open(a[2]).convert('RGB'),float);H,W=im.shape[:2];g=float(a[5]) if len(a)>5 else 1.16;W2,H2=int(W*g)//2*2,int(H*g)//2*2;f,k=v[0],v[7]
X,Y=np.meshgrid(np.arange(W2),np.arange(H2));x,y=(X-W2/2)/f,(Y-H2/2)/f;q=1+k*(x*x+y*y);sx,sy=f*x*q+W/2,f*y*q+H/2
o=np.stack([mc(im[...,c],[sy,sx],order=1,cval=20) for c in range(3)],-1).clip(0,255).astype('u1');Image.fromarray(o).save(a[3]);w=v.copy();w[7]=0;np.save(a[4],w);print(W2,H2)
