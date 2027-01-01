import trimesh,glob,numpy as np,sys
for f in "1f101eb7 38df0420 4f282a65 5f3c2c40 95e8fc98 984a12fe 98919503 b9f33c33 c475f294 d0334af9 d6f5ec1d f26e9ae4".split():
    g=glob.glob(''+f+'*')[0]
    h=open(g,'rb').read(12)
    if h[:4]!=b'glTF': print(f,h[:8]); continue
    s=trimesh.load(g,file_type='glb'); m=[x for x in s.dump()]; v=np.concatenate([q.vertices for q in m]); print(f,len(m),len(v),(v.max(0)-v.min(0)).round(2),list(s.geometry)[:2])
