import trimesh,numpy as np,manifold3d as m3,json
from shapely.geometry import Polygon
B='/mnt/project-files/m-coupe-master/body-update-2026-12-27/'; U='/mnt/project-files/underbody/stl/'
def mf(m): return m3.Manifold(m3.Mesh(m.vertices.astype('f4'),m.faces.astype('u4')))
def tm(q): r=q.to_mesh(); return trimesh.Trimesh(r.vert_properties[:,:3],r.tri_verts)
def both(m): b=m.copy(); b.vertices*=[-1,1,1]; b.invert(); return trimesh.util.concatenate([m,b])
ld=lambda p:trimesh.load(p)
box=lambda a,b:m3.Manifold.cube([b[i]-a[i] for i in range(3)]).translate(a)
parts=[]
for n in('side_panel','gill','sill','door'):
    q=mf(ld(B+n+'.stl')); print(n,q.status()); 
    if n=='sill': q=q-box([600,300,100],[900,437,300])
    q=q^box([0,-900,0],[1000,1300,1000]); parts.append(tm(q.simplify(.25)))
h=tm((mf(ld(B+'hood.stl'))).simplify(.3)); b=trimesh.util.concatenate([both(p) for p in parts]+[h]); 
bp=ld(B+'front_bumper.stl'); b=trimesh.util.concatenate([b,tm(mf(bp).simplify(.4))]); b.export('imp/car_body.stl'); print('body',len(b.faces),b.bounds.round())
for n,o in(('tyre_front','car_tires'),('wheel_front','car_rims')):
    m=ld(U+n+'.stl'); q=mf(m); print(n,q.status(),len(m.faces)); q=tm(q.simplify(.5)); both(q).export(f'imp/{o}.stl'); print(len(q.faces),q.bounds.round())
exec(open('front.py').read().split("rim=spl(")[0].replace("import sys; H=","import sys; H=1.0 if 1 else "))
ed=E-9*N; ed=ed[(ed[:,0]>646)&(ed[:,1]<410)]; P=Polygon(np.r_[ed,[[ed[-1,0],408],[646,408]]]).buffer(0); P=max(P.geoms,key=lambda g:g.area) if P.geom_type!='Polygon' else P
xs=np.arange(640,802,6.); zs=np.arange(166,414,4.); A,C=np.meshgrid(xs,zs); y=wy(C); n,m=A.shape; a=np.c_[A.ravel(),y.ravel(),C.ravel()]; V=np.r_[a,a+[0,3,0]]; Nn=n*m; r,c=np.meshgrid(np.arange(n-1),np.arange(m-1),indexing='ij'); r=r.ravel();c=c.ravel(); i=lambda r,c:r*m+c; q=[i(r,c),i(r,c+1),i(r+1,c+1),i(r+1,c)]; F=[np.c_[q[0],q[1],q[2]],np.c_[q[0],q[2],q[3]],np.c_[q[2],q[1],q[0]]+Nn,np.c_[q[3],q[2],q[0]]+Nn]; L=np.r_[i(0,np.arange(m)),i(np.arange(1,n),m-1),i(n-1,np.arange(m-2,-1,-1)),i(np.arange(n-2,0,-1),0)]; M=np.roll(L,-1); F+=[np.c_[M,L,L+Nn],np.c_[M,L+Nn,M+Nn]]
s=trimesh.Trimesh(V,np.concatenate(F)); s.invert() if s.volume<0 else None
c_=np.array(P.exterior.coords)[:-1]*[1,-1]; pp=Polygon(c_); c_=c_ if pp.exterior.is_ccw else c_[::-1]; w=mf(s)^m3.CrossSection([c_]).extrude(300).rotate([-90,0,0]).translate([0,250,0])
for nm,o,_ in json.load(open('finfo.json'))['items']:
    if nm in('web','arm'): w=w-m3.Manifold.cylinder(300,3.2,3.2,24).rotate([-90,0,0]).translate([o[0],250,o[2]])
w=tm(w); print('wall',w.volume,w.bounds.round()); both(w).export('imp/arch_wall.stl')
