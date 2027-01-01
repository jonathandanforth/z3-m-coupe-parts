"""take out sliver triangles by flipping their long edge; the surface moves by less than the sliver is thin"""
import sys;sys.path[:0]=['work/t2']
import trimesh,numpy as np,os,heapq
from sliver import st
from multiprocessing import Pool
D='project/w/d3/light/';O='work/desl/';os.makedirs(O,exist_ok=True)
def fix(m,hmax=.25,rounds=6):
    V=np.asarray(m.vertices);F=np.asarray(m.faces).copy();E={}
    for i,(a,b,c) in enumerate(F):
        for u,v in((a,b),(b,c),(c,a)):E.setdefault((u,v),[]).append(i)
    if any(len(x)>1 for x in E.values()):
        E={k:x for k,x in E.items()}
    def geo(t):
        P=V[t];e=[np.linalg.norm(P[(i+1)%3]-P[i]) for i in range(3)];k=int(np.argmax(e));ar=np.linalg.norm(np.cross(P[1]-P[0],P[2]-P[0]));return k,e[k],ar/max(e[k],1e-12)
    n=0
    for r in range(rounds):
        T=V[F];l=np.stack([np.linalg.norm(T[:,i]-T[:,(i+1)%3],axis=1) for i in range(3)],1).max(1);A=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1);h=A/np.maximum(l,1e-12)
        idx=[i for i in np.argsort(h) if h[i]<hmax and l[i]>1.2];ch=0
        for i in idx:
            t=F[i];k,L,hh=geo(t)
            if hh>=hmax:continue
            a,b,c=t[k],t[(k+1)%3],t[(k+2)%3];q=E.get((b,a),[])
            if len(q)!=1 or len(E.get((a,b),[]))!=1:continue
            j=q[0];d=[x for x in F[j] if x!=a and x!=b]
            if len(d)!=1 or j==i:continue
            d=d[0]
            if d==c or (c,d) in E or (d,c) in E:continue
            _,Lj,_=geo(F[j]);Pj=V[F[j]];hd=np.linalg.norm(np.cross(V[b]-V[a],V[d]-V[a]))/L
            t1=np.array((a,d,c));t2=np.array((d,b,c));m1=min(geo(t1)[2],geo(t2)[2])
            if hd<max(2.*hh,1e-6) and m1<=hh*1.0001:continue
            nj=np.cross(Pj[1]-Pj[0],Pj[2]-Pj[0]);nj/=max(np.linalg.norm(nj),1e-12);bad=False
            for tt in(t1,t2):
                x=np.cross(V[tt[1]]-V[tt[0]],V[tt[2]]-V[tt[0]]);g=np.linalg.norm(x)
                if g>1e-3*L and x@nj/g<.9:bad=True
            if bad or m1<=hh*1.0001 and hd>=2*hh and m1<1e-7:continue
            # new faces: i -> (a,d,c), j -> (d,b,c)
            for u,v in((a,b),(b,c),(c,a)):E[(u,v)].remove(i)
            for u,v in zip(F[j],np.roll(F[j],-1)):E[(u,v)].remove(j)
            F[i]=t1;F[j]=t2
            for f_,tt in((i,t1),(j,t2)):
                for u,v in zip(tt,np.roll(tt,-1)):E.setdefault((u,v),[]).append(f_)
            for kk in((a,b),(b,a)):
                if not E.get(kk):E.pop(kk,None)
            ch+=1
        n+=ch
        if ch<3:break
    return trimesh.Trimesh(V,F,process=False),n
def one(n):
    m=trimesh.load(D+n+'.stl');s0=st(m);t,k=fix(m);s=st(t);ok=t.is_watertight==m.is_watertight and abs(t.volume-m.volume)<abs(m.volume)*.004+2
    if ok and s[0]<s0[0]:t.export(O+n+'.stl')
    return n,'long bad edges mm %.0f -> %.0f'%(s0[0],s[0]),'slivers',s0[2],s[2],'flips',k,ok,round(t.volume-m.volume,1)
if __name__=='__main__':
    with Pool(4) as p:
        for r in p.imap_unordered(one,sys.argv[1:],1):print(*r,flush=True)
