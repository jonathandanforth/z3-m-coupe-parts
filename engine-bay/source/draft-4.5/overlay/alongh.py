"""alongh.py out u0 u1 q0 q1 s : textured scan seen straight down the bores; q and u can be read whatever the height"""
import sys;OA=sys.argv[1:];sys.path[:0]=['work','project/w/s2']
import numpy as np,os;os.environ.setdefault('DISPLAY',':98')
from ef2 import *
import persp,pyvista as pv
from PIL import Image,ImageDraw
u0,u1,q0,q1,s=map(float,OA[1:6])
v,f,uv=persp.load('car3.npz');L=loc(v);c=L[f];k=(c[...,0].max(1)<u1+30)&(c[...,0].min(1)>u0-30)&(c[...,1].max(1)<q1+30)&(c[...,1].min(1)>q0-30)&(c[...,2].min(1)>150)&(c[...,2].max(1)<520);FF=f[k]
m=pv.PolyData(L,np.c_[np.full(len(FF),3),FF].ravel());m.active_texture_coordinates=uv
P=pv.Plotter(off_screen=True,window_size=(int((u1-u0)*s),int((q1-q0)*s)),lighting='none');P.add_mesh(m,texture=pv.Texture(persp.tex('n')),lighting=False)
cu,cq_=(u0+u1)/2,(q0+q1)/2;P.camera.position=(cu,cq_,2000);P.camera.focal_point=(cu,cq_,0);P.camera.up=(0,1,0);P.camera.parallel_projection=True;P.camera.parallel_scale=(q1-q0)/2;P.camera.clipping_range=(10,3000)
im=Image.fromarray(P.screenshot(return_img=True)[...,:3].copy());d=ImageDraw.Draw(im)
for a in range(int(np.ceil(u0/10))*10,int(u1)+1,10):x=(a-u0)*s;d.line((x,0,x,im.height),fill=(0,255,255) if a%50==0 else (0,110,120));d.text((x+2,1),str(a),fill=(255,255,0))
for b in range(int(np.ceil(q0/10))*10,int(q1)+1,10):y=(q1-b)*s;d.line((0,y,im.width,y),fill=(0,255,255) if b%50==0 else (0,110,120));d.text((1,y),str(b),fill=(255,255,0))
im.save(OA[0]);print(im.size)
