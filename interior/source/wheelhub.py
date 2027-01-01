"""Leather-covered middle of the steering wheel (around the airbag cover, two short side spokes, wide lower spoke), blended as a distance field: soft edges everywhere, no creases."""
from base import *
import shapely, trimesh, pyvista as pv
smin=lambda a,b,k:np.minimum(a,b)-np.maximum(k-np.abs(a-b),0)**2/(4*k); smax=lambda a,b,k:-smin(-a,-b,k)
def d2(g,X,Y): p=shapely.points(X,Y); return np.where(shapely.contains(g,p),-1,1)*shapely.distance(g.boundary,p)
def hub(full,pad,pk,zt,zb,R0,r0,rests,h=1.1,n=6400):
    x=np.arange(-181,181,h); y=np.arange(-182,74,h); z=np.arange(-49,17,h); X2,Y2=np.meshgrid(x,y,indexing='ij'); r=np.hypot(X2,Y2); rc=np.minimum(r,175)
    a=d2(full,X2,Y2); a=np.maximum(a,r-(R0+2)); T=zt(rc); Bz=zb(rc); Z=z[None,None,:]
    f=smax(smax(a[...,None],(Z-T[...,None])*.97,10.),(Bz[...,None]-Z)*.8,9.)
    f=np.maximum(f,-(np.sqrt((r[...,None]-R0)**2+Z**2)-r0-.35))
    for s in rests:
        v,t=s.tessellate(.2,.2); g=pv.ImageData(dimensions=f.shape,spacing=(h,)*3,origin=(x[0],y[0],z[0])); m=trimesh.Trimesh([tuple(p) for p in v],t); m.merge_vertices(); b=m.bounds; i=[np.where((q>=b[0][k]-3)&(q<=b[1][k]+3))[0] for k,q in enumerate((x,y,z))]; sub=np.ix_(*i); G=np.stack(np.meshgrid(x[i[0]],y[i[1]],z[i[2]],indexing='ij'),-1).reshape(-1,3)
        d=np.asarray(pv.PolyData(G).compute_implicit_distance(pv.wrap(m))['implicit_distance']); 
        if np.median(d[np.linalg.norm(G-G[0],axis=1)<2])<0: d=-d
        f[sub]=np.maximum(f[sub],-(d.reshape([len(q) for q in i])-.35))
    f=np.maximum(f,-np.maximum(d2(pad,X2,Y2)[...,None],-8-Z)); f=np.maximum(f,-np.maximum(d2(pk,X2,Y2)[...,None],2.5-Z))
    from scipy.ndimage import gaussian_filter; f=gaussian_filter(np.clip(f,-6,6),.75)
    g=pv.ImageData(dimensions=f.shape,spacing=(h,)*3,origin=(x[0],y[0],z[0])); g['d']=f.ravel(order='F'); c=g.contour([0.],scalars='d',method='flying_edges').triangulate(); m=trimesh.Trimesh(c.points,c.faces.reshape(-1,4)[:,1:],process=True); P=[q for q in m.split(only_watertight=False)]; m=max(P,key=lambda q:len(q.faces)); print('hub field',len(m.faces),m.is_watertight,round(m.volume/1e3),[len(q.faces) for q in P][:8])
    m.apply_scale(1.) if m.volume>0 else m.invert(); import manifold3d as mf; M_=mf.Manifold(mf.Mesh(m.vertices.astype(np.float32),m.faces.astype(np.uint32))); print('status',M_.status()); tol=.03
    while True:
        S_=M_.simplify(tol); k=S_.num_tri()
        if k<=n or tol>.3: break
        tol*=1.25
    print('simplified',k,round(tol,3)); u=S_.to_mesh(); q=trimesh.Trimesh(u.vert_properties[:,:3],u.tri_verts,process=True)
    p=pv.wrap(m).decimate(1-n/len(m.faces)) if 0 else None; 0
    d_=pv.wrap(m).smooth_taubin(n_iter=12,pass_band=.1).decimate(1-n/len(m.faces)); q1=trimesh.Trimesh(d_.points,d_.faces.reshape(-1,4)[:,1:],process=True); print('decimated',len(q1.faces),q1.is_watertight,round(q1.volume/1e3)); q=q1 if q1.is_watertight else q; print('hub mesh',len(q.faces),q.is_watertight,round(q.volume/1e3)); e=q.edges_unique_length; print('shortest edge',e.min().round(4),(e<.02).sum())
    V=[Vector(*map(float,t)) for t in q.vertices]; s=Solid(Shell([Face(Wire.make_polygon([V[a],V[b],V[c]],close=True)) for a,b,c in q.faces])); return s,q
