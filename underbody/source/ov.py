import trimesh,manifold3d as m3,json,glob,os,itertools
P=json.load(open('out/meta.json'));M={}
def mk(m):
    m.merge_vertices(digits_vertex=4); q=m3.Manifold(m3.Mesh(m.vertices.astype('f4'),m.faces.astype('u4'))); return q
def add(n,m):
    try: q=mk(m)
    except Exception: print('open',n); return
    if q.status()!=m3.Error.NoError: print('open',n); return
    M[n]=q
for n,q in P.items():
    f=f'out/{n}.stl'
    if not os.path.exists(f): continue
    m=trimesh.load(f); add(n,m)
    if 'mirr' in q['side']: r=m.copy(); r.vertices[:,0]*=-1; r.invert(); add(n+'~R',r)
mine=list(M)
skip=('Floor_stand','Tire','Wheel','Brake_disc')
for f in sorted(glob.glob('project/m/stl/*.stl')):
    b=os.path.basename(f)
    if b.startswith(skip): continue
    add('*'+b[:-4][:44],trimesh.load(f))
bb={n:q.bounding_box() for n,q in M.items()}
for i,a in enumerate(mine):
    for b in list(M)[i+1:]:
        p,q=bb[a],bb[b]
        if all(p[j]<q[j+3] and q[j]<p[j+3] for j in range(3)):
            v=(M[a]^M[b]).volume()/1e3
            if v>1 and not(a.endswith('~R') and b.endswith('~R')): print(f'{a:28s} {b:46s} {v:8.1f} cm3')
