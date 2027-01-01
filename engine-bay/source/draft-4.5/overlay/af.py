import sys;sys.path.insert(0,'project/w/s2')
import os;os.chdir('project/w/s2')
from av import *
L=[]
for foc,d,up,s in(((222,-215,500),(0,-1,.25),(0,0,1),95),((222,-160,540),(.0,-.35,1),(0,1,0),95)):
    m=amesh();P=pv.Plotter(off_screen=True,window_size=(980,980));P.add_mesh(m,texture=atex(),lighting=False);P.set_background('#30343a');P.enable_parallel_projection();d=np.array(d,float);d/=np.linalg.norm(d)
    P.camera.focal_point=foc;P.camera.position=np.array(foc)+d*110;P.camera.up=up;P.camera.parallel_scale=s;P.camera.clipping_range=(.1,400);L.append(P.screenshot(return_img=True)[...,:3])
Image.fromarray(np.hstack(L)).save('work/af.png')
