import sys; sys.path.insert(0,'work/w/b1311')
from col1311 import *; import trimesh
h=import_step(N+'steering_wheel_spokes.step').solids()[0]; sp=import_step(N+'steering_spindle.step').solids()[0]
h=max((h-sp).solids(),key=lambda q:q.volume); save('steering_wheel_spokes',h)
a=trimesh.util.concatenate([trimesh.load('rimm0.stl'),trimesh.load('rimm1.stl')]); a.export(N+'steering_wheel_rim.stl'); q=a.copy(); q.merge_vertices(digits_vertex=4); print('rim',q.is_watertight,round(q.volume/1e3,1))
