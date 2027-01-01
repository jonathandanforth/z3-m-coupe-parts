"""4.4: every new or changed part against everything else"""
import trimesh,glob,os,json,sys,numpy as np,manifold3d as M
D='project/w/d3/stl/';C='project/w/cad3/out/';N=list(json.load(open('work/new/colors.json')));DROP='hood-stop cam-adjuster-plug cam-adjuster-plug-clip'.split()
L=set(json.load(open('work/new/left.json')))
def man(m):
    q=M.Mesh(np.asarray(m.vertices,'f4'),np.asarray(m.faces,'u4'));q.merge();return M.Manifold(q)
X={}
R42=json.load(open('project/w/s2/R42.json'))
for p in sorted(glob.glob(D+'*.stl')):
    n=os.path.basename(p)[:-4]
    if n.startswith('growl') or n in DROP or n in N:continue
    X[n]=trimesh.load(p)
    if R42.get(n,{}).get('side')=='left':
        m=X[n].copy();m.apply_transform(np.diag([-1,1,1,1]));X[n+'~R']=m
for n in N:
    if not os.path.exists('work/new/'+n+'.stl'):print('no file',n);continue
    X[n]=trimesh.load('work/new/'+n+'.stl')
    if n in L:
        m=X[n].copy();m.apply_transform(np.diag([-1,1,1,1]));X[n+'~R']=m
f=trimesh.load('work/fun/f.stl');f.apply_translation((0,0,10));X['FUNNEL']=f
K={n:man(m) for n,m in X.items()};B={n:m.bounds for n,m in X.items()};S=set();t=[]
O={n:man(trimesh.load(D+n+'.stl')) for n in N if os.path.exists(D+n+'.stl')}
sel=sys.argv[1:]
for a in N:
    if a not in X or (sel and a not in sel):continue
    for b in X:
        if b==a or (b.split('~')[0]==a) or (b,a) in S or (B[a][0]>B[b][1]).any() or (B[a][1]<B[b][0]).any():continue
        S.add((a,b));v=(K[a]^K[b]).volume()/1e3
        if v>.004:
            o=(O[a]^K[b]).volume()/1e3 if a in O else -1;t.append((v,a,b,o))
for v,a,b,o in sorted(t,reverse=True):print(f'{v:8.3f} {a:28s} {b:28s} old {o:.2f}')
