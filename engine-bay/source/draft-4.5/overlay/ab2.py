"""before 4.4 / photo / now / outline for the dark red car from below"""
import sys;sys.path.insert(0,'work')
import underd,rcam
from underd import *
from PIL import Image,ImageDraw,ImageFont
import subprocess
def one(mode,out,box,s,new):
    drop=('left-frame','right-frame','front-panel-lower','condenser-arm')
    if mode=='old':
        rcam.D='project/w/d3_44/light/';M=meshes([(m,c,n) for m,c,n in rcam.table(parts='work/ex44/parts.csv') if not n.startswith(drop)])
    else:M=under(new,drop=drop,body=('nothing_',))
    L=list(panels('work/camdru.npy','work/web/dru.png',box,s,1.3,M=M,mg=1.15)[:3]);L[2]=L[2].point(lambda q:min(255,int(255*(q/255)**.6*1.15)))
    for i in((2,) if mode=='old' else(0,1,2)):L[i].save(f'{out}.{mode}{i}.png')
a=sys.argv;box=tuple(map(int,a[2].split(',')));s=float(a[3]);out=a[1]
if len(a)>5:one(a[5],out,box,s,a[4].split(','));sys.exit()
P=[subprocess.Popen(['python3',a[0],out,a[2],a[3],a[4],m]) for m in('old','now')];[p.wait() for p in P]
L=[Image.open(out+x) for x in('.old2.png','.now0.png','.now2.png','.now1.png')];w,h=L[0].size;im=Image.new('RGB',(2*w+8,2*h+8+60),'white');d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',26)
for i,(p,t) in enumerate(zip(L,('4.4, before','photo of another car, same type and year','4.5, now','4.5 outline on the photo'))):x,y=(i%2)*(w+8),(i//2)*(h+38);im.paste(p,(x,y+30));d.text((x+6,y+1),t,fill='black',font=f)
im.save(out+'.png');print(im.size)
