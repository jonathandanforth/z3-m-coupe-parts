from field import rot
TURNED=True
import trimesh,glob,os,csv,numpy as np,manifold3d as m3
def mf(m,n=''):
    m=m.copy(); m.merge_vertices(digits_vertex=4)
    try: return m3.Manifold(m3.Mesh(m.vertices.astype('f4'),m.faces.astype('u4')))
    except Exception: pass
    P=[]
    for q in m.split(only_watertight=False):
        q.merge_vertices(digits_vertex=3); q.update_faces(q.nondegenerate_faces()); q.fill_holes()
        try: P.append(m3.Manifold(m3.Mesh(q.vertices.astype('f4'),q.faces.astype('u4'))))
        except Exception: print('piece left out',n)
    return m3.Manifold.batch_boolean(P,m3.OpType.Add) if P else m3.Manifold()
D={}
sh=lambda n:n.replace('dash_','',1) if n!='dash_body' else n
for f in sorted(glob.glob('n8/*.stl')): D[os.path.basename(f)[:-4]]=trimesh.load(f)
for r in csv.DictReader(open('dashboard/parts.csv')):
    n=sh(r['name'])
    if n in D or n=='gauge_backing': continue
    f=f'dashboard/{r["stl"]}' if '/' in r['stl'] else f'dashboard/stl/{r["stl"]}'; D[n]=trimesh.load(f)
own=set(D); OFF=WH=np.zeros(3)
for f in glob.glob('interior/stl/*.stl'):
    n=os.path.basename(f)[:-4]
    if n in D or 'dash_'+n in D or sh(n) in D or n in('switch_row','switch_symbols') or any(k in n for k in('mat','belt','door_','seat','carpet','headl','trim_rear','roof','sun','mirror')): continue
    m=trimesh.load(f); b=m.bounds
    if b[0][1]>1300 or b[1][1]<600 or b[1][2]<450: continue
    w=any(k in n for k in('steering','column','turn_signal','wiper_st','ignition','horn','cruise','stalk')); v=m.vertices+(WH if w else OFF if any(k in n for k in('console','gauge','radio','heater','shift','climate')) else 0*OFF)
    pv='interior/draft-12-preview/stl/'+n+'.stl'
    if os.path.exists(pv): m=trimesh.load(pv); v=m.vertices
    
    m.vertices=v; D['int/'+n]=m
M={n:mf(m,n) for n,m in D.items()}; B={n:m.bounds for n,m in D.items()}; bad=[n for n in M if M[n].volume()<=0]; print('no solid',bad)
N=list(D); out=[]
for i,a in enumerate(N):
    for b in N[i+1:]:
        if a not in own and b not in own: continue
        if (B[a][0]>B[b][1]).any() or (B[b][0]>B[a][1]).any(): continue
        q=M[a]^M[b]; v=q.volume()/1e3
        if v>.15: out.append((v,a,b,[round(t) for t in q.bounding_box()]))
out.sort(reverse=True)
old=set(open('work/clash7.txt').read().split('\n')) if os.path.exists('work/clash7.txt') else set()
CH=set(open('work/changed8.txt').read().split('\n'))
out=[o for o in out if o[1] in CH or o[2] in CH]
for o in out[:70]: print(round(o[0],2),*o[1:])
print(len(out))
