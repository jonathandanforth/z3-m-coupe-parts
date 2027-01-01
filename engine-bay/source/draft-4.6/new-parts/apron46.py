"""4.6: inner fender sheets without facets. Seen from above, every spot gets the weighted mean of the tangent planes around it; planes turned by more
than about 14 degrees count little, so creases stay. Only heights change (at most 1.4 mm), holes and edges keep their outline."""
import trimesh,numpy as np,sys
sys.path[:0]=['project/w/cad3/sheets','work']
from sdfkit import man,unman,decimate
from scipy.interpolate import RegularGridInterpolator as RG
from scipy.ndimage import gaussian_filter as GF
S='project/w/d3_451/';O='project/w/s2/t46/old46/';s=1.5
def field(a):
    xs=np.arange(a.bounds[0][0]+.2,a.bounds[1][0],s);ys=np.arange(a.bounds[0][1]+.2,a.bounds[1][1],s);X,Y=np.meshgrid(xs,ys);o=np.c_[X.ravel(),Y.ravel(),np.full(X.size,1000.)]
    l,r,t=a.ray.intersects_location(o,np.tile([0,0,-1.],(len(o),1)));z=np.full(X.size,np.nan);k=np.lexsort((l[:,2],r));z[r[k]]=l[k,2];tt=np.full(X.size,-1);tt[r[k]]=t[k];N=np.zeros((X.size,3));g=tt>=0;N[g]=a.face_normals[tt[g]];sh=X.shape
    Z0=z.reshape(sh);N=N.reshape(*sh,3);ok=np.isfinite(Z0)&(N[...,2]>.45);Z=np.where(ok,Z0,0);nz=np.where(ok,N[...,2],1);P=np.where(ok,-N[...,0]/nz,0);Q=np.where(ok,-N[...,1]/nz,0)
    R=8;off=[(i,j) for i in range(-R,R+1) for j in range(-R,R+1) if i*i+j*j<=R*R]
    for it in range(4):
        P0,Q0=(P,Q) if it==0 else (P,Q);nn=np.stack([-P0,-Q0,np.ones_like(P0)],-1);nn/=np.linalg.norm(nn,axis=-1,keepdims=True);W=np.zeros(sh);A=np.zeros((3,*sh))
        for i,j in off:
            a0=slice(max(i,0),sh[0]+min(i,0));b0=slice(max(-i,0),sh[0]+min(-i,0));a1=slice(max(j,0),sh[1]+min(j,0));b1=slice(max(-j,0),sh[1]+min(-j,0))
            c=1-(nn[a0,a1]*nn[b0,b1]).sum(-1);dz=Z[a0,a1]-Z[b0,b1]-(P[b0,b1]*j+Q[b0,b1]*i)*s;w=np.exp(-(i*i+j*j)/(2*4.2**2))*np.exp(-c/(2*.012))*np.exp(-dz**2/(2*2.5**2))*ok[a0,a1]*ok[b0,b1]
            W[b0,b1]+=w;A[0][b0,b1]+=w*(Z[a0,a1]-(P[a0,a1]*j+Q[a0,a1]*i)*s);A[1][b0,b1]+=w*P[a0,a1];A[2][b0,b1]+=w*Q[a0,a1]
        W=np.maximum(W,1e-9);Z=np.where(ok,A[0]/W,0);P=np.where(ok,A[1]/W,0);Q=np.where(ok,A[2]/W,0)
    sl=np.clip((nz-.52)/.2,0,1);D=np.where(ok,np.clip(Z-np.nan_to_num(Z0),-1.4,1.4),0)*GF(sl,1.5);w=GF(ok.astype(float),1.);D=GF(D,1.)/np.maximum(w,.3);return xs,ys,D,Z0
def walls(b):
    """steep walls of the tower: waves and facets faired (Taubin), creases and holes held"""
    import scipy.sparse as sp
    from scipy.spatial import cKDTree
    b.fix_normals();V=np.asarray(b.vertices).copy();e=b.face_adjacency_edges[b.face_adjacency_angles>np.radians(24)];h=np.unique(e);N=np.abs(b.vertex_normals[:,2]);d,_=cKDTree(V[h]).query(V)
    m=np.clip((d-3)/7,0,1)*np.clip((.80-N)/.12,0,1);E=b.edges_unique;n=len(V);A=sp.coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),(n,n)).tocsr();L=sp.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A;V0=V.copy();m=m[:,None]
    for i in range(60):V=V+.55*m*(L@V-V);V=V-.57*m*(L@V-V)
    k=np.linalg.norm(V-V0,axis=1);print('walls moved',np.percentile(k[m[:,0]>.5],[50,95,100]).round(2),(m>.5).sum());V=V0+(V-V0)*np.clip(1.5/np.maximum(k,1e-9),0,1)[:,None];b.vertices=V
if __name__=='__main__':
    for n in ('front-apron','front-apron-right'):
        a=trimesh.load(S+f'light/{n}.stl');xs,ys,D,Z0=field(a);print(n,'heights changed',np.percentile(abs(D[np.isfinite(Z0)]),[50,95,100]).round(2))
        v,f=trimesh.remesh.subdivide_to_size(a.vertices,a.faces,7,max_iter=12);b=trimesh.Trimesh(v,f);b.merge_vertices(digits_vertex=5)
        g=RG((ys,xs),D,bounds_error=False,fill_value=None);g0=RG((ys,xs),np.where(np.isfinite(Z0),Z0,-999),method='nearest',bounds_error=False,fill_value=-999.);V=np.asarray(b.vertices).copy();q=np.c_[np.clip(V[:,1],ys[0],ys[-1]),np.clip(V[:,0],xs[0],xs[-1])];top=np.nanmax(np.stack([RG((ys,xs),np.nan_to_num(Z0,nan=-999.),method='nearest',bounds_error=False,fill_value=-999.)(q+[dy,dx]) for dx in(-1.5,0,1.5) for dy in(-1.5,0,1.5)]),0)
        near=np.clip((5-(top-V[:,2]))/2,0,1);V[:,2]+=g(q)*near;b.vertices=V;walls(b);k=man(b);print(k.status(),k.num_tri(),len(k.decompose()))
        l=unman(k);
        for w_,c in(('light',44000),('stl',14500)):
            t=decimate(l,c);k=man(t);unman(k).export(O+f'{w_}/{n}.stl');t=trimesh.load(O+f'{w_}/{n}.stl');print(w_,t.is_watertight,len(t.faces),t.bounds.round(1).tolist())
