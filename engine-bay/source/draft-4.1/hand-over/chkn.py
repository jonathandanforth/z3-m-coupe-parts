import trimesh,glob,os,numpy as np,manifold3d as M
D='/home/user/w/d3/';N=open('/tmp/new42.txt').read().split()+['wiper-hole-cap'];K={};B={}
for f in glob.glob(D+'stl/*.stl'):
    n=os.path.basename(f)[:-4];m=trimesh.load(f);B[n]=m.bounds
    q=M.Mesh(np.asarray(m.vertices,'f4'),np.asarray(m.faces,'u4'));q.merge();K[n]=M.Manifold(q)
s=set();o=[]
for a in N:
    for b in K:
        if a==b or (b,a) in s:continue
        s.add((a,b))
        if (B[a][0]<B[b][1]-.02).all() and (B[b][0]<B[a][1]-.02).all():
            v=(K[a]^K[b]).volume()
            if v>8:o.append((round(v),a,b))
for r in sorted(o,reverse=True):print(r)
