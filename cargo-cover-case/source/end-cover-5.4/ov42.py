import sys;sys.path.insert(0,'project/w/r');sys.path.insert(0,'project/w/case')
from c42 import *
import trimesh
from cover import POSE,Ro,ws,CP_,SP_,SK
q=go(1900,30).x
Rm=Ro.from_euler('xyz',POSE[3:],degrees=True)
def car(x,v,w):
    p=Rm.apply([x,CP_*v+SP_*w,SP_*v-CP_*w])+np.array(POSE[:3]);p[0]*=-1;return p
def line(a,pts,col,t=2):
    u=pr(q,np.array(pts));cv2.polylines(a,[np.round(u*8).astype(int)],False,col,t,cv2.LINE_AA,3)
a=im.copy()
from cover import F_in,F_re,R_in,R_re
for f,g,xs,wl in((F_in,F_re,(22,34),(-41,-20)),(R_in,R_re,(32,48),(-27,-8))):
    for F in(f,g):
        for w in(-37 if f is F_in else -19.5,ws(xs[0],F(xs[0]))+1): line(a,[car(x,F(x),w) for x in np.linspace(*xs,5)],(0,60,255) if w<-15 else (0,200,255))
m=trimesh.load('project/w/ec/cover_car.stl');b=m.section_multiplane if 0 else None
# cover outline, faint
P3=m.vertices*[-1,1,1];u=pr(q,P3).astype(np.float32);h=cv2.convexHull(u)
cv2.polylines(a,[h.astype(int)],True,(255,200,0),2)
for A,B in K: cv2.circle(a,tuple(int(v) for v in pr(q,A)[0]),6,(0,255,0),2)
c0=a[420:1010,560:1300];cv2.imwrite('work/o42b.png',np.vstack([cv2.resize(c0,None,fx=1.7,fy=1.7),cv2.resize(im[420:1010,560:1300],None,fx=1.7,fy=1.7)]))
