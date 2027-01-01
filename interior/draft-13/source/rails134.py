import sys; sys.path.insert(0,'work/w/build')
from build123d import *; from surfmesh import fmesh
for n in('seat_floor_rail','seat_rail_bolts'):
    c=Pos(0,24,0)*import_step(f'work/w/c13/all/{n}.step'); export_step(c,f'work/w/c13/new/{n}.step'); m=fmesh(c,.04,.25); m.export(f'work/w/c13/new/{n}.stl'); print(n,m.is_watertight,m.bounds.round(1).tolist())
