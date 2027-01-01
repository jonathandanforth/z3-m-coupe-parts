"""flat areas are triangulated again (constrained Delaunay, boundary points kept), so that no sliver draws a line on them.  replane.py part..."""
import sys;sys.path[:0]=['work/t2']
import numpy as np,trimesh,triangle,os,signal
from collections import deque
from sliver import st
from multiprocessing import Pool
D='project/w/d3/light/';O='work/repl/'
def inside(P,S):
    a,b=S[:,0],S[:,1];r=np.zeros(len(P),bool)
    for i in range(0,len(P),2000):
        p=P[i:i+2000,None];c=(a[None,:,1]>p[...,1])!=(b[None,:,1]>p[...,1]);dy=b[:,1]-a[:,1];dy=np.where(dy==0,1e-30,dy);x=a[None,:,0]+(p[...,1]-a[None,:,1])*(b[:,0]-a[:,0])/dy;r[i:i+2000]=((c&(p[...,0]<x)).sum(1)%2)==1
    return r
def fix(m,tol=.02,amax=60,minslv=1):
    m.merge_vertices();V=np.asarray(m.vertices);F=np.asarray(m.faces);N=m.face_normals;A=m.area_faces;T=V[F];l=np.stack([np.linalg.norm(T[:,i]-T[:,(i+1)%3],axis=1) for i in range(3)],1).max(1);h=2*A/np.maximum(l,1e-9);sl=h<.25
    nb=[[] for _ in F]
    for a,b in m.face_adjacency:nb[a].append(b);nb[b].append(a)
    ED={(min(a,b),max(a,b)) for a,b in m.edges_unique.tolist()};used=np.zeros(len(F),bool);keep=np.ones(len(F),bool);NV=list(V);NF=[];cnt=0
    for s in np.argsort(-np.where(sl,0,A)):
        if sl[s] or A[s]<2:break
        if used[s]:continue
        n=N[s];d=n@V[F[s,0]];R=[s];used[s]=True;q=deque([s])
        while q:
            i=q.popleft()
            for j in nb[i]:
                if used[j]:continue
                if np.abs(T[j]@n-d).max()<tol and (N[j]@n>.995 or (sl[j] and N[j]@n>-.2)):used[j]=True;R.append(j);q.append(j)
        if len(R)<4 or sl[R].sum()<minslv:continue
        R=np.array(R);e=np.concatenate([F[R][:,[0,1]],F[R][:,[1,2]],F[R][:,[2,0]]]);K={tuple(x) for x in e.tolist()}
        if len(K)!=len(e):continue
        B=np.array([x for x in K if (x[1],x[0]) not in K])
        u=np.unique(B);ix={v:i for i,v in enumerate(u)};x=np.cross(n,[1,0,0] if abs(n[0])<.8 else [0,1,0]);x/=np.linalg.norm(x);y=np.cross(n,x);P=np.c_[V[u]@x,V[u]@y];S=np.array([[ix[a],ix[b]] for a,b in B])
        # crossing test comes from the output: extra points on the boundary mean a crossing
        try:t=triangle.triangulate({'vertices':P,'segments':S},f'pYYq15a{amax}')
        except Exception:continue
        W=t['vertices'];G=t['triangles']
        if len(W)<len(P) or np.abs(W[:len(P)]-P).max()>1e-9:continue
        c=W[G].mean(1);G=G[inside(c,P[S])]
        if not len(G):continue
        q1=W[G[:,1]]-W[G[:,0]];q2=W[G[:,2]]-W[G[:,0]];ar=.5*(q1[:,0]*q2[:,1]-q1[:,1]*q2[:,0])
        if (ar<=0).any() or abs(ar.sum()-(A[R]*(N[R]@n)).sum())>max(.05,1e-4*ar.sum()):continue
        ge=np.concatenate([G[:,[0,1]],G[:,[1,2]],G[:,[2,0]]]);gk={tuple(z) for z in ge.tolist()};gb={z for z in gk if (z[1],z[0]) not in gk}
        if gb!={(int(a),int(b)) for a,b in S}:continue
        base=len(NV);mp=np.r_[u,np.arange(base,base+len(W)-len(P))]
        own={(min(a,b),max(a,b)) for a,b in K};nw={(min(a,b),max(a,b)) for a,b in mp[ge].tolist() if a<len(V) and b<len(V)}
        if (nw-own)&ED:continue
        ED-=own;ED|=nw
        NV+=[x*w[0]+y*w[1]+n*d for w in W[len(P):]];NF.append(mp[G]);keep[R]=False;cnt+=1
    if not cnt:return m,0
    return trimesh.Trimesh(np.array(NV),np.concatenate([F[keep]]+NF),process=False),cnt
def one(n):
    m=trimesh.load(D+n+'.stl');m.merge_vertices();s0=st(m);n0=len(m.faces)
    best=None
    for tol in(.02,.05,.1):
        try:t,k=fix(m.copy(),tol)
        except Exception as e:continue
        t.remove_unreferenced_vertices();s=st(t);ok=t.is_watertight and abs(t.volume-m.volume)<abs(m.volume)*.003+2
        if best is None or (ok,-s[0])>(best[2],-best[3][0]):best=(t,k,ok,s,tol)
    if best is None:return n,'err'
    t,k,ok,s,tol=best
    if ok and k and s[0]<s0[0]*.97:t.export(O+n+'.stl')
    return n,'%.0f -> %.0f'%(s0[0],s[0]),'tol',tol,'areas',k,'faces',n0,len(t.faces),ok,round(float(t.volume-m.volume),1)
if __name__=='__main__':
    os.makedirs(O,exist_ok=True)
    for f in os.listdir(O):os.remove(O+f)
    with Pool(4) as p:
        for r in p.imap_unordered(one,sys.argv[1:],1):print(*r,flush=True)
