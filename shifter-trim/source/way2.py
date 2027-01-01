import numpy as np,sys
import manifold3d as mf
from con3 import M
box=lambda x0,x1,y0,y1,z0,z1: mf.Manifold.cube((x1-x0,y1-y0,z1-z0)).translate((x0,y0,z0))
C=M('out/console_frame.stl')
O={'ledge':box(66,101,68.8,88,-18.4,-15.2),'wall':box(55,90,19.2,22.3,-24,-9.5)}
pk=mf.Manifold()
for x in(65.76,-.65,-65.76): pk+=box(x-7.5,x+7.5,-12,-1.6,-10.2,-8.1)+box(x-7.5,x+7.5,-12,-6.2,-10.2,-2.2)
O['pocket']=pk
t0=M('out/trim.stl')
hb=t0^box(40,110,15,95,-60,5); 
def cost(a,dy,dz):
    p=t0.rotate((a,0,0)).translate((0,dy,dz)); return (p^C).volume()
def reg(a,dy,dz):
    p=t0.rotate((a,0,0)).translate((0,dy,dz));r={k:round((p^o).volume(),1) for k,o in O.items()}
    r['where']=[[round(v) for v in c.bounding_box()]+[round(c.volume(),1)] for c in (p^C).decompose() if c.volume()>1]; return r
cur=(0,0,0)
for a in np.arange(0,32,2.5):
    best=None
    s,co=np.sin(np.radians(a)),np.cos(np.radians(a))
    for dy in np.arange(cur[1]-2,cur[1]+3.1,.5):
        for dz in np.arange(cur[2]-3,cur[2]+3.1,.5):
            v=cost(a,dy,dz)+.05*abs(dz-cur[2])
            if best is None or v<best[0]: best=(v,dy,dz)
    cur=(a,best[1],best[2]);print(a,round(best[0],1),cur[1:],reg(*cur))
