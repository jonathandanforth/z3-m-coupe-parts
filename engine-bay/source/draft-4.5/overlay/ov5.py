"""photo 5 (oil pan with pump): camera from its bolt holes; meshes in engine coordinates over the photo. ov5.py out x0,y0,x1,y1 scale file[:color].."""
import sys,os;OA=sys.argv[1:];sys.path[:0]=['work','project/w/s2'];os.environ.setdefault('DISPLAY',':98')
import numpy as np,pyvista as pv,trimesh
from PIL import Image
from scipy.spatial.transform import Rotation as Ro
G=61.5;_p=np.load('work/p5pan.npy');R5=Ro.from_rotvec(_p[:3]).as_matrix();T5=_p[3:6]*G
def L2C(X):
    X=np.atleast_2d(np.asarray(X,float));Y=np.c_[X[:,0]-234+.6*G,X[:,1]-112.7,X[:,2]+60.3];return Y@R5.T+T5
F5=1510.
def px5(X):c=L2C(X);return np.c_[768+F5*c[:,0]/c[:,2],1024+F5*c[:,1]/c[:,2]]
def on5(xy,ax_,val):
    e=-R5.T@T5+np.array((234-.6*G,112.7,-60.3));d=R5.T@np.array([(xy[0]-768)/F5,(xy[1]-1024)/F5,1.]);i='uqh'.index(ax_);return e+d*(val-e[i])/d[i]
def shot(S,box,s,f,pp=(768,1024),bg='#d8d6d0'):
    """meshes already in camera coordinates (x right, y down, z away)"""
    w,h=int((box[2]-box[0])*s),int((box[3]-box[1])*s);P=pv.Plotter(off_screen=True,window_size=(w,h),lighting='none');zz=np.median([v[:,2].mean() for v,_,_ in S]);cc=np.mean([v.mean(0) for v,_,_ in S],0)
    for v,fa,c in S:
        m=trimesh.Trimesh(v,fa,process=False);m.invert() if m.volume<0 else None
        P.add_mesh(pv.wrap(m),color=c,smooth_shading=True,split_sharp_edges=True,feature_angle=30,specular=.3,specular_power=16,ambient=.28,diffuse=.8)
    for e,i in((cc+(-.4*zz,-1.2*zz,-.5*zz),.85),(cc+(zz,-.4*zz,-.4*zz),.35),(np.zeros(3),.4)):P.add_light(pv.Light(position=e,focal_point=cc,intensity=i,light_type='scene light'))
    P.set_background(bg);cm=P.camera;cm.position=(0,0,0);cm.focal_point=(0,0,1);cm.up=(0,-1,0);cm.clipping_range=(50,6000);H_=box[3]-box[1];W_=box[2]-box[0];cm.view_angle=np.degrees(2*np.arctan(H_/2/f));cm.SetWindowCenter(2*((box[0]+box[2])/2-pp[0])/W_,-2*((box[1]+box[3])/2-pp[1])/H_)
    I=P.screenshot(return_img=True)[...,:3].copy();Z=P.get_image_depth(fill_value=np.nan);P.close();return I,Z
def three(out,ph,S,box,s,f,g=.7,parts=('ph','mo','ed')):
    from bv import edge
    I,Z=shot(S,box,s,f);p=Image.open(ph).convert('RGB').crop(box).resize((I.shape[1],I.shape[0]),3).point(lambda q:min(255,int(255*(q/255)**g)));E=np.array(p);E[edge(I,Z)]=(0,235,255);L=[dict(ph=p,mo=Image.fromarray(I),ed=Image.fromarray(E))[k] for k in parts]
    wide=L[0].size[0]>1.6*L[0].size[1];o=Image.new('RGB',(L[0].size[0],sum(x.size[1]+6 for x in L)) if wide else (sum(x.size[0]+6 for x in L),L[0].size[1]));k=0
    for x in L:o.paste(x,(0,k) if wide else (k,0));k+=(x.size[1] if wide else x.size[0])+6
    o.save(out);print(o.size)
def load(a):
    n,c=(a.split(':')+['#a9a8a4'])[:2];return trimesh.load(n),c
if __name__=='__main__':
    ms=[load(a) for a in OA[3:]];three(OA[0],'work/web/a6ae0165.png',[(L2C(m.vertices),m.faces,c) for m,c in ms],tuple(map(int,OA[1].split(','))),float(OA[2]),F5)
