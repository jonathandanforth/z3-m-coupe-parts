"""my parts against the current body panels, cabin, engine bay and cargo parts"""
import trimesh,manifold3d as m3,json,glob,os,sys
P=json.load(open('out/meta.json')); 
def mf(m): m.merge_vertices(digits_vertex=4); return m3.Manifold(m3.Mesh(m.vertices.astype('f4'),m.faces.astype('u4')))
O={}
def add(n,m):
    try: q=mf(m)
    except Exception: print('open',n); return
    if q.status()!=m3.Error.NoError: print('open',n); return
    O[n]=q
def flip(m): r=m.copy(); r.vertices[:,0]*=-1; r.invert(); return r
D='m-coupe-master/body-update-2026-12-27/'
one={'front_bumper','hatch','hatch_opening','hood','quarter_right','quarter','roof','roof_lip','rear_bumper','rear_glass','sunroof_glass','roof_moulding'}
for f in glob.glob(D+'*.stl'):
    n=os.path.basename(f)[:-4]; m=trimesh.load(f); add('body:'+n,m)
    if n not in one: add('body:'+n+'~R',flip(m))
    elif n=='quarter': pass
import csv
for s in('interior','engine-bay'):
    q={r['name']:r for r in csv.DictReader(open(f'{s}/parts.csv'))}
    for f in glob.glob(f'{s}/stl/*.stl'):
        n=os.path.basename(f)[:-4]
        if n.startswith('frame_rail'): continue
        m=trimesh.load(f); add(s[:3]+':'+n,m)
        if n in q and 'mirr' in ' '.join(map(str,q[n].values())): add(s[:3]+':'+n+'~R',flip(m))
for f in glob.glob('project/m2/near/*.stl'):
    b=os.path.basename(f)
    if b.startswith(('Battery','Tool','Cargo','Shelf','Tie-down','Bumper','Rear_bumper')): add('mas:'+b[:-4][:40],trimesh.load(f))
print(len(O))
bb={n:q.bounding_box() for n,q in O.items()}; R=[]
only=sys.argv[1:]
for n,q in P.items():
    if only and not any(a in n for a in only): continue
    if not os.path.exists(f'out/{n}.stl'): print('none',n); continue
    m=trimesh.load(f'out/{n}.stl')
    for s,k in((n,m),)+(((n+'~R',flip(m)),) if 'mirr' in q['side'] else ()):
        a=mf(k); p=a.bounding_box()
        for b,o in O.items():
            z=bb[b]
            if all(p[j]<z[j+3] and z[j]<p[j+3] for j in range(3)):
                w=a^o; v=w.volume()/1e3
                if v>.5: R.append((v,s,b,[round(i) for i in w.bounding_box()]))
for r in sorted(R,reverse=True): print(f'{r[0]:7.1f} {r[1]:30s} {r[2]:36s} {r[3]}')
