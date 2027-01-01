"""zv.py out file[:color],... eye(u,q,h) target(u,q,h) width_deg [w h]: close look in engine coordinates"""
import sys,os;os.environ.setdefault('DISPLAY',':98')
import pyvista as pv,trimesh,numpy as np
a=sys.argv;w,h=(int(a[6]),int(a[7])) if len(a)>7 else (1300,900);P=pv.Plotter(off_screen=True,window_size=(w,h),lighting='none')
for x in a[2].split(','):
    n,c=(x.split(':')+['#b9b6ae'])[:2];P.add_mesh(pv.wrap(trimesh.load(n)),color=c,smooth_shading=True,split_sharp_edges=True,feature_angle=30,specular=.25,specular_power=14,ambient=.28,diffuse=.8)
e=np.array(eval(a[3]),float);t=np.array(eval(a[4]),float);d=np.linalg.norm(e-t);s=np.cross(t-e,(0,0,1));s/=np.linalg.norm(s)+1e-9
for p,i in((e+np.array((0,0,d*.8)),.8),(e+s*d,.35),(e-s*d*1.2,.35)):P.add_light(pv.Light(position=p,focal_point=t,intensity=i,light_type='scene light'))
P.set_background('#d8d6d0');P.camera.position=e;P.camera.focal_point=t;P.camera.up=(0,0,1);P.camera.view_angle=float(a[5]);P.camera.clipping_range=(d*.05,d*5);P.screenshot(a[1]);print(a[1])
