import sys;sys.path[:0]=['work/cad3p','project/w/cad3/sheets','work','project/w/s2/t46/new']
import turn46 as T,sweep as S,numpy as np,trimesh,math
from lo import L
N='work/n462/light/';D='project/w/d3/light/'
def E(p):
    t=trimesh.load(p);v=T.eng(t.vertices);k=T.man(v,t.faces)
    return k if k.volume()>0 else T.man(v,t.faces[:,::-1])
ob=E(D+'engine-block.stl');nb=E(N+'engine-block.stl');r=S.place(0,0.)
ds=range(0,360,6)
for n,b in(('old',ob),('new',nb)):print('rod1',n,round(max((S.place(0,math.radians(d))^b).volume() for d in ds),1))
def ml(p):
    t=trimesh.load(p);v=L(t.vertices);k=T.man(v,t.faces);return k if k.volume()>0 else T.man(v,t.faces[:,::-1])
a=ml(D+'cylinder-head.stl');b=ml(N+'cylinder-head.stl')
print('old',a.volume()/1e3,'new',b.volume()/1e3,a.bounding_box(),b.bounding_box())
# sides: removed and added material for q above -20 (not exhaust side)
import manifold3d as m
for nm,x in(('removed',a-b),('added',b-a)):
    for lab,lo,hi in(('exhaust q<-45',-400,-45),('middle -45..0',-45,0),('intake q>0',0,400)):
        y=x.trim_by_plane((0,1,0),lo).trim_by_plane((0,-1,0),-hi)
        ps=sorted(y.decompose(),key=lambda p:-p.volume())[:5]
        print(nm,lab,round(y.volume()/1e3,1),'cm3',[(round(p.volume()/1e3,2),[round(c) for c in p.bounding_box()]) for p in ps])
