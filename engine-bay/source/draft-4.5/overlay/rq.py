"""rq.py out q u0 u1 h0 h1 s gain step : photo 1 laid flat on the plane q (new joint frame)"""
import sys;OA=sys.argv[1:];sys.path.insert(0,'work')
from fr123 import *
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates
def rect(q,u0,u1,h0,h1,s,v=v1,ph='work/web/1e3a1931.png'):
    U=np.arange(u0,u1,-1/s);Hh=np.arange(h1,h0,-1/s);GG=np.stack(np.meshgrid(U,Hh),-1).reshape(-1,2);uv=px(np.c_[GG[:,0],0*GG[:,0]+q,GG[:,1]],v)
    I=np.asarray(Image.open(ph).convert('RGB')).astype('f4');return np.stack([map_coordinates(I[...,k],[uv[:,1],uv[:,0]],order=1,cval=0) for k in range(3)],-1).reshape(len(Hh),len(U),3)
def grid(o,u0,u1,h0,h1,s,g,st):
    im=Image.fromarray((255*np.clip(o/255,0,1)**(1/g)).astype('u1'));d=ImageDraw.Draw(im);f_=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
    for u in range(int(np.ceil(u1/st)*st),int(u0)+1,st):x=(u0-u)*s;d.line([(x,0),(x,im.height)],fill=(0,200,255) if u%(5*st)==0 else (0,100,130));d.text((x+2,1),str(u),fill=(255,255,0),font=f_)
    for h in range(int(np.ceil(h0/st)*st),int(h1)+1,st):y=(h1-h)*s;d.line([(0,y),(im.width,y)],fill=(0,200,255) if h%(5*st)==0 else (0,100,130));d.text((2,y+1),str(h),fill=(255,255,0),font=f_)
    return im
if __name__=='__main__':
    q,u0,u1,h0,h1,s,g=map(float,OA[1:8]);im=grid(rect(q,u0,u1,h0,h1,s),u0,u1,h0,h1,s,g,int(OA[8]));im.save(OA[0]);print(im.size)
