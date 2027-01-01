import sys
from PIL import Image,ImageDraw,ImageOps
f,o,x0,y0,x1,y1,s,g=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:9]); fl=len(sys.argv)>9
m=ImageOps.exif_transpose(Image.open(f)).convert('RGB')
if fl: m=ImageOps.mirror(m)
m=m.crop((int(x0),int(y0),int(x1),int(y1))); m=m.resize((int(m.width*s),int(m.height*s)),3); d=ImageDraw.Draw(m)
x=-(-x0//g)*g
while x<x1: d.line([((x-x0)*s,0),((x-x0)*s,m.height)],fill=(255,0,0) if x%(5*g)==0 else (0,200,120)); d.text(((x-x0)*s+2,1),str(int(x)),fill='yellow'); x+=g
y=-(-y0//g)*g
while y<y1: d.line([(0,(y-y0)*s),(m.width,(y-y0)*s)],fill=(255,0,0) if y%(5*g)==0 else (0,200,120)); d.text((1,(y-y0)*s+1),str(int(y)),fill='yellow'); y+=g
m.save(o)
