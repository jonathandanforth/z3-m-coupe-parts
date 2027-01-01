"""pair.py out dir x0,x1,y0,y1 [hide=] : scan and model, same orthographic view with a car mm grid. dir top/left/right/front or 'ox,oy,oz;nx,ny,nz;ux,uy,uz'"""
import sys,numpy as np
from cmp import *
from obl import obl
D={'top':((0,0,0),(0,0,1),(1,0,0)),'left':((0,0,0),(1,0,0),(0,1,0)),'right':((0,0,0),(-1,0,0),(0,-1,0)),'front':((0,0,0),(0,-1,0),(1,0,0)),'rear':((0,0,0),(0,1,0),(-1,0,0))}
if __name__=='__main__':
    o,d,l=sys.argv[1:4];lim=[float(q) for q in l.split(',')];hide=next((a[5:].split(',') for a in sys.argv if a.startswith('hide=')),());only=next((a[5:].split(',') for a in sys.argv if a.startswith('only=')),None);W=int(next((a[2:] for a in sys.argv if a.startswith('W=')),1000))
    q=D[d] if d in D else [tuple(map(float,s.split(','))) for s in d.split(';')]
    a=obl(*q,lim,W=W);b=obl(*q,lim,W=W,scan=False,models=models(hide,only));v=a.width>1.6*a.height
    c=Image.new('RGB',(a.width,a.height*2) if v else (a.width*2,a.height));c.paste(a);c.paste(b,(0,a.height) if v else (a.width,0));c.save(o,quality=88);print(c.size)
