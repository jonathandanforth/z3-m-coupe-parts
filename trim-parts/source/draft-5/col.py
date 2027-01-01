"""overlaps and gaps: every new part against every other new part, then against the car's own neighbors"""
import trimesh,glob,os,sys,numpy as np,manifold3d as mf
def L(f): return trimesh.load(f)
def M(m): return mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
D='project/w/n6/car/'; A={os.path.basename(f)[:-4]:L(f) for f in sorted(glob.glob(D+'*.stl'))}; H={n:M(m) for n,m in A.items()}
al=list(A)
for i,a in enumerate(al):
    for b in al[i+1:]:
        if (A[a].bounds[0]>A[b].bounds[1]).any() or (A[b].bounds[0]>A[a].bounds[1]).any(): continue
        X=H[a]^H[b]; v=X.volume()
        if v>1: print(a,'|',b,round(v,1),[round(t) for t in X.bounding_box()])
