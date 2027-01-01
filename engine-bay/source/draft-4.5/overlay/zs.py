import sys;sys.path[:0]=['project/w/s2','work']
import os;os.chdir('project/w/s2')
import persp,numpy as np,pyvista as pv
def hm(x0,x1,y0,y1,s=2.,npz='car3.npz',ztop=900):
    W,H=int((x1-x0)*s),int((y1-y0)*s);P=pv.Plotter(off_screen=True,window_size=(W,H),lighting='none');P.add_mesh(persp.scanmesh(npz),texture=pv.Texture(persp.tex('n')),lighting=False)
    P.camera.position=((x0+x1)/2,(y0+y1)/2,2000);P.camera.focal_point=((x0+x1)/2,(y0+y1)/2,0);P.camera.up=(0,1,0);P.camera.parallel_projection=True;P.camera.parallel_scale=(y1-y0)/2;P.camera.clipping_range=(1000,1900)
    I=P.screenshot(return_img=True)[...,:3].copy();Z=2000+P.get_image_depth(fill_value=np.nan).copy();P.close();return I,Z,(lambda x,y:Z[min(H-1,max(0,int((y1-y)*s))),min(W-1,max(0,int((x-x0)*s)))])
def table(x0,x1,dx,y0,y1,dy,**k):
    I,Z,g=hm(x0-5,x1+5,y0-5,y1+5,**k);print('      '+' '.join('%4d'%x for x in range(x0,x1+1,dx)))
    for y in range(y1,y0-1,-dy):print('%5d '%y+' '.join('%4.0f'%g(x,y) if np.isfinite(g(x,y)) else '   .' for x in range(x0,x1+1,dx)))
if __name__=='__main__':a=list(map(int,sys.argv[1:7]));table(*a)
