import sys;sys.path.insert(0,'work');sys.path.insert(0,'project/w/cad3')
from esec import *
import p3_zu as Z
O=Z.Q(0,0,0);print(O,Z._c)
m=trimesh.load('project/w/d3/stl/timing-cover.stl');q=(m.vertices-O)@np.array([F,LE,UE]).T;print(q.min(0),q.max(0))
go('work/web/es1.png',O,1,[-50,-35,-22,-10,0,10,20,30,40,50,62,75],[('m',m)],((-20,110),(-60,130)),4,60,(6,7))
