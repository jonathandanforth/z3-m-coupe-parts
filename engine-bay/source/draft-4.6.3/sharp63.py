"""Sharpen the edges of a voxel surface. Only points that lie on a crease move: each goes to where the flat neighborhoods on both sides of the crease meet
(least squares over the facets around it, as in extended marching cubes). Smooth surfaces and fillets stay as they are."""
import numpy as np,trimesh
from scipy.spatial import cKDTree
def sharp(t,h=.9,ang=38.,lim=.75,rad=2.6,say=True):
    v=np.asarray(t.vertices,float);f=np.asarray(t.faces);a,b,c=v[f[:,0]],v[f[:,1]],v[f[:,2]]
    n=np.cross(b-a,c-a);A=np.linalg.norm(n,axis=1);n=n/np.maximum(A,1e-12)[:,None];A=A/2;C=(a+b+c)/3
    fa=t.face_adjacency;ok=(A[fa[:,0]]>.004*h*h)&(A[fa[:,1]]>.004*h*h);d=(n[fa[:,0]]*n[fa[:,1]]).sum(1);e=t.face_adjacency_edges[ok&(d<np.cos(np.radians(ang)))]
    cr=np.zeros(len(v),bool);cr[e.ravel()]=True                                     # points on a crease
    # facets that touch no crease point carry the true directions
    fl=~cr[f].any(1)&(A>.02*h*h);Cf,nf,Af=C[fl],n[fl],A[fl];T=cKDTree(Cf);I=np.flatnonzero(cr);out=v.copy();mv=[]
    K=48
    for s in range(0,len(I),40000):
        i=I[s:s+40000];x=v[i];D,J=T.query(x,k=K,distance_upper_bound=rad*h,workers=4);g=np.isfinite(D);J=np.where(g,J,0)
        w=np.where(g,np.exp(-(D/(1.3*h))**2)*Af[J],0.);N=nf[J];P=Cf[J]-x[:,None]
        # both sides count the same: weigh each facet by how alone its direction is
        S=np.einsum('ikc,ijc->ikj',N,N)>.85;den=np.einsum('ikj,ij->ik',S,w);w=w/np.maximum(den,1e-9)*g
        q=(N*P).sum(2);M=np.einsum('ik,ika,ikb->iab',w,N,N);r=np.einsum('ik,ik,ika->ia',w,q,N)
        L,U=np.linalg.eigh(M);z=np.einsum('iab,ia->ib',U,r);use=L>.12*L[:,2:3].clip(1e-9);y=np.where(use,z/np.maximum(L,1e-9),0.);dx=np.einsum('iab,ib->ia',U,y)
        good=(g.sum(1)>=6)&(use.sum(1)>=2);l=np.linalg.norm(dx,axis=1);dx*=np.minimum(1,lim*h/np.maximum(l,1e-9))[:,None];dx[~good]=0;out[i]+=dx;mv.append(np.linalg.norm(dx,axis=1))
    if say:mv=np.concatenate(mv) if mv else np.zeros(1);print('creases',len(I),'moved',np.percentile(mv,[50,90,99,100]).round(2),flush=True)
    return trimesh.Trimesh(out,f,process=False)
def fair(t,h=.9,lo=9.,hi=34.,it=6,lim=.3,say=True):
    """even out the ripple in fillets about one voxel wide; creases (over hi) and flat or gently curved faces stay fixed"""
    import scipy.sparse as sp
    v=np.asarray(t.vertices,float);f=np.asarray(t.faces);n=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);A=np.linalg.norm(n,axis=1);n/=np.maximum(A,1e-12)[:,None]
    fa=t.face_adjacency;d=(n[fa[:,0]]*n[fa[:,1]]).sum(1);ok=(A[fa]>.01*h*h).all(1);E=t.face_adjacency_edges
    cr=np.zeros(len(v),bool);cr[E[ok&(d<np.cos(np.radians(hi)))].ravel()]=True;m=np.zeros(len(v),bool);m[E[ok&(d<np.cos(np.radians(lo)))].ravel()]=True
    e=t.edges_unique;W=sp.coo_matrix((np.ones(2*len(e)),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(len(v),)*2).tocsr();W=sp.diags(1/np.maximum(np.asarray(W.sum(1)).ravel(),1))@W
    m=(W@m.astype(float)>.15)|m;m&=~cr;x=v.copy()
    for k in range(it):
        for s in(.5,-.52):x[m]+=s*((W@x)-x)[m]
    dx=x-v;l=np.linalg.norm(dx,axis=1);dx*=np.minimum(1,lim*h/np.maximum(l,1e-9))[:,None]
    if say:print('fair',int(m.sum()),'moved',np.percentile(l[m],[50,90,99,100]).round(3),flush=True)
    return trimesh.Trimesh(v+dx,f,process=False)
def crisp(t,h=.9):return fair(sharp(sharp(t,h,34.),h,34.,say=False),h)
