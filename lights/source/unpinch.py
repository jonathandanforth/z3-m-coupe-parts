"""where a solid touches itself at a point or edge, the saved file can't tell the two sides apart: pull them 0.001 mm apart"""
from lib import *
def unpinch(k,R=None):
    m=k.to_mesh(); V=np.asarray(m.vert_properties,float)[:,:3].copy(); F=np.asarray(m.tri_verts)
    for it in range(12):
        t=trimesh.Trimesh(V,F,process=False); q=np.round(V,3); _,inv,c=np.unique(q,axis=0,return_inverse=True,return_counts=True); inv=inv.ravel(); s=np.where(c[inv]>1)[0]
        if not len(s): break
        n=np.zeros_like(V); fn=t.face_normals*t.area_faces[:,None]
        for j in range(3): np.add.at(n,F[:,j],fn)
        n/=np.linalg.norm(n,axis=1)[:,None]+1e-12; V[s]-=n[s]*.0015*(1+.37*it*np.random.default_rng(it).random(len(s))[:,None])
    return trimesh.Trimesh(V,F,process=False),len(s)
if __name__=='__main__':
    import shutil,handout2 as H
    p='out/headlight_cover_roof.stl'
    for e in (.003,.005,.008):
        k=M(trimesh.load(p)).simplify(e); t,n=unpinch(k); t.export('work/w/q.stl'); r=trimesh.load('work/w/q.stl'); print(e,n,r.is_watertight,len(r.faces),r.volume/k.volume(),len(r.split(only_watertight=False)))
        if r.is_watertight: shutil.copy('work/w/q.stl',p); print(H.one('headlight_cover_roof')); break
