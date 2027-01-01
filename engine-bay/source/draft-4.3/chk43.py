import trimesh,glob,os,numpy as np,manifold3d as M,sys,itertools,json
D='/home/user/w/d4/';bad=[];K={};BB={};pc={}
for f in sorted(glob.glob(D+'stl/*.stl')):
    n=os.path.basename(f)[:-4];m=trimesh.load(f);
    if not m.is_watertight or len(m.faces)>=20000 or m.volume<=0:bad.append((n,m.is_watertight,len(m.faces),m.volume))
    q=M.Mesh(np.asarray(m.vertices,'f4'),np.asarray(m.faces,'u4'));q.merge();k=M.Manifold(q);K[n]=k;BB[n]=m.bounds;pc[n]=m.body_count
    if k.status()!=M.Error.NoError:bad.append((n,str(k.status())))
    l=trimesh.load(D+f'light/{n}.stl')
    if not l.is_watertight:bad.append((n,'light open'))
print('checked',len(K),'bad',bad);print('several pieces',{n:c for n,c in pc.items() if c>1})
json.dump(pc,open(D+'pieces.json','w'))
o=[]
for a,b in itertools.combinations(K,2):
    if a.split('-')[0] in('growl','stock') and b.split('-')[0] in('growl','stock'):continue
    if (BB[a][0]<BB[b][1]-.3).all() and (BB[b][0]<BB[a][1]-.3).all():
        v=(K[a]^K[b]).volume()/1e3
        if v>1.5:o.append((round(v,1),round(100*v*1e3/min(K[a].volume(),K[b].volume())),a,b))
o.sort(reverse=True);print(len(o));print('\n'.join(map(str,o[:90])))
