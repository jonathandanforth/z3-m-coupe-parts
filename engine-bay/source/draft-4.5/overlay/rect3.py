import sys;sys.path.insert(0,'work')
from cam3 import *
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates
p=np.load('work/cam3.npy')[:7]
def rect(x0,x1,y0,y1,s,z=0.):
    X=np.arange(x0,x1,1/s);Y=np.arange(y1,y0,-1/s);G=np.stack(np.meshgrid(X,Y),-1).reshape(-1,2);uv=proj(np.c_[G,0*G[:,0]+z],p)
    I=np.asarray(Image.open('work/e3.png').convert('RGB')).astype('f4');return np.stack([map_coordinates(I[...,k],[uv[:,1],uv[:,0]],order=1,cval=0) for k in range(3)],-1).reshape(len(Y),len(X),3)
if __name__=='__main__':
    a=sys.argv;x0,x1,y0,y1,s,z,g=map(float,a[2:9]);st=int(a[9]);o=rect(x0,x1,y0,y1,s,z);im=Image.fromarray((255*np.clip(o/255,0,1)**(1/g)).astype('u1'));d=ImageDraw.Draw(im);f_=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
    for u in range(int(np.ceil(x0/st)*st),int(x1)+1,st):x=(u-x0)*s;d.line([(x,0),(x,im.height)],fill=(0,220,255) if u%(5*st)==0 else (0,110,130));d.text((x+2,1),str(u),fill=(255,255,0),font=f_)
    for h in range(int(np.ceil(y0/st)*st),int(y1)+1,st):y=(y1-h)*s;d.line([(0,y),(im.width,y)],fill=(0,220,255) if h%(5*st)==0 else (0,110,130));d.text((2,y+1),str(h),fill=(255,255,0),font=f_)
    im.save(a[1]);print(im.size)
