import sys,numpy as np,pyvista as pv
from orth import load,tex
pv.OFF_SCREEN=True
_m={}
def scanmesh(npz='car3.npz',hood=True):
    k=(npz,hood)
    if k not in _m:
        v,f,uv=load(npz);q=v[f].mean(1)
        if hood:f=f[(q[:,2]<900)&~((q[:,1]>560)&(q[:,2]>840))]
        m=pv.PolyData(v,np.c_[np.full(len(f),3),f].ravel());m.active_texture_coordinates=uv;_m[k]=m
    return _m[k]
def shot(eye,foc,fov=40,size=(1500,1050),models=None,hood=True,up=(0,0,1),both=False,scan=True,op=1,npz='car3.npz',light=False):
    P=pv.Plotter(off_screen=True,window_size=size,lighting='none')
    if scan:P.add_mesh(scanmesh(npz,hood),texture=pv.Texture(tex('n')),lighting=light)
    for m,c in models or []:P.add_mesh(m,color=c,opacity=op,smooth_shading=True,split_sharp_edges=True,feature_angle=30,specular=.2,ambient=.35,diffuse=.9)
    e=np.array(eye,float);f=np.array(foc,float)
    for d,i in((e+[600,-300,500],.6),(e+[-700,300,300],.35),(e,.15)):P.add_light(pv.Light(position=d,focal_point=f,intensity=i,light_type='scene light'))
    P.set_background('#30343a')
    P.camera.position=e;P.camera.focal_point=f;P.camera.up=up;P.camera.view_angle=fov;P.camera.clipping_range=(50,6000)
    I=P.screenshot(return_img=True)[...,:3].copy();P.close();return I
if __name__=='__main__':
    from PIL import Image
    V=dict(a=((-500,-900,1300),(-350,0,650)),b=((-900,300,1200),(-450,250,650)),c=((0,-700,1250),(-100,50,650)),d=((700,-500,1200),(400,100,600)))
    ims=[shot(*V[k],45) for k in V]
    o=np.vstack([np.hstack(ims[:2]),np.hstack(ims[2:])]);Image.fromarray(o).resize((2000,1400),Image.LANCZOS).save('persp.jpg',quality=88)
