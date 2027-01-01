import sys;sys.path.insert(0,'work')
import gsolve;from gsolve import *
gsolve.W,gsolve.H=720,960
C=lambda X,Y:((X*1.054-1058)/1.4583,Y*1.054/1.4583)
# places read from the photo against parts fixed by the scan
N=['booster low rim','booster left rim','booster right-low rim','cyl front end','reservoir low front corner','heater valve body','heater coil top','rail']
import trimesh
D='project/w/d3/stl/'
b=trimesh.load(D+'brake-booster.stl');v=b.vertices
print('cyl',trimesh.load(D+'brake-master-cylinder.stl').bounds.round(0).tolist())
sec=[ (y,b.section((0,1,0),(0,y,0)).bounds.round(0).tolist()) for y in(490,500,515,530,550,570,590)];print(sec)
