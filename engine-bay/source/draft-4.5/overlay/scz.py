"""scan from above: texture and height on the same grid"""
import sys;sys.path.insert(0,'project/w/s2');sys.path.insert(0,'work')
import persp,pyvista as pv,numpy as np
from PIL import Image
x0,y0,x1,y1,s=-720,430,720,840,2
P=pv.Plotter(off_screen=True,window_size=((x1-x0)*s,(y1-y0)*s),lighting='none');P.add_mesh(persp.scanmesh('project/w/s2/car3.npz',True),texture=pv.Texture(persp.tex('n')),lighting=False)
P.enable_parallel_projection();P.camera.focal_point=(0,(y0+y1)/2,700);P.camera.position=(0,(y0+y1)/2,1100);P.camera.up=(0,1,0);P.camera.parallel_scale=(y1-y0)/2;P.camera.clipping_range=(1,2500)
im=P.screenshot(return_img=True)[...,:3].copy();z=P.get_image_depth();Z=1100+np.where(np.isnan(z),-5000,z);P.close()
# canvas like o5: 840..420
o=np.zeros((840,2880,3),'u1');o[:im.shape[0]]=im;Image.fromarray(o).save('work/web/os.png');ZZ=np.full((840,2880),-1.,'f4');ZZ[:im.shape[0]]=Z;np.save('work/scz.npy',ZZ);print(ZZ.max(),(ZZ>0).mean())
