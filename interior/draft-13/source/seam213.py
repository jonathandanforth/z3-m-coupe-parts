import sys; sys.path.insert(0,'work/w/build')
import trimesh,numpy as np; from surfmesh import fmesh; from build123d import *
O='work/w/c13/out/'
def loops(m):
    e=np.sort(m.edges,axis=1); u,i,c=np.unique(e,axis=0,return_index=True,return_counts=True); E=m.edges[i[c==1]]; nx={}
    for a,b in E: nx.setdefault(b,[]).append(a)      # walk against the neighbour's direction
    L=[]
    while nx:
        s=next(iter(nx)); p=[s]; c_=s
        while c_ in nx:
            n=nx[c_].pop(); 
            if not nx[c_]: del nx[c_]
            if n==s: break
            p.append(n); c_=n
        L.append(p)
    return L
if sys.argv[1]=='shell':
    S=import_step(O+'console_shell.step').solids()[0]
    for t,a in((.06,.25),(.05,.22)):
        m=fmesh(S,t,a); m.merge_vertices(); m.update_faces(m.nondegenerate_faces(height=1e-7)); m.remove_unreferenced_vertices(); L=loops(m)
        for p in L: q=m.vertices[p]; print(t,len(p),q.min(0).round(2),q.max(0).round(2))
        F=[m.faces]
        for p in L:
            q=m.vertices[p]; c=q.mean(0); w=np.linalg.svd(q-c)[2]; P=(q-c)@w[:2].T; print('  flat to',round(float(abs((q-c)@w[2]).max()),3)); from shapely.geometry import Polygon; pg=Polygon(P); V,G=trimesh.creation.triangulate_polygon(pg,engine='earcut') if pg.is_valid else (None,[])
            if V is None: continue
            idx=[p[int(np.argmin(np.linalg.norm(P-v,axis=1)))] for v in V]; G=np.array(idx)[G]
            ar=0.5*sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P))); g=G[0]; k=[p.index(x) for x in g]; A=P[k]; s=np.cross(A[1]-A[0],A[2]-A[0]); F.append(G if s*ar>0 else G[:,::-1])
        r=trimesh.Trimesh(m.vertices,np.vstack(F),process=False); r.export('t_shell.stl'); w=trimesh.load('t_shell.stl'); print(t,r.is_watertight,w.is_watertight,round(w.volume),round(S.volume))
        if w.is_watertight and abs(w.volume-S.volume)<.004*S.volume: w.export(O+'console_shell.stl'); print('SAVED'); break
else:
    n='bracket_passenger'; s=import_step(O+n+'.step').solids()[0]; m=fmesh(s,.06,.25); m.merge_vertices(); e=m.edges_sorted; u,c=np.unique(e,axis=0,return_counts=True); P=m.vertices[np.unique(u[c==4])]; print(len(P),P.min(0).round(2),P.max(0).round(2))
    for R in(.25,.4):
        r=s
        for p in P: r=max((r+Pos(*map(float,p))*Sphere(R)).solids(),key=lambda q:q.volume)
        m=fmesh(r,.06,.25); m.merge_vertices(); m.update_faces(m.nondegenerate_faces(height=1e-7)); m.remove_unreferenced_vertices(); m.export('t_b.stl'); w=trimesh.load('t_b.stl').is_watertight; print(R,r.is_valid,round(r.volume-s.volume,2),m.is_watertight,w)
        if r.is_valid and w: export_step(r,O+n+'.step'); m.export(O+n+'.stl'); print('SAVED'); break
