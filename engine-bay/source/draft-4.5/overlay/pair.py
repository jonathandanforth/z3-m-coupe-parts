"""photo R (left) and the owner's scan from the same camera (right) with pixel rulers. pair.py out x0,y0,x1,y1 s"""
import sys;sys.path.insert(0,'project/w/s2')
import os;os.environ.setdefault('DISPLAY',':98')
from rcam import *
import persp
from PIL import ImageDraw
def rul(im,box,s,g=20):
    d=ImageDraw.Draw(im,'RGBA')
    for x in range((box[0]+g-1)//g*g,box[2],g):X=(x-box[0])*s;d.line((X,0,X,im.height),fill=(0,255,255,90 if x%100 else 200));d.text((X+1,0),str(x),fill=(255,255,0,255))
    for y in range((box[1]+g-1)//g*g,box[3],g):Y=(y-box[1])*s;d.line((0,Y,im.width,Y),fill=(0,255,255,90 if y%100 else 200));d.text((0,Y),str(y),fill=(255,255,0,255))
    return im
box=tuple(map(int,sys.argv[2].split(',')));s=float(sys.argv[3]);v=np.load('project/w/s2/camr2p.npy')
P=pv.Plotter(off_screen=True,window_size=(int((box[2]-box[0])*s),int((box[3]-box[1])*s)),lighting='none')
P.add_mesh(persp.scanmesh('project/w/s2/car3.npz',True),texture=pv.Texture(persp.tex('n')),lighting=False);P.set_background('#1c1e22');cam(P,942,935,v,box,s)
I=Image.fromarray(P.screenshot(return_img=True)[...,:3].copy());ph=Image.open('work/web/ru.png').convert('RGB').crop(box).resize(I.size,3)
o=Image.new('RGB',(I.width*2+6,I.height));o.paste(rul(ph,box,s),(0,0));o.paste(rul(I,box,s),(I.width+6,0));o.save(sys.argv[1]);print(o.size)
