import sys,os;sys.path[:0]=['project/w/cad3/sheets','work','project/w/s3']
import numpy as np,trimesh,manifold3d as M
from multiprocessing import Pool
N='work/n466/stl/';D='project/w/d3/stl/';new=sorted(f[:-4] for f in os.listdir(N));old=[f[:-4] for f in sorted(os.listdir(D)) if f[:-4] not in new and f[:-4] not in('timing-cover','timing-cover-bolts')]
def g(f):
    t=trimesh.load(f);q=M.Mesh(np.asarray(t.vertices,'f4'),np.asarray(t.faces,'u4'));q.merge();k=M.Manifold(q)
    if k.status()==M.Error.NoError and k.volume()>0:return k
    k=M.Manifold()
    for b in t.split(only_watertight=False):
        q=M.Mesh(np.asarray(b.vertices,'f4'),np.asarray(b.faces,'u4'));q.merge();x=M.Manifold(q)
        if x.status()==M.Error.NoError and x.volume()>0:k=k+x
    return k
def bb(f):
    import struct
    d=np.fromfile(f,dtype=np.uint8)[84:].reshape(-1,50)[:,12:48].copy().view('<f4').reshape(-1,3);return d.min(0),d.max(0)
def job(a):
    n,f,o=a;k=g(N+n+'.stl');lo,hi=bb(N+n+'.stl');R=[]
    for m,p,(l,h) in o:
        if (l<hi+.1).all() and (h>lo-.1).all():
            x=k^g(p);v=x.volume()
            if v>3:b=x.bounding_box();R.append((round(v),m,np.round([(b[i]+b[i+3])/2 for i in range(3)]).astype(int).tolist()))
    return n,sorted(R,reverse=True)
if __name__=='__main__':
    P={m:(D+m+'.stl') for m in old};P.update({m:N+m+'.stl' for m in new});BB={m:bb(p) for m,p in P.items()};J=[]
    sel=sys.argv[1:] or new
    for i,n in enumerate(sel):J.append((n,N+n+'.stl',[(m,P[m],BB[m]) for m in P if m!=n and not(m in sel and sel.index(m)<i)]))
    with Pool(4) as p:
        for n,R in p.imap_unordered(job,J):print(n,R,flush=True)
