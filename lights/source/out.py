import trimesh,numpy as np
from shapely.ops import unary_union
from shapely.geometry import Polygon
B='m-coupe-master/body-update-2026-12-27/'
for n in('headlamp','tail_lamp'):
    m=trimesh.load(B+n+'.stl'); T=m.triangles[:,:,[0,2]]; P=[Polygon(t) for t in T]; P=[p.buffer(.01) for p in P if p.area>1e-4]
    u=unary_union(P); print(n,u.geom_type,round(u.area),[round(Polygon(i).area) for g in getattr(u,'geoms',[u]) for i in g.interiors])
    q=max(getattr(u,'geoms',[u]),key=lambda g:g.area); np.save(f'work/w/{n}_outline.npy',np.array(q.exterior.coords)); q=q.simplify(.3); print(np.round(np.array(q.exterior.coords),1).tolist())
    # y surface along grid
    I=trimesh.ray.ray_triangle.RayMeshIntersector(m)
    for z in (530,560,590) if n=='headlamp' else (600,650,700,740):
        x=np.arange(280,730,20.); s=-1 if n=='headlamp' else 1
        o=np.c_[x,np.full_like(x,3300*s),np.full_like(x,z)]; h,r,_=I.intersects_location(o,np.tile([0,-s,0],(len(x),1)),multiple_hits=False)
        print(z,{int(x[i]):round(float(p[1]),1) for p,i in zip(h,r)})
