"""model alternator from the same two directions as work/af.png"""
import sys;sys.path.insert(0,'project/w/cad3/sheets')
import numpy as np,trimesh,pyvista as pv
from alt45 import rigid
Q,t=rigid();D='project/w/d3/light/';L=[]
S=[('work/n45/fine/alternator.stl','#a9a59b')]+[(('work/n45/' if n=='alternator-clamp-bolts' else D)+n+'.stl',c) for n,c in(('alternator-windings','#6e4c3c'),('alternator-pulley','#5b5a58'),('alternator-pivot-spacer','#c9a94a'),('alternator-cover','#4a4a48'),('alternator-clamp-bolts','#c4bda6'),('alternator-bolt','#cfd3d2'),('alternator-shaft','#888888'))]
for foc,d,up,s in(((222,-215,500),(0,-1,.25),(0,0,1),95),((222,-160,540),(.0,-.35,1),(0,1,0),95)):
    P=pv.Plotter(off_screen=True,window_size=(980,980));P.set_background('#30343a');P.enable_parallel_projection();d=np.array(d,float);d/=np.linalg.norm(d)
    P.enable_ssao(radius=8,bias=.4,kernel_size=64) if 0 else None
    for f,c in S:
        m=trimesh.load(f);m.vertices=(np.asarray(m.vertices)-t)@Q;P.add_mesh(pv.wrap(m),color=c,smooth_shading=True,split_sharp_edges=True,feature_angle=30,specular=.25)
    P.camera.focal_point=foc;P.camera.position=np.array(foc)+d*400;P.camera.up=up;P.camera.parallel_scale=s;L.append(P.screenshot(return_img=True)[...,:3])
from PIL import Image
a=Image.fromarray(np.hstack(L));b=Image.open('work/af.png');o=Image.new('RGB',(1960,1960));o.paste(b,(0,0));o.paste(a,(0,980));o=o.crop((0,980,1960,1960));o.save('work/afc.png')
