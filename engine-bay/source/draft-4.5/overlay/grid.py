import sys
from PIL import Image,ImageEnhance,ImageDraw
def g(src,b,s,o,e=1.4,st=50):
    im=Image.open(src).convert('RGB');q=im.crop(b).resize((int((b[2]-b[0])*s),int((b[3]-b[1])*s)),Image.LANCZOS);q=ImageEnhance.Brightness(q).enhance(e);d=ImageDraw.Draw(q)
    for x in range((b[0]//st+1)*st,b[2],st):d.line([((x-b[0])*s,0),((x-b[0])*s,q.size[1])],fill=(0,255,255) if x%100==0 else (0,110,110));d.text(((x-b[0])*s+2,2),str(x),fill=(255,0,0))
    for y in range((b[1]//st+1)*st,b[3],st):d.line([(0,(y-b[1])*s),(q.size[0],(y-b[1])*s)],fill=(0,255,255) if y%100==0 else (0,110,110));d.text((2,(y-b[1])*s+2),str(y),fill=(255,0,0))
    q.save(o)
if __name__=='__main__':
    a=sys.argv;g(a[1],tuple(map(int,a[2].split(','))),float(a[3]),a[4],float(a[5]) if len(a)>5 else 1.4,int(a[6]) if len(a)>6 else 50)
