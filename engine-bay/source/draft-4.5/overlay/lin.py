"""draw 3D polylines (engine frame of the front cover or car frame) on photos R, A, B"""
import sys;sys.path[:0]=['project/w/s2','project/w/cad3','work']
import numpy as np
from PIL import Image,ImageDraw
import camr,bund44
v=np.load('project/w/s2/bund44.npy');CR=np.load('project/w/s2/camr2p.npy')
F=np.array((0,-.99922,.0396));LE=np.array((.866,0,.5));UE=np.cross(LE,F);UE/=np.linalg.norm(UE);UE=UE if UE[2]>0 else -UE;LE=LE/np.linalg.norm(LE)
O=np.array([-123.99235559,-197.93221262,663.92246533])
def Q(t,l,u):return O+np.multiply.outer(t,F)+np.multiply.outer(l,LE)+np.multiply.outer(u,UE)
def draw(k,out,lines,box,s):
    f={'r':'work/web/ru.png','a':'work/web/p.png','b':'work/web/35d14e24.png'}[k];im=Image.open(f).convert('RGB')
    if k!='r':im=im.resize((1500,2000),3)
    im=im.crop(box).resize((int((box[2]-box[0])*s),int((box[3]-box[1])*s)),3);d=ImageDraw.Draw(im);pr={'r':lambda X:camr.proj(CR,X),'a':lambda X:bund44.proj(v[:8],X),'b':lambda X:bund44.proj(v[8:16],X)}[k]
    for c,X,*w in lines:
        p=(pr(np.atleast_2d(X))-(box[0],box[1]))*s
        if len(p)==1:x,y=p[0];d.ellipse((x-4,y-4,x+4,y+4),outline=c,width=2)
        else:d.line([tuple(q) for q in p],fill=c,width=w[0] if w else 2)
    im.save(out)
