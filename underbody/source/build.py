import sys,json,time,os,importlib
from concurrent.futures import ProcessPoolExecutor
from lib import *
for m in('wheels','brakes','chassis','kw','susp','drive','drive2','body','lines','small','steel','trans','fuel2','hardw','line'):
    if os.path.exists(m+'.py'): importlib.import_module(m)
import trimesh
from OCP.BRepTools import BRepTools
def tri(s,t,a):
    BRepTools.Clean_s(s.wrapped); v,f=s.tessellate(t,a); m=trimesh.Trimesh([p.toTuple() for p in v],f); m.merge_vertices(digits_vertex=4); m.update_faces(m.nondegenerate_faces()); return unfold(m)
def unfold(m):
    """drop pairs of triangles folded flat onto each other, which leave an edge shared by four faces"""
    if m.is_watertight: return m
    f=np.sort(m.faces,axis=1); _,i,n=np.unique(f,axis=0,return_inverse=True,return_counts=True); k=n[i.ravel()]!=2
    if not k.all(): m.update_faces(k); m.remove_unreferenced_vertices()
    return m
def even(m):
    e=np.sort(m.edges,axis=1); return bool((np.unique(e,axis=0,return_counts=True)[1]%2==0).all())
def mesh(s,limit=19500):
    """fine mesh, thinned to the limit where flat; plain coarser mesh if that cannot be done"""
    import manifold3d as m3
    for t,a in((.25,.12),(.12,.15),(.2,.25),(.3,.3),(.1,.1),(.07,.12),(.15,.1),(.08,.2),(.3,.15),(.05,.1)):
        m=tri(s,t,a)
        if m.is_watertight and len(m.faces)<limit: return m
        if not m.is_watertight and not even(m): continue
        q=m3.Manifold(m3.Mesh(m.vertices.astype('f4'),m.faces.astype('u4')))
        if q.status()!=m3.Error.NoError: continue
        for e in(.02,.04,.06,.09,.13,.18,.25,.35):
            z=q.simplify(e).to_mesh(); 
            if len(z.tri_verts)<limit:
                m=trimesh.Trimesh(z.vert_properties[:,:3],z.tri_verts,process=False)
                if m.is_watertight: print('thinned',t,e,flush=True); return m
    for t,a in((.4,.22),(.5,.3),(.8,.45),(1.2,.7),(1.2,1.)):
        m=tri(s,t,a)
        if len(m.faces)<limit and m.is_watertight: break
    return m
def one(n):
    t=time.time()
    try:
        s=PARTS[n]['fn'](); s=s.val() if isinstance(s,W) else s; S=s.Solids(); s=S[0] if len(S)==1 else s
        BRepTools.Clean_s(s.wrapped); E=NSET.get(n,1); note='' if len(S)==E else f' !! {len(S)} solids '+str([round(x.Volume()) for x in S])
        m=mesh(s)
        m.export(f'out/{n}.stl'); s.exportBrep(f'out/{n}.brep')
        m2=trimesh.load(f'out/{n}.stl')
        return n,dict(ok=bool(s.isValid() and m2.is_watertight and len(S)==E),tri=len(m2.faces),vol=round(m2.volume/1e3,1),b=m2.bounds.round().astype(int).tolist()),f'{n:28s} valid={s.isValid()} tight={m2.is_watertight} tri={len(m2.faces)} vol={m2.volume/1e3:.0f}cm3 {m2.bounds.round().astype(int).tolist()} {time.time()-t:.0f}s{note}'
    except Exception as e:
        import traceback; return n,None,f'{n} FAILED {traceback.format_exc()[-500:]}'
if __name__=='__main__':
    names=[n for n in PARTS if not sys.argv[1:] or any(a in n for a in sys.argv[1:])]
    R=json.load(open('out/r.json')) if os.path.exists('out/r.json') else {}
    with ProcessPoolExecutor(4) as ex:
        for n,r,l in ex.map(one,names): print(l,flush=True); R[n]=r
    json.dump(R,open('out/r.json','w'))
