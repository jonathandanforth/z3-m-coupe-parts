"""gz.py img x0,y0,x1,y1 scale gain out [step]: brightened crop with a pixel grid in full photo pixels"""
import sys
from PIL import Image,ImageDraw,ImageFont
a=sys.argv;b=tuple(map(int,a[2].split(',')));s=float(a[3]);g=float(a[4]);st=int(a[6]) if len(a)>6 else 50
im=Image.open(a[1]).convert('RGB').crop(b);im=im.resize((round(im.width*s),round(im.height*s)),3).point(lambda q:min(255,int(255*(q/255)**(1/g))))
d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
for x in range((b[0]//st+1)*st,b[2],st):d.line([((x-b[0])*s,0),((x-b[0])*s,im.height)],fill=(0,220,255) if x%(2*st)==0 else (0,110,130));d.text(((x-b[0])*s+2,1),str(x),fill=(255,255,0),font=f)
for y in range((b[1]//st+1)*st,b[3],st):d.line([(0,(y-b[1])*s),(im.width,(y-b[1])*s)],fill=(0,220,255) if y%(2*st)==0 else (0,110,130));d.text((1,(y-b[1])*s+1),str(y),fill=(255,255,0),font=f)
im.save(a[5]);print(im.size)
