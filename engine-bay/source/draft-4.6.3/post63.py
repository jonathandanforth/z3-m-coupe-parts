"""4.6.3, last touches in car axes: two plug clips 1.3 mm lower under the calmed cowl cover, room for the middle wiper spindle in its hole"""
import sys;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','work']
import numpy as np,trimesh,manifold3d as M
from sdfkit import man
from headfin_mm import mm
from dec63 import closed,good
D='project/w/d3/';N='work/n463/'
for n,z in(('plug-holder-03',-1.3),('plug-holder-04',-.6)):
    for d in('stl','light'):t=trimesh.load(D+d+'/'+n+'.stl');t.vertices=t.vertices+[0,0,z];t.export(N+d+'/'+n+'.stl')
S=mm(trimesh.load(D+'stl/wiper-spindle-middle.stl'))+mm(trimesh.load(D+'stl/wiper-spindle-seal-middle.stl'));S=M.Manifold.batch_boolean([S.translate(tuple(.6*np.array(a))) for a in((0,0,0),(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(.7,.7,0),(-.7,.7,0),(.7,-.7,0),(-.7,-.7,0))],M.OpType.Add)
for d,c in(('stl',19400),('light',70000)):
    k=man(trimesh.load(N+d+'/cowl-cover.stl'));x=k-S;x=max(x.decompose(),key=lambda q:q.volume());q=closed(x);q=q if len(q.faces)<=c else good(q,c);q.export(N+d+'/cowl-cover.stl');print('cowl',d,round(k.volume()-x.volume(),1),len(q.faces),q.is_watertight)
