import glob,os
from cablepos import *
for f in sorted(glob.glob(D+'*.stl')):
    n=os.path.basename(f)[:-4]
    if any(k in n for k in('plug','connector','relay','clip','socket','sensor','valve')) and not any(k in n for k in('bolt','nut')):
        m=trimesh.load(f)
        for b in (m.split() if len(m.split())<7 else [m]):
            if b.extents.max()<9:continue
            q,d,t=trimesh.proximity.closest_point(SM,b.vertices[::max(1,len(b.vertices)//300)]);i=d.argmin()
            if d[i]<60:print(n,b.bounds.round().astype(int).tolist(),'gap',round(float(d[i]),1),'at',q[i].round().astype(int).tolist(),'n',SM.face_normals[t[i]].round(2).tolist())
