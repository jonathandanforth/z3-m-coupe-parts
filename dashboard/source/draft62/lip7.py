exec(open('pad61.py').read()); import manifold3d as mf,shapely
from turn import F as WF
p=np.load('work/lid_in.npz')['p']; L=shapely.Polygon(p).buffer(.65).exterior; n=int(L.length/2.5); Q=np.array([L.interpolate(i/n,normalized=True).coords[0] for i in range(n)])
z=lambda q:S1(np.atleast_2d(q)); h=.75
gx=(z(Q+[h,0])-z(Q-[h,0]))/(2*h); gy=(z(Q+[0,h])-z(Q-[0,h]))/(2*h); N=np.c_[-gx,-gy,np.ones(n)]; N/=np.linalg.norm(N,axis=1)[:,None]
P=np.c_[Q,z(Q)]; T=np.roll(P,-1,0)-np.roll(P,1,0); T/=np.linalg.norm(T,axis=1)[:,None]; W=np.cross(N,T); W/=np.linalg.norm(W,axis=1)[:,None]
from scipy.ndimage import gaussian_filter1d as g1
W=g1(W,2,axis=0,mode='wrap'); W/=np.linalg.norm(W,axis=1)[:,None]
sec=[(-4.5,-3.4),(4.5,-3.4),(4.5,-5.2),(-4.5,-5.2)]
V=np.stack([P+a*W+b*N for a,b in sec],1); V=WF(V.reshape(-1,3)); m4=np.arange(4*n).reshape(n,4); f=[]
for i in range(n):
    j=(i+1)%n
    for k in range(4): a,b,c,d=m4[i,k],m4[i,(k+1)%4],m4[j,(k+1)%4],m4[j,k]; f+=[(a,b,c),(a,c,d)]
r=trimesh.Trimesh(V,f,process=False); r.invert() if r.volume<0 else 0
M=lambda m:(m.merge_vertices(digits_vertex=4),mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32))))[1]
ring=M(r); fr=M(trimesh.load('n7/airbag_lid_frame.stl')); cv=M(trimesh.load('n7/passenger_cover.stl')); ld=M(trimesh.load('n7/airbag_lid.stl')); print(ring.status(),'ring',ring.volume()/1e3)
o=(fr+ring)-cv-ld; q=sorted(o.decompose(),key=lambda x:-x.volume()); print('pieces',[round(x.volume()/1e3,2) for x in q[:5]]); q=q[0].to_mesh(); m=trimesh.Trimesh(q.vert_properties[:,:3],q.tri_verts,process=False); print(m.is_watertight,m.volume/1e3); m.export('n7/airbag_lid_frame.stl')
