"""overlaps of the changed parts with everything near them: old against new"""
import trimesh,manifold3d as M,numpy as np,glob,os,sys,csv,pickle
D='project/w/d3/stl/';N='work/n45/'
R={r['name']:r for r in csv.DictReader(open('work/ex45/parts.csv'))}
def man(f):
    m=trimesh.load(f);k=[]
    try:
        q=M.Mesh(np.asarray(m.vertices,'f4'),np.asarray(m.faces,'u4'));q.merge();g=M.Manifold(q)
        if g.status()==M.Error.NoError and g.volume()>0:return g
    except Exception:pass
    for b in m.split(only_watertight=False):
        q=M.Mesh(np.asarray(b.vertices,'f4'),np.asarray(b.faces,'u4'));q.merge();g=M.Manifold(q)
        if g.status()==M.Error.NoError:k.append(g if g.volume()>0 else g)
    g=M.Manifold()
    for x in k:g=g+x
    return g
new={os.path.basename(f)[:-4]:f for f in glob.glob(N+'*.stl')};names=set(R)|set(new)
F={n:new.get(n,D+n+'.stl') for n in names if n in new or os.path.exists(D+n+'.stl')};B={};K={}
for n,f in F.items():B[n]=trimesh.load(f).bounds
def g(n):
    if n not in K:K[n]=man(F[n])
    return K[n]
DROP=set('water-outlet condenser-arm'.split())
for d in DROP:F.pop(d,None)
def g0(n):
    k='old '+n
    if k not in K:K[k]=man(D+n+'.stl') if os.path.exists(D+n+'.stl') else M.Manifold()
    return K[k]
sel=sys.argv[1:] or sorted(new);seen=set();O=[]
def opt(n):r=R.get(n,{});return (r.get('option_group',''),r.get('option',''))
for a in sel:
    for b in F:
        if a==b or (b,a) in seen:continue
        seen.add((a,b));x,y=B[a],B[b]
        if (x[0]>y[1]).any() or (y[0]>x[1]).any():continue
        if opt(a)[0] and opt(a)[0]==opt(b)[0] and opt(a)!=opt(b):continue
        v=(g(a)^g(b)).volume()/1e3
        if v>.05:
            w=(g0(a)^g0(b)).volume()/1e3
            if v>w*1.15+.04:O.append((v,a,b+'  (was %.2f)'%w))
for v,a,b in sorted(O,reverse=True):print('%8.2f  %-26s %s%s'%(v,a,b,' *' if b.split()[0] in new else ''))
