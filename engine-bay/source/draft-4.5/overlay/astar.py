"""free way for a hose between two points: voxel search in car coordinates round everything else"""
import sys;sys.path[:0]=['work','project/w/cad3/sheets']
import numpy as np,trimesh,glob,os,heapq
from scipy.ndimage import distance_transform_edt as edt
def field(lo,hi,h=5.,skip=()):
    lo=np.array(lo,float);hi=np.array(hi,float);n=((hi-lo)/h).astype(int)+1;occ=np.zeros(n,bool);rng=np.random.default_rng(1)
    fs={os.path.basename(f)[:-4]:f for f in glob.glob('project/w/d3/stl/*.stl')+glob.glob('work/n45/*.stl')}
    ms={k:f for k,f in fs.items() if k not in skip}
    ms.update({'mst_'+os.path.basename(f)[:-4]:f for f in glob.glob('project/w/mst/stl/*.stl') if any(w in f for w in('subframe','crossmember','rack','sway','undertray','x_brace','front_rail','steering')) })
    for k,f in ms.items():
        m=trimesh.load(f);o=np.array((0,0,10.)) if k.startswith('mst_') else 0
        if not hasattr(m,'area'):continue
        b=m.bounds+o
        if (b[0]>hi).any() or (b[1]<lo).any():continue
        p=np.vstack([trimesh.sample.sample_surface(m,int(min(900000,m.area/(h*h)*5+200)),seed=1)[0],m.vertices])+o;i=np.round((p-lo)/h).astype(int);g=((i>=0)&(i<n)).all(1);i=i[g];occ[i[:,0],i[:,1],i[:,2]]=True
    return lo,h,n,edt(~occ)*h
def way(F,a,b,r,r0=None,k=3.):
    lo,h,n,D=F;A=tuple(np.round((np.array(a)-lo)/h).astype(int));B=tuple(np.round((np.array(b)-lo)/h).astype(int));nb=[(i,j,l) for i in(-1,0,1) for j in(-1,0,1) for l in(-1,0,1) if (i,j,l)!=(0,0,0)]
    g={A:0.};par={};Q=[(0,A)];done=set();ends=lambda p:min(np.linalg.norm(np.subtract(p,A)),np.linalg.norm(np.subtract(p,B)))*h<(r0 or 0)
    while Q:
        f,p=heapq.heappop(Q)
        if p in done:continue
        done.add(p)
        if p==B:break
        for d in nb:
            q=(p[0]+d[0],p[1]+d[1],p[2]+d[2])
            if min(q)<0 or q[0]>=n[0] or q[1]>=n[1] or q[2]>=n[2] or q in done:continue
            c=D[q]
            if c<r and not ends(q):continue
            L=(d[0]**2+d[1]**2+d[2]**2)**.5*(1+k*max(0,(r+8-c)/8.)**2);G=g[p]+L
            if G<g.get(q,1e9):g[q]=G;par[q]=p;heapq.heappush(Q,(G+np.linalg.norm(np.subtract(q,B)),q))
    if B not in par:return None,max(done,key=lambda p:-np.linalg.norm(np.subtract(p,B)))*np.array(1)*h+lo
    P=[B]
    while P[-1]!=A:P.append(par[P[-1]])
    P=np.array(P[::-1])*h+lo;return P,[D[tuple(np.round((p-lo)/h).astype(int))] for p in P]
