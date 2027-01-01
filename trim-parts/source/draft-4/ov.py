import trimesh,glob,sys,os,numpy as np,manifold3d as mf
def L(f):
    m=trimesh.load(f); m.merge_vertices(digits_vertex=4); m.update_faces(m.nondegenerate_faces()); return m
def M(m):
    x=mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
    return x
A={os.path.basename(f)[:-4]:L(f) for f in sorted(glob.glob("out/*.stl"))}
SK=sys.argv[1:]
B={os.path.basename(f)[:-4]:L(f) for f in sorted(glob.glob('../nb3/*.stl'))}
mc={}
def g(k,m):
    if k not in mc:
        try: mc[k]=M(m)
        except Exception:
            try: mc[k]=M(m.convex_hull); hull.add(k)
            except Exception: mc[k]=None
    return mc[k]
bad=set(); hull=set()
al=list(A.items())
for i,(a,ma) in enumerate(al):
    for b,mb in al[i+1:]+list(B.items()):
        if (ma.bounds[0]>mb.bounds[1]).any() or (mb.bounds[0]>ma.bounds[1]).any(): continue
        x,y=g(a,ma),g(b,mb)
        if x is None or y is None: bad.add((a,b)); continue
        if y.is_empty() or str(y.status())!='Error.NoError': bad.add(b); 
        if x.is_empty(): bad.add(a)
        try: v=(x^y).volume()/1000
        except Exception as e: bad.add(b); continue
        if v>.02: 
            r=(x^y).bounding_box(); print(f'{v:8.2f} {a} | {b}  {[round(q) for q in r]}')
print('hull only',sorted(hull));
