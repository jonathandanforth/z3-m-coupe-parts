import sys;sys.path.insert(0,'project/w/s2');sys.path.insert(0,'work')
import persp,pyvista as pv,numpy as np
from PIL import Image,ImageDraw
def scano(out,box,s,model=()):
    """top view of the textured scan, y up"""
    x0,y0,x1,y1=box;I=[]
    for k in(0,1):
        P=pv.Plotter(off_screen=True,window_size=(int((x1-x0)*s),int((y1-y0)*s)),lighting='none' if not k else 'light kit')
        if not k:P.add_mesh(persp.scanmesh('project/w/s2/car3.npz',True),texture=pv.Texture(persp.tex('n')),lighting=False)
        else:
            for f,c in model:P.add_mesh(pv.read(f),color=c)
        P.enable_parallel_projection();P.camera.focal_point=((x0+x1)/2,(y0+y1)/2,700);P.camera.position=((x0+x1)/2,(y0+y1)/2,1100 if not k else 2000);P.camera.up=(0,1,0);P.camera.parallel_scale=(y1-y0)/2;P.camera.clipping_range=(1,2500);im=Image.fromarray(P.screenshot(return_img=True)[...,:3].copy());P.close()
        d=ImageDraw.Draw(im)
        for x in range(int(np.ceil(x0/50)*50),int(x1),50):d.line(((x-x0)*s,0,(x-x0)*s,im.height),fill=(0,190,190));d.text(((x-x0)*s+2,2),str(x),fill=(255,255,0))
        for y in range(int(np.ceil(y0/50)*50),int(y1),50):d.line((0,(y1-y)*s,im.width,(y1-y)*s),fill=(0,190,190));d.text((2,(y1-y)*s),str(y),fill=(255,255,0))
        I.append(im)
        if not model:break
    o=Image.new('RGB',(I[0].width,sum(i.height for i in I)+4));y=0
    for i in I:o.paste(i,(0,y));y+=i.height+4
    o.save(out)
D='project/w/d3/stl/'
if __name__=='__main__':scano('work/web/so.png',(-720,400,720,840),1.35,[(D+n+'.stl',c) for n,c in(('cowl-cover','#70747a'),('cowl-seal','#c06040'),('cowl-panel','#e0c020'),('control-box-seal','#40a060'),('wiper-spindle-middle','#ff2020'),('wiper-spindle-left','#ff2020'),('cowl-pads','#4060c0'),('cable-duct-lid','#404040'))])
