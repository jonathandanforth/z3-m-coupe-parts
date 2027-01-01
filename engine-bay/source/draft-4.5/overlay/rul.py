import sys
from PIL import Image,ImageDraw
def rul(im,b,s,g=10):
    d=ImageDraw.Draw(im,'RGBA')
    for x in range((b[0]+g-1)//g*g,b[2],g):X=(x-b[0])*s;d.line((X,0,X,im.height),fill=(0,255,255,60 if x%50 else 170));(x%50==0) and d.text((X+1,0),str(x),fill=(255,255,0,255))
    for y in range((b[1]+g-1)//g*g,b[3],g):Y=(y-b[1])*s;d.line((0,Y,im.width,Y),fill=(0,255,255,60 if y%50 else 170));(y%50==0) and d.text((0,Y),str(y),fill=(255,255,0,255))
    return im
b=tuple(map(int,sys.argv[2].split(',')));s=float(sys.argv[3]);im=Image.open('work/web/ru.png').convert('RGB').crop(b);im=im.resize((int(im.width*s),int(im.height*s)),3)
if len(sys.argv)<5:rul(im,b,s)
im.save(sys.argv[1])
