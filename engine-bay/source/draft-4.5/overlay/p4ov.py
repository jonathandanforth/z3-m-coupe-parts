"""photo 4: carriers and camshafts, each with its own solved place, all seen by the one camera (f 1510)"""
import sys,os;OA=sys.argv[1:];sys.path[:0]=['work','project/w/s2'];os.environ.setdefault('DISPLAY',':98')
import numpy as np,trimesh,pyvista as pv
from PIL import Image
from p4cam import *
from ef2 import Fw,Q,H as HH,W as CAR
from bv import edge
O=CAR(0.,0,0)
def eng(f):m=trimesh.load(f);m.vertices=(m.vertices-O)@np.c_[Fw,Q,HH];return m
def place(new=True,phi=(0,0)):
    out=[];N='work/n45/fine/' if new else 'project/w/d3_44/stl/'
    for L,t,nm,sd in((LOW,0,'exhaust',-1),(TOP,1,'intake',1)):
        p,r,H_,_=solve(L,t);R,T,C_,a,b=pose(H_,F_)
        if new:m=trimesh.load(f'work/carr_{nm}_own.stl');v=m.vertices*(1,1,1 if sd<0 else -1)
        else:m=eng(N+f'bearing-ledge-{nm}.stl');v=m.vertices;b=v[:,2]-v[:,2].min();v=np.c_[v[:,0]-(-348.6+0 if 0 else 0),61-sd*v[:,1],b*(1 if sd<0 else -1)]
        out.append((v@R.T+T,m.faces,'#b4b3ae'))
    for D,sg,nm,sd,ph in((EX,1,'exhaust',-1,phi[0]),(IN,-1,'intake',1,phi[1])):
        o,d,r=fit(D,sg);m=eng(N+f'camshaft-{nm}.stl');v=m.vertices-(0,sd*62,344);y=np.cross((0,0,1.),d);y/=np.linalg.norm(y);z=np.cross(d,y);c,s=np.cos(ph),np.sin(ph)
        q=v[:,1]*c-v[:,2]*s;h=v[:,1]*s+v[:,2]*c;out.append((o+np.outer(v[:,0],d)+np.outer(q,y)+np.outer(h,z),m.faces,'#77726c'))
    return out
def shot(S,box,s):
    w,h=int((box[2]-box[0])*s),int((box[3]-box[1])*s);P=pv.Plotter(off_screen=True,window_size=(w,h),lighting='none')
    for v,f,c in S:
        m=trimesh.Trimesh(v,f,process=False);m.invert() if m.volume<0 else None
        P.add_mesh(pv.wrap(m),color=c,smooth_shading=True,split_sharp_edges=True,feature_angle=30,specular=.35,specular_power=18,ambient=.28,diffuse=.8)
    for e,i in(((-300,-900,-100),.8),((600,-300,-300),.35),((0,0,-200),.4)):P.add_light(pv.Light(position=e,focal_point=(0,50,550),intensity=i,light_type='scene light'))
    P.set_background('#c9a57c');cm=P.camera;cm.position=(0,0,0);cm.focal_point=(0,0,1);cm.up=(0,-1,0);cm.clipping_range=(100,3000)
    # off-axis window for the crop
    cx_,cy_=(box[0]+box[2])/2,(box[1]+box[3])/2;H_=box[3]-box[1];W_=box[2]-box[0];cm.view_angle=np.degrees(2*np.arctan(H_/2/F_));cm.SetWindowCenter((cx_-1024)/(W_/2),-(cy_-768)/(H_/2)) if 0 else cm.SetWindowCenter(2*(cx_-1024)/W_,-2*(cy_-768)/H_)
    I=P.screenshot(return_img=True)[...,:3].copy();Z=P.get_image_depth(fill_value=np.nan);P.close();return I,Z
def three(out,S,box,s,g=.7,parts=('ph','mo','ed')):
    I,Z=shot(S,box,s);p=Image.open('work/p4r.png').crop(box).resize((I.shape[1],I.shape[0]),3).point(lambda q:min(255,int(255*(q/255)**g)));E=np.array(p);E[edge(I,Z)]=(0,235,255);L=[dict(ph=p,mo=Image.fromarray(I),ed=Image.fromarray(E))[k] for k in parts]
    o=Image.new('RGB',(L[0].size[0],sum(x.size[1]+6 for x in L)));y=0
    for x in L:o.paste(x,(0,y));y+=x.size[1]+6
    o.save(out);return o
if __name__=='__main__':
    S=place(True,(float(OA[0]),float(OA[1])));three('work/p4o.png',S,(90,600,1700,1420),.95,parts=('ph','mo'));three('work/p4o2.png',S,(110,620,900,960),1.9,parts=('ed','mo'))
    A=three('work/p4o3.png',S,(110,960,900,1270),1.95,parts=('ed','mo'));A=three('work/p4o4.png',S,(900,960,1690,1290),1.95,parts=('ed','mo'))
