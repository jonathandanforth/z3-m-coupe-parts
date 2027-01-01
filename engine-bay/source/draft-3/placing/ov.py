"""ov.py prefix ... : overlap in cm3 of the named parts with every other part (mesh booleans)"""
import trimesh,numpy as np,glob,os,sys,manifold3d as M
D='/home/user/w/d3/stl/'
def mk(n):
    a=trimesh.load(D+n+'.stl');q=M.Mesh(np.asarray(a.vertices,'f4'),np.asarray(a.faces,'u4'));q.merge();return M.Manifold(q),a.bounds
A={os.path.basename(f)[:-4]:mk(os.path.basename(f)[:-4]) for f in glob.glob(D+'*.stl')}
air=lambda n:'s' if n.startswith('stock-airbox') else 'g' if n.startswith('growl-') else ''
for g in sys.argv[1:]:
    o=[]
    for n,(m,b) in A.items():
        if not n.startswith(g):continue
        for k,(q,c) in A.items():
            if k==n or (k.startswith(g) and k<n) or {air(k),air(n)}=={'s','g'} or (b[0]>c[1]).any() or (c[0]>b[1]).any():continue
            w=m^q;v=w.volume()/1e3
            if v>.03:o.append((round(v,2),n,k,np.round((np.array(w.bounding_box())[:3]+np.array(w.bounding_box())[3:])/2).astype(int).tolist()))
    for r in sorted(o,reverse=True):print(*r)
