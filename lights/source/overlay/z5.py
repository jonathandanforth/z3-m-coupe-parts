import sys
from PIL import Image,ImageDraw
f,x,y,w,h,z,o=sys.argv[1],*map(float,sys.argv[2:7]),sys.argv[7]
im=Image.open(f).convert('RGB').crop((int(x),int(y),int(x+w),int(y+h))).resize((int(w*z),int(h*z)),Image.LANCZOS); im=im.point(lambda v:min(255,int((v/255)**.6*255))); d=ImageDraw.Draw(im); s=float(sys.argv[8]) if len(sys.argv)>8 else 20
a=(x//s+1)*s
while a<x+w: d.line([((a-x)*z,0),((a-x)*z,im.height)],fill=(0,160,0)); d.text(((a-x)*z+2,2),f'{a:g}',fill=(255,255,0)); a+=s
a=(y//s+1)*s
while a<y+h: d.line([(0,(a-y)*z),(im.width,(a-y)*z)],fill=(0,160,0)); d.text((2,(a-y)*z+2),f'{a:g}',fill=(255,255,0)); a+=s
im.save(o)
