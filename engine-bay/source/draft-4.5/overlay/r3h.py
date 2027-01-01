"""r3h.py out h u0 u1 q0 q1 s gain step: photo 3 laid flat at height h, in engine coordinates (front on the right)"""
import sys;OA=sys.argv[1:];sys.path.insert(0,'work')
from fr123 import *
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates
h,u0,u1,q0,q1,s,g=map(float,OA[1:8]);st=int(OA[8]);U=np.arange(u0,u1,1/s);Y=np.arange(q1,q0,-1/s);GG=np.stack(np.meshgrid(U,Y),-1).reshape(-1,2);uv=px3(np.c_[GG,0*GG[:,0]+h])
I=np.asarray(Image.open('work/e3.png').convert('RGB')).astype('f4');o=np.stack([map_coordinates(I[...,k],[uv[:,1],uv[:,0]],order=1,cval=0) for k in range(3)],-1).reshape(len(Y),len(U),3)
im=Image.fromarray((255*np.clip(o/255,0,1)**(1/g)).astype('u1'));d=ImageDraw.Draw(im);f_=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
for u in range(int(np.ceil(u0/st)*st),int(u1)+1,st):x=(u-u0)*s;d.line([(x,0),(x,im.height)],fill=(0,200,255) if u%(5*st)==0 else (0,100,130));d.text((x+2,1),str(u),fill=(255,255,0),font=f_)
for q in range(int(np.ceil(q0/st)*st),int(q1)+1,st):y=(q1-q)*s;d.line([(0,y),(im.width,y)],fill=(0,200,255) if q%(5*st)==0 else (0,100,130));d.text((2,y+1),str(q),fill=(255,255,0),font=f_)
im.save(OA[0]);print(im.size)
