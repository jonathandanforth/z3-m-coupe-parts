"""ov6u.py out x0,y0,x1,y1 scale files[:color]: engine-frame STLs over the upper view of photo 6"""
import sys;OC=sys.argv[1:];sys.argv=['x'];sys.path[:0]=['work','project/w/s2']
from ov5 import *
from bv import edge
import p6up
p=np.load('work/p6up.npy');Rm=p6up.Ro.from_rotvec(p[:3]);ms=[]
for a in OC[3:]:
    n,c=(a.split(':')+['#a9a8a4'])[:2];m=trimesh.load(n if '/' in n else f'work/lo_{n}.stl');ms.append((Rm.apply(m.vertices-p6up.C0)+p[3:6],m.faces,c))
im=Image.open('work/web/e719a83d.png').convert('RGB');b=tuple(map(int,OC[1].split(',')));I,Z=shot(ms,b,float(OC[2]),p6up.f,pp=(768,1024))
q=im.crop(b).resize((I.shape[1],I.shape[0]),3).point(lambda v:min(255,int(255*(v/255)**.65)));E=np.array(q);E[edge(I,Z)]=(0,235,255);L=[q,Image.fromarray(I),Image.fromarray(E)];w,h=q.size;o=Image.new('RGB',(w,3*h+12));[o.paste(x,(0,i*(h+6))) for i,x in enumerate(L)];o.save(OC[0]);print(o.size)
