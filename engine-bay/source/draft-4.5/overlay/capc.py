import trimesh,numpy as np
for n in('injector-cover-caps','engine-cover-caps','engine-cover-stripes','engine-cover-lettering','oil-filler-cap','valve-cover','coil-plate-nuts','valve-cover-nuts'):
    try:m=trimesh.load(f'project/w/d3/stl/{n}.stl')
    except Exception:print(n,'-');continue
    print(n,m.bounds.round(1).tolist(),[(q.bounds.mean(0)).round(1).tolist() for q in sorted(m.split(only_watertight=False),key=lambda q:-q.area)[:9]])
