# print direction search: support area/volume by overhang >45 deg, height, contact
import trimesh,numpy as np
from trimesh.creation import icosphere
for n in('end_right','end_test'):
    m=trimesh.load(f'out/cargo_cover_case_{n}.stl');N=m.face_normals;A=m.area_faces;C=m.triangles_center;V=m.vertices
    R=[]
    for u in icosphere(subdivisions=3).vertices:
        h=V@u;b=h.min();c=N@u;H=C@u-b
        bed=(c<-.98)&(H<.4);ov=(c<-.72)&(H>=.4)
        R.append((A[ov].sum(),A[bed].sum(),h.max()-b,(A[ov]*H[ov]*-c[ov]).sum()/1000,*u.round(2)))
    R.sort();print(n);[print([round(float(v),2) for v in r]) for r in R[:7]]
