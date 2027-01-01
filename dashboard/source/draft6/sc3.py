import trimesh,numpy as np
s=trimesh.load('scan/stack.glb'); print(s.geometry.keys()); m=s.to_geometry() if hasattr(s,'to_geometry') else s.dump(concatenate=True)
print(len(m.vertices),len(m.faces),m.extents,m.bounds, type(m.visual))
