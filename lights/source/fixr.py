import trimesh,numpy as np
for n in ('high','low'):
    m=trimesh.load(f'out/headlight_bulb_{n}_filament.stl'); print(m.is_watertight); v=m.vertices*[-1,1,1]; q=trimesh.Trimesh(v,m.faces[:,::-1],process=False); f=f'hand/car/headlight_bulb_{n}_filament_right.stl'; q.export(f); print(trimesh.load(f).is_watertight,q.volume)
