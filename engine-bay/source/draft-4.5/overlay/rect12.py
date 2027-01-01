"""rect12.py out q0 slope u0 u1 h0 h1 s gain [step] : photo 1 laid flat on the plane q = q0 + slope*h, axes in engine mm"""
import sys;sys.path.insert(0,'work')
from fr12 import *
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates
def rect(q0,sl,u0,u1,h0,h1,s,ph='work/web/1e3a1931.png',v=v1):
    U=np.arange(u0,u1,-1/s);Hh=np.arange(h1,h0,-1/s);G=np.stack(np.meshgrid(U,Hh),-1).reshape(-1,2);uv=px(np.c_[G[:,0],q0+sl*G[:,1],G[:,1]],v)
    I=np.asarray(Image.open(ph).convert('RGB')).astype('f4');o=np.stack([map_coordinates(I[...,k],[uv[:,1],uv[:,0]],order=1,cval=0) for k in range(3)],-1);return o.reshape(len(Hh),len(U),3)
if __name__=='__main__':
    a=sys.argv;out=a[1];q0,sl,u0,u1,h0,h1,s,g=map(float,a[2:10]);st=int(a[10]) if len(a)>10 else 20
    o=rect(q0,sl,u0,u1,h0,h1,s);im=Image.fromarray((255*np.clip(o/255,0,1)**(1/g)).astype('u1'));d=ImageDraw.Draw(im);f_=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
    for u in range(int(np.ceil(u1/st)*st),int(u0)+1,st):x=(u0-u)*s;d.line([(x,0),(x,im.height)],fill=(0,200,255) if u%(5*st)==0 else (0,100,130));d.text((x+2,1),str(u),fill=(255,255,0),font=f_)
    for h in range(int(np.ceil(h0/st)*st),int(h1)+1,st):y=(h1-h)*s;d.line([(0,y),(im.width,y)],fill=(0,200,255) if h%(5*st)==0 else (0,100,130));d.text((2,y+1),str(h),fill=(255,255,0),font=f_)
    im.save(out);print(im.size)
