"""bv.py out cam(1|2|3) box scale gain file[:color] ... : photo, meshes (engine coordinates) seen by that camera, edges over the photo"""
import sys,os;OA=sys.argv[1:];sys.path[:0]=['work','project/w/s2']
os.environ.setdefault('DISPLAY',':98')
import numpy as np,pyvista as pv,trimesh
from PIL import Image
from fr123 import v1,v2,f,p3,U0,H0,W as PW,H as PH
import cam3,rcam
def camera(c):
    if c==3:return np.r_[p3[0],p3[1:4],p3[4]+U0,p3[5],p3[6]+H0,0,cam3.PP],'work/e3.png'
    v=(v1,v2)[c-1];return np.r_[f,v[:3],v[3:6],0,PW/2,PH/2],('work/web/1e3a1931.png','work/web/9c48022a.png')[c-1]
def shot(ms,v,box,s,smooth=30,light=True):
    w,h=int((box[2]-box[0])*s),int((box[3]-box[1])*s);P=pv.Plotter(off_screen=True,window_size=(w,h),lighting='none')
    for m,c in ms:P.add_mesh(m,color=c,smooth_shading=True,split_sharp_edges=True,feature_angle=smooth,specular=.25,specular_power=14,ambient=.3,diffuse=.8)
    e=np.array(v[4:7]);R=rcam.Ro.from_rotvec(v[1:4]).as_matrix()
    for d,i in((e-R[1]*900+R[0]*300,.75),(e+R[0]*1500-R[1]*300,.4),(e-R[0]*1500,.35)):P.add_light(pv.Light(position=d,focal_point=(-80,0,100),intensity=i,light_type='scene light'))
    P.set_background('#d8d6d0');rcam.cam(P,PW,PH,v,box,s);P.camera.clipping_range=(50,5000);I=P.screenshot(return_img=True)[...,:3].copy();Z=P.get_image_depth(fill_value=np.nan);P.close();return I,Z
def edge(I,Z):
    from scipy.ndimage import binary_dilation
    z=np.where(np.isnan(Z),-9999,Z);g=np.zeros(z.shape,bool)
    for a in(0,1):
        d=np.abs(np.diff(z,axis=a))>7
        if a==0:g[1:]|=d
        else:g[:,1:]|=d
    zz=np.where(np.isnan(Z),-3000,Z);gy,gx=np.gradient(zz);n=np.dstack([gx,gy,np.ones_like(gx)*1.2]);n/=np.linalg.norm(n,axis=2)[...,None]
    for a in(0,1):
        d=(1-(np.take(n,range(2,n.shape[a]),a)*np.take(n,range(0,n.shape[a]-2),a)).sum(2))>.18
        if a==0:g[1:-1]|=d
        else:g[:,1:-1]|=d
    return g
def lay(L,out,wide=1.7):
    w,h=L[0].size
    if w>wide*h:o=Image.new('RGB',(w,len(L)*h+6*(len(L)-1)));[o.paste(x,(0,i*(h+6))) for i,x in enumerate(L)]
    else:o=Image.new('RGB',(len(L)*w+6*(len(L)-1),h));[o.paste(x,(i*(w+6),0)) for i,x in enumerate(L)]
    o.save(out);print(o.size)
def photo(c,box,s,g):
    v,ph=camera(c);return Image.open(ph).convert('RGB').crop(box).resize((int((box[2]-box[0])*s),int((box[3]-box[1])*s)),3).point(lambda q:min(255,int(255*(q/255)**(1/g))))
def load(a):
    n,c=(a.split(':')+['#a9a8a4'])[:2];return pv.wrap(trimesh.load(n)),c
if __name__=='__main__':
    out,c,box,s,g=OA[0],int(OA[1]),tuple(map(int,OA[2].split(','))),float(OA[3]),float(OA[4]);v,_=camera(c);ms=[load(a) for a in OA[5:]]
    I,Z=shot(ms,v,box,s);p=photo(c,box,s,g);E=np.asarray(p).copy();k=edge(I,Z);E[k]=(255,90,0);lay([p,Image.fromarray(I),Image.fromarray(E)],out)
