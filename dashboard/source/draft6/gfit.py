import json,trimesh,glob,os,numpy as np,manifold3d as m3
def mf(m): m.merge_vertices(digits_vertex=4); x=m3.Manifold(m3.Mesh(m.vertices.astype('f4'),m.faces.astype('u4'))); return x if x.status()==m3.Error.NoError else None
man=json.load(open('gout/parts.json')); P=[(n,mf(trimesh.load(f'gout/{n}.{i}.stl'))) for n,q in man.items() for i in range(q['n'])]
bb=lambda a,b:all(a.bounding_box()[j]<b.bounding_box()[j+3] and b.bounding_box()[j]<a.bounding_box()[j+3] for j in range(3))
for i,(a,x) in enumerate(P):
    if x is None: print('open',a); continue
    for b,y in P[i+1:]:
        if y is not None and bb(x,y) and (x^y).volume()>5: print('SELF',a,b,round((x^y).volume()/1e3,2))
F=glob.glob('interior/stl/*.stl')+glob.glob('engine-bay/light-stl/*.stl')+glob.glob('underbody/stl/*.stl')+glob.glob('car/*.stl')+glob.glob('fin/*.stl')
A=np.array([(x.bounding_box()) for _,x in P if x is not None]); lo,hi=A[:,:3].min(0),A[:,3:].max(0)
for f in F:
    m=trimesh.load(f)
    if not((m.bounds[0]<hi).all() and (m.bounds[1]>lo).all()): continue
    y=mf(m); nm=f.split('/')[-3 if 'project' in f else -2][:10]+'/'+os.path.basename(f)[:-4]
    if y is None: print('neighbour open',nm); continue
    r=[(a,round((x^y).volume()/1e3,2)) for a,x in P if x is not None and bb(x,y) and (x^y).volume()>20]
    if r: print(nm,r)
