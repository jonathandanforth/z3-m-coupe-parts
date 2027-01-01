from rend import *
from gs import SL,F1,K1,W,H,W2,H2
import sys
z=np.load('gC.npy'); f2=z[SL['f2']][0]*1000; 
import trimesh
def stl(n): m=trimesh.load(f'out/trim_side_gill_{n}_left.stl'); m.merge_vertices(digits_vertex=4); return m.vertices.view(np.ndarray),m.faces.view(np.ndarray)
it=[(*stl('body'),'yellow'),(*stl('chrome'),'chrome'),(*stl('black'),'black')]
def go(k,f,w,h,img,crop,s,out,kd):
    q=z[SL[k]]; R=cv2.Rodrigues(q[:3])[0]; r=render(it,R,q[3:]*100,f,np.array([w/2,h/2]),w,h); p=cv2.undistort(cv2.imread(img),np.array([[f,0,w/2],[0,f,h/2],[0,0,1.]]),np.array([kd,0,0,0])); x0,x1,y0,y1=crop; a=p[y0:y1,x0:x1]; b=r[y0:y1,x0:x1].copy()
    e=cv2.Canny(cv2.cvtColor(r,6),40,110)[y0:y1,x0:x1]; c=a.copy(); c[e>0]=(255,0,255); o=np.vstack([a,b,c]); cv2.imwrite(out,cv2.resize(o,None,fx=s,fy=s,interpolation=cv2.INTER_AREA))
go('c1',F1,W,H,'g1.jpg',(150,2576,330,820),.8,'rf1.png',K1); go('c2',f2,W2,H2,'g2.jpg',(300,2016,760,1260),1.1,'rf2.png',float(z[SL['k2']][0]))
