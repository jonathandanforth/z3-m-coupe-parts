import sys; sys.path[:0]=['work/w/build']
from build123d import *; from surfmesh import fmesh; import trimesh
S=import_step('new/steering_wheel_rim.step').solids(); i=int(sys.argv[1])
for a,b in((.05,.2),(.06,.25),(.04,.17),(.08,.3),(.03,.15),(.07,.22),(.1,.35)):
    m=fmesh(S[i],a,b)
    for d in(5,4,3):
        q=m.copy(); q.merge_vertices(digits_vertex=d)
        if q.is_watertight: break
    u=trimesh.grouping.group_rows(q.edges_sorted,require_count=1); print(i,a,b,len(q.faces),q.is_watertight,len(u),q.vertices[q.edges_sorted[u[:4]]].round(3).tolist() if len(u) else '',flush=True)
    if q.is_watertight: q.export(f'rimm{i}.stl'); break
