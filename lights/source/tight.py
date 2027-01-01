import trimesh,glob,sys
from lib import M,T
for f in sorted(glob.glob('hand/car/*.stl')):
    m=trimesh.load(f)
    if m.is_watertight and m.volume>0: continue
    import cadquery as cq
    src=trimesh.load(f,process=False); src.merge_vertices(digits_vertex=5)
    ok=src.is_watertight; 
    if not ok:
        k=[M(trimesh.Trimesh(p.vertices,p.faces)) for p in src.split(only_watertight=False)]; src=trimesh.util.concatenate([T(x.simplify(.004)) for x in k if not x.is_empty()])
    src.export(f); r=trimesh.load(f); print(f[9:],'was open; now',r.is_watertight,round(r.volume,2))
