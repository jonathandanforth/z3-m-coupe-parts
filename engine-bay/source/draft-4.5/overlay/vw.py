"""quick shaded look: vw.py out az,el[,zoom] file[:color].. (engine coordinates)"""
import sys,os;os.environ.setdefault('DISPLAY',':98')
import numpy as np,pyvista as pv,trimesh
o,v=sys.argv[1:3];V=[tuple(map(float,a.split(','))) for a in v.split('/')];P=pv.Plotter(off_screen=True,shape=(1,len(V)) if len(V)<3 else (2,(len(V)+1)//2),window_size=(1500,700 if len(V)<3 else 1200),border=False)
for i,(az,el,*z) in enumerate(V):
    P.subplot(i//((len(V)+1)//2) if len(V)>2 else 0,i%((len(V)+1)//2) if len(V)>2 else i)
    for a in sys.argv[3:]:
        n,c=(a.split(':')+['#a9a8a4'])[:2];m=trimesh.load(n);P.add_mesh(pv.wrap(m),color=c,smooth_shading=True,split_sharp_edges=True,feature_angle=30,specular=.25)
    P.set_background('white');a,e=np.radians(az),np.radians(el);d=np.array((np.cos(e)*np.cos(a),np.cos(e)*np.sin(a),np.sin(e)));P.camera_position=[tuple(d*1000),(0,0,0),(0,0,1) if abs(el)<80 else (1,0,0)];P.reset_camera();P.camera.zoom(z[0] if z else 1.4)
P.screenshot(o);P.close()
