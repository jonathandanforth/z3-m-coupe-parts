"""Closed meshes: every solid of a STEP/BREP meshed on its own, tolerance tried until it closes."""
from wcad import *
import trimesh,glob
SRC=lambda n:next((f for f in [f'{d}/{n}.step' for d in('sw6','cb6','c6','h6','v6','g6')]+([f'f6_{n}.brep'] if n in('driver_cover','passenger_cover') else [])+[f'w6/dash_{n}.brep'] if os.path.exists(f)),None)
SW=np.array([0,26,-4.])
def one(s):
    best=None
    for d,a in((.05,.2),(.03,.25),(.08,.3),(.02,.15),(.12,.35),(.04,.12),(.2,.4)):
        q=mesh(s,'work/seal.stl',d,a); q.update_faces(q.nondegenerate_faces()); q.fill_holes()
        for dg in(4,3,2):
            z=q.copy(); z.merge_vertices(digits_vertex=dg); z.update_faces(z.nondegenerate_faces()); z.update_faces(z.unique_faces()); z.remove_unreferenced_vertices(); z.fill_holes()
            if z.is_watertight: return z,True
            e=np.unique(z.edges_sorted,axis=0,return_counts=True)[1]; k=(e!=2).sum()
            if best is None or k<best[0]: best=(k,z)
    return best[1],best[0]
if __name__=='__main__':
    for n in sys.argv[1:]:
        f=SRC(n); s=rd(f); L=smap(s,TopAbs_SOLID); M=[one(x) for x in L]; m=trimesh.util.concatenate([a for a,_ in M]); old=f'n6/{n}.stl'; 
        if f.startswith(('sw6','h6')) and os.path.exists(old):
            o=trimesh.load(old); 
            if abs((o.bounds-m.bounds-SW)).max()<1: m.apply_translation(SW)
        bad=[k for _,k in M if k is not True]; print(n,f,len(L),'open' if bad else 'closed',bad,(m.bounds-trimesh.load(old).bounds).round(1).tolist() if os.path.exists(old) else '',flush=True); m.export(f'n6/{n}.stl' )
