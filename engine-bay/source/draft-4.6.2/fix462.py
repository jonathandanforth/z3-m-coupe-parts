"""engine block: a 5 mm plate stood out of the exhaust side where a rib of the left side ran on through the block (slip in block45.py line 50); A/C switch 22 mm out of the manifold's way"""
import sys;sys.path[:0]=['work','project/w/s3','project/w/cad3/sheets']
import numpy as np,trimesh,manifold3d as M
from lo import L,CARV
from sdfkit import man,unman
D='project/w/d3/';N='work/n462/'
for d in('stl','light'):
    t=trimesh.load(D+d+'/engine-block.stl');t.vertices=L(t.vertices);k=man(t);v=k.volume();k=k-M.Manifold.cube((11,40,48)).translate((-143.6,-131.9,31));g=sorted(k.decompose(),key=lambda a:-a.volume());u=unman(g[0]);print(d,len(t.faces),len(u.faces),round((v-k.volume())/1e3,2),[round(a.volume()) for a in g[1:4]],u.is_watertight);u.vertices=CARV(u.vertices);u.export(N+d+'/engine-block.stl')
    t=trimesh.load(D+d+'/ac-compressor-switch.stl');t.apply_translation((-10,-20,0));t.export(N+d+'/ac-compressor-switch.stl')
