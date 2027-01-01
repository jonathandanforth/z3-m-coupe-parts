"""take small folds out of a finished mesh: only points of facets that cut each other move, a little, toward their neighbors"""
import sys;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','work']
import trimesh,numpy as np,pymeshlab as ml,scipy.sparse as sp,time
from dec63 import re,sep
def bad(v,f):
    q=ml.MeshSet(verbose=False);q.add_mesh(ml.Mesh(v,f));q.compute_selection_by_self_intersections_per_face();return q.current_mesh().face_selection_array()
def untangle(t,it=40,lim=.6,say=''):
    v0=np.asarray(t.vertices,float);f=np.asarray(t.faces);v=v0.copy();e=t.edges_unique;n=len(v);best=None
    W=sp.coo_matrix((np.ones(2*len(e)),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(n,n)).tocsr()
    fl=[];p=np.zeros(n)
    for k in range(it):
        b=bad(v,f);fl.append(int(b.sum()))
        if best is None or b.sum()<best[0]:best=(int(b.sum()),v.copy())
        if not b.any():break
        m=np.zeros(n,bool);m[f[b].ravel()]=True;p[m]+=1
        if k%4==3:m|=(W@m.astype(float))>0
        L=np.linalg.norm(v[e[:,0]]-v[e[:,1]],axis=1);w=1/np.maximum(L,.05);Wl=sp.coo_matrix((np.r_[w,w],(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(n,n)).tocsr()
        a=(Wl@v)/np.asarray(Wl.sum(1)).ravel()[:,None];v[m]+=.5*(a-v)[m];d=v-v0;l=np.linalg.norm(d,axis=1);g=lim*(1+k//15);d*=np.minimum(1,g/np.maximum(l,1e-9))[:,None];v=v0+d
    d=np.linalg.norm(best[1]-v0,axis=1);print(say,'facets that cut each other',fl[0],'->',best[0],'| points moved',int((d>1e-6).sum()),'most',round(d.max(),2),flush=True)
    return trimesh.Trimesh(best[1],f,process=False)
LIM=.25
def go(a):
    d,n=a;p='work/n463/%s/%s.stl'%(d,n);t=trimesh.load(p);r=untangle(t,lim=LIM,say=d+' '+n);q=re(r)
    if not q.is_watertight:q=re(sep(r))
    ok=q.is_watertight and len(q.faces)==len(t.faces) and abs(q.volume/t.volume-1)<.003
    if ok:q.export(p)
    return d,n,ok,round(q.volume/t.volume,6)
if __name__=='__main__':
    from multiprocessing import Pool
    A=[(d,n) for n in sys.argv[1:] for d in('stl','light')]
    with Pool(4) as P:
        for r in P.imap_unordered(go,A):print(r,flush=True)
