"""clay.py out mesh:color[,..] dir up cx,cy,cz halfw halfh scale  -- plain view of new parts"""
import sys;sys.path.insert(0,'/tmp')
from ortho import *
def clay(out,ms,views,s=6,bg='#e9e9ec'):
    I=[]
    for n,up,c,w,h in views:
        n=np.array(n,float);n/=np.linalg.norm(n);up=np.array(up,float);up-=n*(up@n);up/=np.linalg.norm(up);rt=np.cross(up,n)
        P=pv.Plotter(off_screen=True,window_size=(int(2*w*s),int(2*h*s)),lighting='none')
        for f,col in ms:P.add_mesh(pv.read(f) if isinstance(f,str) else pv.wrap(f),color=col,smooth_shading=True,split_sharp_edges=True,feature_angle=30,specular=.35,specular_power=20,ambient=.22,diffuse=.8)
        for d,i in((n*.6+up*.9+rt*.5,.8),(n*.5-rt*1.,.35),(n,.15)):P.add_light(pv.Light(position=tuple(np.array(c)+d*1500),focal_point=tuple(c),intensity=i,light_type='scene light'))
        P.set_background(bg);P.enable_parallel_projection();P.camera.focal_point=c;P.camera.position=np.array(c)+n*900;P.camera.up=up;P.camera.parallel_scale=h;P.camera.clipping_range=(1,2500);I.append(Image.fromarray(P.screenshot(return_img=True)[...,:3].copy()));P.close()
    W=max(i.width for i in I);o=Image.new('RGB',(W,sum(i.height for i in I)+4*len(I)));y=0
    for i in I:o.paste(i,(0,y));y+=i.height+4
    o.save(out)
