"""my pieces against the car model's new cargo area"""
import trimesh,glob,os,numpy as np,manifold3d as mf,sys
M=lambda m: mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
L=lambda f:trimesh.load(f)
A={os.path.basename(f)[:-4]:L(f) for f in sorted(glob.glob('car/*.stl'))}; B={}
for f in sorted(glob.glob('nb/*.stl')):
    n=os.path.basename(f)[:-4]; m=L(f); B[n]=m
    if n in('c_pillar_trim','quarter_trim','f_rear_rail_trim','f_cargo_cover_holder'): r=m.copy(); r.vertices[:,0]*=-1; r.invert(); B[n+' (right)']=r
print({n:(m.is_watertight,m.bounds.round(0).tolist()) for n,m in B.items()})
H={}
for a,m in A.items():
    for b,n in B.items():
        if (m.bounds[0]>n.bounds[1]).any() or (n.bounds[0]>m.bounds[1]).any(): continue
        for k,q in((('a',a),m),(('b',b),n)):
            if k not in H: H[k]=M(q)
        try: X=H['a',a]^H['b',b]; v=X.volume()
        except Exception as e: print(a,b,e); continue
        if v>5: print(a,'|',b,round(v),[round(t) for t in X.bounding_box()])
        elif H['b',b].status()!=mf.Error.NoError: print(a,'|',b,'not solid')
