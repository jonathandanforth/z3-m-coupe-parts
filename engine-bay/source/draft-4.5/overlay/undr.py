import sys;sys.path.insert(0,'work');import numpy as np
from bund2 import un2
from PIL import Image
from scipy.ndimage import map_coordinates
s=np.load('work/dr4_2.27_0.npy');C,X,e=un2(s);v=C[2];cx,cy=1468+v[8]*100,713.5+v[9]*100
a=np.asarray(Image.open('work/web/dr.png').convert('RGB')).astype('f4');H,W=a.shape[:2];y,x=np.mgrid[0:H,0:W].astype('f4');u=(x-cx)/v[0];w=(y-cy)/v[0];g=1+v[7]*(u*u+w*w);o=np.stack([map_coordinates(a[...,i],[w*g*v[0]+cy,u*g*v[0]+cx],order=1,mode='constant') for i in range(3)],-1)
Image.fromarray(o.clip(0,255).astype('u1')).save('work/web/dru.png');c=np.r_[v[:7],0,cx,cy];np.save('work/camdru.npy',c);print(c.round(2))
