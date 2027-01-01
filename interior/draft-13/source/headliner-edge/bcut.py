import sys; sys.path[:0]=['work/w/build','work/w/b1311']
from build123d import *; from surfmesh import fmesh
e=import_step('new/headliner_side_edge.step').solids()[0]
for n in('b_pillar_trim','b_pillar_trim_front'):
    s=import_step('work/w/out/'+n+'.step').solids()[0]; k=s-e; L=sorted(k.solids(),key=lambda q:-q.volume); print(n,round(s.volume),[round(q.volume) for q in L]); k=L[0]
    export_step(k,'new/'+n+'.step')
    for a,b in((.05,.2),(.04,.17),(.06,.25),(.1,.3)):
        m=fmesh(k,a,b); w=m.copy(); w.merge_vertices(digits_vertex=5)
        if w.is_watertight: break
    m.export('new/'+n+'.stl'); print(k.is_valid,w.is_watertight,w.bounds.round(0).tolist())
