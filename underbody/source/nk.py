"""nk.py name[,name..] : overlap of the named parts with everything else in the car"""
import trimesh,manifold3d as m3,json,glob,os,sys,pickle
P=json.load(open('out/meta.json')); N=sys.argv[1].split(','); T=float(sys.argv[2]) if len(sys.argv)>2 else .15
def mk(m):
    m.merge_vertices(digits_vertex=4); return m3.Manifold(m3.Mesh(m.vertices.astype('f4'),m.faces.astype('u4')))
M={}
def add(n,m):
    try: q=mk(m)
    except Exception: return
    if q.status()==m3.Error.NoError: M[n]=q
L=[]
for n,q in P.items():
    if os.path.exists(f'out/{n}.stl'): L.append((n,f'out/{n}.stl',0,'mirr' in q['side'],0))
R=''
LV='LEVEL' in os.environ   # engine set turned level about its mounts, 4 mm down and 3 to the left
C='project/nkc/'; os.makedirs(C,exist_ok=True)
for d,t in((R+'engine-bay/stl/','eng'),(R+'interior/stl/','int'),(R+'m-coupe-master/body-update-2026-12-27/','body')):
    import csv
    side={}
    try: side={r['name']:'mirr' in r.get('side','') for r in csv.DictReader(open(d.replace('stl/','')+'parts.csv'))}
    except Exception: pass
    for f in glob.glob(d+'*.stl'):
        b=os.path.basename(f); g=C+t+'_'+b
        if not os.path.exists(g): import shutil; shutil.copyfile(f,g)
        L.append((t+':'+b[:-4],g,-10 if t=='eng' else 0,side.get(b[:-4],False),1))
S=[]
hit=lambda n:any(n.startswith(a) for a in N)
B={}
for n,f,dz,mir,_ in L:
    if hit(n): m=trimesh.load(f); add(n,m); S.append(n)
bb=[M[n].bounding_box() for n in S if n in M]
near=lambda b:any(all(p[j]<b[1][j] and b[0][j]<p[j+3] for j in range(3)) for p in bb)
for n,f,dz,mir,_ in L:
    m=trimesh.load(f)
    if dz: m.apply_translation((0,0,dz))
    if dz and LV: m.apply_transform(trimesh.transformations.rotation_matrix(0.0698132-0.03958,(1,0,0),(0,24,326))); m.apply_translation((0,0,-1.8))
    if not hit(n) and near(m.bounds): add(n,m)
    if mir:
        q=m.copy(); q.vertices[:,0]*=-1; q.invert()
        if near(q.bounds): add(n+'~R',q)
print('checked',len(S),'near',len(M)-len(S), 'not closed:',[n for n in S if n not in M])
done=set()
for a in S:
    if a not in M: continue
    for b in M:
        if b==a or (b,a) in done: continue
        done.add((a,b)); v=(M[a]^M[b]).volume()/1e3
        if v>T: print(f'{a:28s} {b:46s} {v:8.2f} cm3',[round(x) for x in (M[a]^M[b]).bounding_box()])
