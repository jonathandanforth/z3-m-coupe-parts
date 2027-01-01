import sys; sys.path[:0]=['work/w/build','work/w/b1311']
from build123d import *; from surfmesh import fmesh
import os
e=import_step('new/headliner_side_edge.step').solids()[0]; h=import_step('work/w/c13/all/headliner.step').solids()[0]; bx=Pos(520,1390,1170)*Box(120,240,80); hh=max((h&bx).solids(),key=lambda q:q.volume); k=e-hh; L=sorted(k.solids(),key=lambda q:-q.volume); print(round(e.volume),[round(q.volume) for q in L]); k=L[0]
export_step(k,'t_.step'); os.system('python work/w/build/sharestep.py t_.step new/headliner_side_edge.step'); k=import_step('new/headliner_side_edge.step').solids()[0]
for a,b in((.05,.2),(.04,.17),(.06,.25),(.1,.3)):
    m=fmesh(k,a,b); w=m.copy(); w.merge_vertices(digits_vertex=5); print(k.is_valid,w.is_watertight)
    if w.is_watertight: break
m.export('new/headliner_side_edge.stl')
