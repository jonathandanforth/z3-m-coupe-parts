"""4.6.3: lower end of the six plug wells in the valve cover: solid seat with an open groove (the voxel version had a hidden cavity behind paper-thin walls); rubber gaskets of the cover"""
import sys;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','work']
import trimesh,numpy as np,manifold3d as M
from sdfkit import man,unman
from gask45 import rot
import vcov63 as V
from untangle63 import untangle;from dec63 import good,closed,re
from multiprocessing import Process
up=(0,0,1);ZB=351.4
cv=man(trimesh.load('work/p463/valve-cover-full.stl'));print('genus before',cv.genus(),round(cv.volume()/1e3,1))
A=M.Manifold.batch_boolean([rot((c,0,ZB),up,[(0,17.6),(0,22.6),(9.,22.6),(13.,20.9),(13.,17.6)],n=128) for c in V.BOREU],M.OpType.Add)
B=M.Manifold.batch_boolean([rot((c,0,ZB-1),up,[(0,18.9),(0,21.3),(4.2,21.3),(4.2,18.9)],n=128) for c in V.BOREU],M.OpType.Add)
C=M.Manifold.batch_boolean([M.Manifold.cylinder(60,17.6,17.6,128).translate((c,0,ZB-5)) for c in V.BOREU],M.OpType.Add)
C=C^M.Manifold.cube((800,60,14.)).translate((-400,-30,ZB-3))
o=np.array(V.outline(),float)[::-1];S=M.CrossSection([o]);off=lambda c,d:c.offset(d,M.JoinType.Round,2.,64)
BO=V.BI+V.BE+V.B5+[V.BF];disc=lambda r:M.CrossSection.batch_boolean([M.CrossSection.circle(r,96).translate((b[0],b[1])) for b in BO],M.OpType.Add)
def path(w):
    """band of half width w: 6.2 mm inside the edge, and round the inside of every bolt"""
    c=off(S,-6.2)-disc(9.6);c=off(off(c,-3.),3.);c=off(off(c,5.),-5.);c=max([M.CrossSection([p]) for p in c.to_polygons()],key=lambda x:x.area());return off(c,w)-off(c,-w)
TQ=(67.3,-67.3);ring=lambda y,r0,r1,u0,u1,z1:((M.Manifold.cylinder(u1-u0,r1,r1,128)-M.Manifold.cylinder(u1-u0,r0,r0,128)).rotate((0,90,0)).translate((u0,y,362.2)))^M.Manifold.cube((20,80,40)).translate((u0-5,y-40,z1-40))
bx=M.Manifold.batch_boolean([M.Manifold.cube((16,2*20.,20)).translate((-381.,y-20.,345.)) for y in TQ],M.OpType.Add)                # above the half-round tongues the groove goes down round them
old=(off(S,-3.4)-off(S,-9.2)).extrude(4.9).translate((0,0,ZB))-bx;BH=disc(4.1).extrude(60.).translate((0,0,330.))
cams=M.Manifold()
new=(path(2.1).extrude(5.2).translate((0,0,ZB-1)))-bx;new=new+ring(67.3,21.4,26.,-376.,-373.,355.6)+ring(-67.3,21.4,26.,-376.,-373.,355.6)
cv=(cv+A+(old-BH))-C-B-new;cv=max(cv.decompose(),key=lambda d:d.volume());print('genus after',cv.genus(),round(cv.volume()/1e3,1))
t=unman(cv);p=[q for q in t.split(only_watertight=False) if q.volume>0];t=max(p,key=lambda q:q.volume);t.export('work/p463/valve-cover-full1.stl')
def j(n,d):
    g=good(r,n);g=max([q for q in g.split(only_watertight=False) if q.volume>0],key=lambda q:q.volume);g=untangle(g,24,.25,d);f='work/p463/%s/valve-cover.stl'%d;g.export(f);q=trimesh.load(f);print(d,q.is_watertight,len(q.faces),round(q.volume/t.volume,5),'genus',man(q).genus(),flush=True)
def gas():
    H=man(trimesh.load('work/p463/head_full.stl'));g=(path(1.9).extrude(4.).translate((0,0,ZB)))-bx;g=g+ring(67.3,21.6,23.3,-375.8,-373.2,355.2)+ring(-67.3,21.6,23.3,-375.8,-373.2,355.2)
    c=cv;print('gasket: in cover',round((g^c).volume(),1),'in head',round((g^H).volume(),1));k=g-c-H;print('pieces',[round(d.volume(),1) for d in k.decompose()][:8]);k=max(k.decompose(),key=lambda d:d.volume());print('genus',k.genus())
    w=M.Manifold.batch_boolean([rot((c,0,ZB),up,[(0,19.05),(0,21.15),(2.6,21.15),(3.1,20.7),(3.1,19.5),(2.6,19.05)],n=128) for c in V.BOREU],M.OpType.Add);w=w-H-cv
    for n,x in(('valve-cover-gasket',k),('valve-cover-plug-gaskets',w)):
        for d,e,c in(('stl',.03,19000),('light',.01,40000)):
            y=x.simplify(e);q=closed(y);assert q.is_watertight;q=q if len(q.faces)<=c else good(q,c,1);q.export('work/p463/%s/%s.stl'%(d,n));print(n,d,len(q.faces),q.is_watertight,q.bounds.round(1).tolist(),round(q.volume/1e3,2),len(q.split(only_watertight=False)))
if __name__=='__main__':
    G=Process(target=gas);G.start()
    r=untangle(t,16,.3,'full');r.export('work/p463/valve-cover-full2.stl')
    P=[Process(target=j,args=a) for a in((19800,'stl'),(120000,'light'))];[p.start() for p in P];[p.join() for p in P+[G]]
