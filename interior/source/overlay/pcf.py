import trimesh,numpy as np,manifold3d as mf,pickle,json,os,glob,sys
M=lambda m:mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
def ld(f): m=trimesh.load(f); m.merge_vertices(); return m
mods=sys.argv[1].split(','); N={}
for q in mods:
    for x in json.load(open(f'work/w/out/{q}.json')):
        N[x['name']]=ld(f"work/w/out/{x['name']}.stl")
        if x['side']=='left' and not os.path.exists(f"work/w/out/{x['name']}_right.stl"): k=N[x['name']].copy(); k.apply_scale([-1,1,1]); N[x['name']+'_R']=k
O={os.path.basename(f)[:-4]:ld(f) for f in glob.glob('underbody/stl/*.stl')}
for a in pickle.load(open('work/w/d11/B.pkl','rb')):
    if a[0] not in N: O.setdefault(a[0],a[1])
R=[]
S={}
for n,m in N.items():
    a=M(m); b0=m.bounds
    if a.status()!=mf.Error.NoError: print('bad mesh',n,a.status()); continue
    for k,v in list(O.items())+[(k,v) for k,v in N.items() if k>n]:
        b=v.bounds
        if (b[0]>b0[1]-.05).any() or (b[1]<b0[0]+.05).any(): continue
        if k not in S: S[k]=M(v)
        q=a^S[k]; vol=q.volume()/1e3
        if vol>.03: R.append((vol,n,k,np.array(q.bounding_box()).round().astype(int).tolist()))
for r in sorted(R,key=lambda r:-r[0]): print(f'{r[0]:8.2f}',*r[1:])
