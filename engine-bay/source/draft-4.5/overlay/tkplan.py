import sys;sys.path[:0]=['project/w/s2','work']
import os;os.chdir('project/w/s2')
import persp,numpy as np,pyvista as pv
from PIL import Image,ImageDraw
from scipy.ndimage import map_coordinates as mc
from tk import rz_,R,e,f,cx,cy
x0,x1,y0,y1=-350,-165,-385,-235;s=5.5;W,H=int((x1-x0)*s),int((y1-y0)*s)
P=pv.Plotter(off_screen=True,window_size=(W,H),lighting='none');m=persp.scanmesh('car3.npz');P.add_mesh(m,texture=pv.Texture(persp.tex('n')),lighting=False)
P.camera.position=((x0+x1)/2,(y0+y1)/2,2000);P.camera.focal_point=((x0+x1)/2,(y0+y1)/2,0);P.camera.up=(0,1,0);P.camera.parallel_projection=True;P.camera.parallel_scale=(y1-y0)/2;P.camera.clipping_range=(1000,1900)
I=P.screenshot(return_img=True)[...,:3].copy();Z=2000+P.get_image_depth(fill_value=np.nan).copy();P.close()
np.savez('work/web/tkplan.npz',Z=Z,x0=x0,y1=y1,s=s)
ph=np.asarray(Image.open('work/web/ru.png').convert('RGB'),float)
def plan(z):
    X,Y=np.meshgrid(np.arange(W)/s+x0,y1-np.arange(H)/s);q=(np.stack([X,Y,np.full(X.shape,z)],-1)-e)@R.T;u=f*q[...,0]/q[...,2]+cx;w=f*q[...,1]/q[...,2]+cy
    return np.stack([mc(ph[...,k],[w,u],order=1,mode='nearest') for k in range(3)],-1).clip(0,255).astype('u1')
L=[I,plan(715),plan(730)]
def grid(a):
    o=Image.fromarray(a);d=ImageDraw.Draw(o)
    for x in range(x0,x1,10):d.line([((x-x0)*s,0),((x-x0)*s,H)],fill=(0,255,255) if x%50==0 else (0,110,130));d.text(((x-x0)*s+1,0),str(x),fill='white') if x%20==0 else 0
    for y in range(y0+5,y1,10):d.line([(0,(y1-y)*s),(W,(y1-y)*s)],fill=(0,255,255) if y%50==0 else (0,110,130));d.text((0,(y1-y)*s),str(y),fill='white') if y%20==0 else 0
    return np.asarray(o)
Zm=np.nan_to_num(Z,nan=600);c=((Zm-640)/90).clip(0,1);col=(np.stack([c,1-abs(c-.5)*2,1-c],-1)*230).astype('u1');k=np.abs((Zm/5)%1-.5)>.46;col[k]=(col[k]*.45).astype('u1');L.append(col)
G=[grid(a) for a in L];Image.fromarray(np.vstack([np.hstack(G[:2]),np.hstack(G[2:])])).save('work/web/tp.png');print(W,H)
for y in range(-375,-240,8):print(y,' '.join('%4.0f'%Z[int((y1-y)*s),int((x-x0)*s)] if np.isfinite(Z[int((y1-y)*s),int((x-x0)*s)]) else '   .' for x in range(-345,-168,8)))
print('    ',' '.join('%4d'%x for x in range(-345,-168,8)))
