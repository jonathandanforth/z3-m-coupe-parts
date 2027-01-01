"""Edges where two corners of a body touch along one line (four triangles on one edge) become two edges a hair apart, so the mesh counts as closed."""
import numpy as np,trimesh
def unpinch(m,d=.004):
    V=[tuple(v) for v in m.vertices]; F=[tuple(f) for f in m.faces]; E={}
    for i,f in enumerate(F):
        for k in range(3): E.setdefault(tuple(sorted((f[k],f[(k+1)%3]))),[]).append(i)
    bad=[(e,q) for e,q in E.items() if len(q)==4]; drop=set(); new=[]
    for (a,b),q in bad:
        if any(i in drop for i in q): return m
        A,B=np.array(V[a]),np.array(V[b]); u=(B-A)/np.linalg.norm(B-A); x=np.cross(u,[.3,.5,.81]); x/=np.linalg.norm(x); y=np.cross(u,x); L=[]
        for i in q:
            c=[v for v in F[i] if v not in(a,b)][0]; w=np.array(V[c])-A; k=F[i].index(a); fwd=F[i][(k+1)%3]==b; L.append((np.arctan2(w@y,w@x),i,c,fwd))
        L.sort(); best=None
        for s in(0,1):                     # two neighbours with opposite direction that hold material between them
            P=[(L[s],L[(s+1)%4]),(L[(s+2)%4],L[(s+3)%4])]
            if all(p[0][3]!=p[1][3] for p in P):
                p=P[0][0]; n=m.face_normals[p[1]]; t=np.cross(u,np.array([0]*3)+(np.cos(p[0])*x+np.sin(p[0])*y)); mat=(n@t)<0
                if mat: best=P
        if best is None: return m
        for p in best:
            am=(p[0][0]+((p[1][0]-p[0][0])%(2*np.pi))/2); mid=(A+B)/2+d*(np.cos(am)*x+np.sin(am)*y); V.append(tuple(mid)); k=len(V)-1
            for _,i,c,fwd in p: drop.add(i); new+=[(a,k,c),(k,b,c)] if fwd else [(b,k,c),(k,a,c)]
    return trimesh.Trimesh(np.array(V),np.array([f for i,f in enumerate(F) if i not in drop]+new),process=False)
if __name__=='__main__':
    import sys
    for n in sys.argv[1:]:
        p=f'work/w/out/{n}.stl'; m=trimesh.load(p); q=unpinch(m); q.export(p); q=trimesh.load(p); print(n,q.is_watertight,q.is_volume,round(q.volume,1),round(m.volume,1))
