"""before (4.4) / photo / now, for a camera and box; ab.py T|R x0,y0,x1,y1 scale out [gain]"""
import sys;sys.path.insert(0,'work')
from cvv import *
from PIL import ImageDraw,ImageFont
def show(cam,box,s,out,gain=1.,old='project/w/d3_44/light/',lab=('4.4, before','photo of another car','4.5, now','4.5 outline on the photo')):
    import csv
    oldc={r['name']:r for r in csv.DictReader(open('work/ex44/parts.csv'))}
    rcam.D='project/w/d3/light/';N=meshes(rcam.table());c=R if cam=='R' else T
    n=panels(*c,box,s,gain,M=N);rcam.D=old;import inspect
    O=meshes(rcam.table(parts='work/ex44/parts.csv'));o=panels(*c,box,s,gain,M=O);L=[o[2],n[0],n[2],n[1]];w,h=L[0].size;im=Image.new('RGB',(2*w+8,2*h+8+60),'white');d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',22)
    for i,(p,t) in enumerate(zip(L,lab)):x,y=(i%2)*(w+8),(i//2)*(h+38);im.paste(p,(x,y+30));d.text((x+6,y+2),t,fill='black',font=f)
    im.save(out);print(im.size)
if __name__=='__main__':a=sys.argv;show(a[1],tuple(map(int,a[2].split(','))),float(a[3]),a[4],float(a[5]) if len(a)>5 else 1.)
