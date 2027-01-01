"""textured scan (engine frame) seen square-on, with a mm grid. view(out, dir n, up, center, half w, half h, scale)"""
from lin import *
import os;os.environ.setdefault('DISPLAY',':98')
import pyvista as pv,persp,trimesh
def scan():return persp.scanmesh('project/w/s2/car3e.npz',True)
_T=None
def view(out,n,up,c,w,h,s,meshes=(),tex=True,grid=10,dist=400,lab=1,opacity=1.):
    n=np.array(n,float);n/=np.linalg.norm(n);up=np.array(up,float);up-=n*(up@n);up/=np.linalg.norm(up);rt=np.cross(up,n)
    P=pv.Plotter(off_screen=True,window_size=(int(2*w*s),int(2*h*s)),lighting='none')
    if tex:P.add_mesh(scan(),texture=pv.Texture(persp.tex('n')),lighting=False)
    for m,col in meshes:P.add_mesh(pv.wrap(m),color=col,smooth_shading=True,split_sharp_edges=True,feature_angle=30,specular=.3,ambient=.3,diffuse=.8)
    if meshes:
        for d,i in((n+up*.7+rt*.5,.75),(n-rt,.35)):P.add_light(pv.Light(position=tuple(np.array(c)+d*1000),focal_point=tuple(c),intensity=i,light_type='scene light'))
    P.set_background('#222233');P.enable_parallel_projection();P.camera.focal_point=c;P.camera.position=np.array(c)+n*dist;P.camera.up=up;P.camera.parallel_scale=h;P.camera.clipping_range=(1,dist+300)
    im=Image.fromarray(P.screenshot(return_img=True)[...,:3].copy());P.close();return im,rt,up
def gridon(im,w,h,s,a0,b0,g=10,col=(0,255,255)):
    """a to the right from a0-w, b up from b0-h"""
    d=ImageDraw.Draw(im,'RGBA')
    for a in range(int(np.ceil((a0-w)/g))*g,int(a0+w)+1,g):x=(a-a0+w)*s;d.line((x,0,x,im.height),fill=col+((150,) if a%50==0 else (60,)));d.text((x+2,1),str(a),fill=(255,255,0,255))
    for b in range(int(np.ceil((b0-h)/g))*g,int(b0+h)+1,g):y=(b0+h-b)*s;d.line((0,y,im.width,y),fill=col+((150,) if b%50==0 else (60,)));d.text((1,y),str(b),fill=(255,255,0,255))
    return im
