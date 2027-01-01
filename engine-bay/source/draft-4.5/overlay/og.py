"""plan picture with a mm grid: og.py src out x0,x1,y0,y1 scale [gain]"""
import sys
from PIL import Image,ImageDraw
src,out,b,s=sys.argv[1:5];x0,x1,y0,y1=map(float,b.split(','));s=float(s);g=float(sys.argv[5]) if len(sys.argv)>5 else 1.4
im=Image.open(src).convert('RGB');cr=im.crop((int((x0+720)*2),int((840-y1)*2),int((x1+720)*2),int((840-y0)*2))).resize((int((x1-x0)*s),int((y1-y0)*s)),3).point(lambda v:min(255,int(v*g)));d=ImageDraw.Draw(cr)
st=20 if s>1.6 else 50
import math
x=math.ceil(x0/st)*st
while x<x1:
    d.line([((x-x0)*s,0),((x-x0)*s,cr.height)],fill=(0,150,150) if x%100 else (0,220,220));d.text(((x-x0)*s+2,1),str(int(x)),fill=(255,255,0));x+=st
y=math.ceil(y0/st)*st
while y<y1:
    d.line([(0,(y1-y)*s),(cr.width,(y1-y)*s)],fill=(0,150,150) if y%100 else (0,220,220));d.text((1,(y1-y)*s+1),str(int(y)),fill=(255,255,0));y+=st
cr.save(out)
