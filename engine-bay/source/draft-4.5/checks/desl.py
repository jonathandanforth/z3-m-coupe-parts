import sys;sys.path[:0]=['work/t2']
import pymeshlab as pm,trimesh,numpy as np,os
from sliver import st
from multiprocessing import Pool
D='project/w/d3/light/';O='work/desl/';os.makedirs(O,exist_ok=True)
def one(n):
    m=trimesh.load(D+n+'.stl');s0=st(m);best=(s0[0],None);w0=m.is_watertight;log=[]
    for th in(40,20,12):
        S=pm.MeshSet(verbose=False);S.add_mesh(pm.Mesh(m.vertices,m.faces))
        try:
            S.meshing_merge_close_vertices(threshold=pm.PureValue(.004))
            for _ in range(3):
                S.meshing_remove_t_vertices(method='Edge Flip',threshold=th,repeat=True)
                S.meshing_edge_flip_by_planar_optimization(pthreshold=.6,planartype='area/max side',iterations=4)
            S.meshing_remove_t_vertices(method='Edge Flip',threshold=th,repeat=True)
        except Exception as e:log.append(str(e)[:80]);continue
        q=S.current_mesh();t=trimesh.Trimesh(q.vertex_matrix(),q.face_matrix(),process=False);t.merge_vertices();t.update_faces(t.nondegenerate_faces())
        s=st(t)
        if abs(t.volume-m.volume)>abs(m.volume)*.002+1 or np.abs(t.bounds-m.bounds).max()>.05:log.append(('vol',t.volume-m.volume));continue
        if s[0]<best[0]*.98:best=(s[0],t)
    if best[1] is not None:best[1].export(O+n+'.stl')
    return n,s0[0].round(),float(best[0]),len(m.faces),0 if best[1] is None else len(best[1].faces),log
if __name__=='__main__':
    ns=sys.argv[1:] or [r[4] for r in __import__('json').load(open('work/sl.json'))]
    with Pool(4) as p:
        for r in p.imap_unordered(one,ns):print(r,flush=True)
