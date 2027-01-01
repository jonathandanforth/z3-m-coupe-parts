import trimesh,json,glob,os,numpy as np
P=json.load(open('out/meta.json'))
for f in sorted(glob.glob('project/m/stl/*.stl')):
    b=os.path.basename(f)
    if not b.startswith(('Body_side,_roof','Front_b','Front_f','Hood','Rear_quarter','Tailgate.','Rear_bumper','Sill')) : continue
    m=trimesh.load(f); np.random.seed(1); q=trimesh.sample.sample_surface(m,12000)[0]
    for n,d in P.items():
        a=trimesh.load(f'out/{n}.stl')
        for s in((1,-1) if 'mirr' in d['side'] else (1,)):
            z=q*[s,1,1]; k=((z>a.bounds[0])&(z<a.bounds[1])).all(1)
            if k.sum():
                i=a.contains(z[k]); 
                if i.sum(): print(b[:-4],'inside',n,s,int(i.sum()),z[k][i].min(0).round(),z[k][i].max(0).round())
