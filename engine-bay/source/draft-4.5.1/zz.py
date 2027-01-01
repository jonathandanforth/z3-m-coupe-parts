import sys
from PIL import Image,ImageDraw,ImageOps
F=dict(R='work/web/ru.png',T='work/web/tdv.png',H='work/web/b8f58793.png')
def z(c,b,s,g=.7,st=10):
    im=Image.open(F[c]).convert('RGB').crop(b).resize((int((b[2]-b[0])*s),int((b[3]-b[1])*s)),3).point(lambda q:min(255,int(255*(q/255)**g)));im=ImageOps.autocontrast(im,1);d=ImageDraw.Draw(im,'RGBA')
    for x in range((b[0]//st+1)*st,b[2],st):X=(x-b[0])*s;d.line((X,0,X,im.height),fill=(0,255,255,150 if x%50==0 else 50));d.text((X+1,0),str(x),fill='yellow') if x%(2*st)==0 else None
    for y in range((b[1]//st+1)*st,b[3],st):Y=(y-b[1])*s;d.line((0,Y,im.width,Y),fill=(0,255,255,150 if y%50==0 else 50));d.text((0,Y),str(y),fill='yellow') if y%(2*st)==0 else None
    return im
A=sys.argv[1:];I=[]
for a in A[1:]:
    c,b,s,*g=a.split(':');I.append(z(c,tuple(map(int,b.split(','))),float(s),float(g[0]) if g else .7))
o=Image.new('RGB',(sum(i.width+6 for i in I),max(i.height for i in I)));x=0
for i in I:o.paste(i,(x,0));x+=i.width+6
o.save(A[0]);print(o.size)
