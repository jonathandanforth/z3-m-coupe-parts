import cadquery as cq,trimesh,json
from OCP.BRepTools import BRepTools
R=json.load(open('out/r.json')) 
s=cq.Shape.importBrep('out/tyre_lettering_rear.brep')
for t,a in((.5,.5),(.6,.6),(.7,.7),(.9,.6),(.6,.9),(.45,.8),(1,.9)):
    BRepTools.Clean_s(s.wrapped); v,f=s.tessellate(t,a); m=trimesh.Trimesh([p.toTuple() for p in v],f)
    for d in(4,3):
        q=m.copy(); q.merge_vertices(digits_vertex=d); q.update_faces(q.nondegenerate_faces()); print(t,a,d,len(q.faces),q.is_watertight)
        if q.is_watertight and len(q.faces)<20000: break
    else: continue
    break
q.export('out/tyre_lettering_rear.stl'); r=q.copy(); r.vertices[:,0]*=-1; r.vertices[:,1]=2*2459-r.vertices[:,1]; r.export('out/tyre_lettering_rear_right.stl')
for n in('tyre_lettering_rear','tyre_lettering_rear_right'):
    m=trimesh.load(f'out/{n}.stl'); print(m.is_watertight,m.volume/1e3); R[n].update(ok=bool(m.is_watertight),tri=len(m.faces))
json.dump(R,open('out/r.json','w'))
