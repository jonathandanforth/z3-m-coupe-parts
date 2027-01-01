"""ovc.py cam.npy photo out x0,y0,x1,y1 scale names..  car-frame parts over an undistorted photo (camera: f, rotvec, eye, k, pp)"""
import sys;OC=sys.argv[1:];sys.argv=['x'];sys.path[:0]=['work','project/w/s2']
from ov5 import *
import json,os
c=np.load(OC[0]);R=Ro.from_rotvec(c[1:4]).as_matrix();im=Image.open(OC[1]);pp=(c[8],c[9]) if len(c)>9 else (im.size[0]/2,im.size[1]/2)
def cc(v):return (np.asarray(v)-c[4:7])@R.T
if __name__=='__main__':
    ms=[]
    for a in OC[5:]:
        n,col=(a.split(':')+['#a9a8a4'])[:2]
        f=f'work/n45/fine/{n}.stl';f=f if os.path.exists(f) else f'work/n45/{n}.stl';f=f if os.path.exists(f) else f'project/w/d3/stl/{n}.stl';m=trimesh.load(f);ms.append((cc(m.vertices),m.faces,col))
    b=tuple(map(int,OC[3].split(',')));from bv import edge
    I,Z=shot(ms,b,float(OC[4]),c[0],pp=pp);p=im.convert('RGB').crop(b).resize((I.shape[1],I.shape[0]),3);E=np.array(p);E[edge(I,Z)]=(0,235,255);L=[p,Image.fromarray(I),Image.fromarray(E)];w=L[0].size[0]
    o=Image.new('RGB',(3*w+12,L[0].size[1]));[o.paste(x,(i*(w+6),0)) for i,x in enumerate(L)];o.save(OC[2]);print(o.size)
