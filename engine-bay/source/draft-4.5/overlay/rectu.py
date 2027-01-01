"""rectu.py out u0 q0 q1 h0 h1 s gain step : photo 2 laid flat on the plane u=u0 seen from the front? drawn with q to the right"""
import sys;sys.path.insert(0,"work");OA=sys.argv[1:]
from fr123 import *
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates
a=sys.argv[:];
def run(a):
    u0,q0,q1,h0,h1,s,g=map(float,a[2:9]);st=int(a[9]);Qq=np.arange(q0,q1,1/s);Hh=np.arange(h1,h0,-1/s);GG=np.stack(np.meshgrid(Qq,Hh),-1).reshape(-1,2);uv=px(np.c_[0*GG[:,0]+u0,GG],v2)
    I=np.asarray(Image.open('work/web/9c48022a.png').convert('RGB')).astype('f4');o=np.stack([map_coordinates(I[...,k],[uv[:,1],uv[:,0]],order=1,cval=0) for k in range(3)],-1).reshape(len(Hh),len(Qq),3)
    im=Image.fromarray((255*np.clip(o/255,0,1)**(1/g)).astype('u1'));d=ImageDraw.Draw(im);f_=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
    for u in range(int(np.ceil(q0/st)*st),int(q1)+1,st):x=(u-q0)*s;d.line([(x,0),(x,im.height)],fill=(0,200,255) if u%(5*st)==0 else (0,100,130));d.text((x+2,1),str(u),fill=(255,255,0),font=f_)
    for h in range(int(np.ceil(h0/st)*st),int(h1)+1,st):y=(h1-h)*s;d.line([(0,y),(im.width,y)],fill=(0,200,255) if h%(5*st)==0 else (0,100,130));d.text((2,y+1),str(h),fill=(255,255,0),font=f_)
    im.save(a[1]);print(im.size)
if __name__=='__main__':run(['']+OA)
