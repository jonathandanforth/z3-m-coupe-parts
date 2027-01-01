import trimesh,numpy as np,json
D='dashboard/stl/'; man=json.load(open('out/parts.json'))
def heal(m):
    v0=m.volume; b0=m.bounds.copy()
    for d in(3,2):
        q=m.copy(); q.merge_vertices(digits_vertex=d); q.update_faces(q.nondegenerate_faces(height=1e-5)); q.update_faces(q.unique_faces()); q.remove_unreferenced_vertices(); q.fill_holes(); q.fix_normals()
        if q.is_watertight and q.is_volume: break
    else:
        import pymeshfix; f=pymeshfix.MeshFix(m.vertices,m.faces); f.repair(); q=trimesh.Trimesh(getattr(f,'points',getattr(f,'v',None)),getattr(f,'faces',getattr(f,'f',None))) ; q.fix_normals()
    print('  healed',q.is_watertight,q.is_volume,'volume',round(v0/1e3,1),'->',round(q.volume/1e3,1),'box moved',np.abs(q.bounds-b0).max().round(3)); return q
for n,q in man.items():
    ms=[];ch=0
    for i in range(q['n']):
        m=trimesh.load(f'fin/{n}.{i}.stl'); m.merge_vertices(digits_vertex=4)
        if not(m.is_watertight and m.is_volume): print(n,i); m=heal(m); m.export(f'fin/{n}.{i}.stl'); ch=1
        ms.append(m)
    if ch: trimesh.util.concatenate(ms).export(D+n+'.stl')
