import sys;sys.path.insert(0,'work')
from esec import *
O=np.array([-123.99235559,-197.93221262,663.92246533])
R=np.array([F,LE,UE]);fig,a=plt.subplots(figsize=(17,11))
for i,v in enumerate([40,46,52,58,64,70,74,78,82,86,90,94,98]):
    s=trimesh.intersections.mesh_plane(S,F,O+F*v);c=plt.cm.turbo(i/12)
    for j,q in enumerate(s):
        p=(q-O)@R.T;a.plot(p[:,1],p[:,2],c=c,lw=1.8)
    a.plot([],[],c=c,label=f't={v}',lw=4)
a.set_xlim(-90,100);a.set_ylim(20,110);a.set_aspect('equal');a.legend();a.minorticks_on();a.set_xticks(range(-90,101,10));a.set_yticks(range(20,111,10));a.grid(alpha=.5);a.grid(which='minor',alpha=.2);plt.tight_layout();plt.savefig('work/web/sec_t.png',dpi=75)
for f in('timing-cover-bolts',):
    m=trimesh.load(f'project/w/d3/stl/{f}.stl')
    for b in m.split():p=(b.vertices-O)@R.T;w,V=np.linalg.eigh(np.cov(b.triangles_center.T,aweights=b.area_faces));print(p.mean(0).round(1),p.min(0).round(1),p.max(0).round(1),b.principal_inertia_vectors@R.T)
