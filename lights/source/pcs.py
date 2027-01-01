import trimesh; m=trimesh.load('work/w/out/headlight_lens.stl')
for q in m.split(only_watertight=False): print(q.volume,q.bounds.round(1).tolist())
