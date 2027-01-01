"""lighter meshes for the 3D page: same shapes, flat areas merged, then thinned where a part is still heavy for its size"""
import numpy as np,trimesh,manifold3d as M,os,preg,run,sys
from multiprocessing import Pool
os.makedirs('light',exist_ok=True)
def one(n):
    import pyvista as pv
    m=trimesh.load(f'out/{n}.stl');k=M.Manifold(M.Mesh(np.asarray(m.vertices,'f4'),np.asarray(m.faces,'u4')))
    if k.status()!=M.Error.NoError:me=M.Mesh(np.asarray(m.vertices,'f4'),np.asarray(m.faces,'u4'));me.merge();k=M.Manifold(me)
    if k.status()!=M.Error.NoError or not k.num_tri():m.export(f'light/{n}.stl');return n,len(m.faces),len(m.faces),'as is'
    a=k.surface_area();lab='print' in n or 'text' in n;cap=int(7000 if lab else 5200 if n in('front-panel','front-apron','valve-cover','intake-manifold') else min(5200,500+16*a**.5));q=k.simplify(.03);r=q
    if q.num_tri()>cap:
        g=q.to_mesh();d=pv.PolyData.from_regular_faces(np.array(g.vert_properties[:,:3],float),np.array(g.tri_verts)).decimate(1-cap/q.num_tri(),volume_preservation=True);d=trimesh.Trimesh(d.points,d.regular_faces)
        z=M.Manifold(M.Mesh(np.asarray(d.vertices,'f4'),np.asarray(d.faces,'u4'))) if d.is_watertight else None
        if z is not None and z.status()==M.Error.NoError and z.num_tri() and abs(z.volume()/k.volume()-1)<.03:r=z
        else:
            for e in(.05,.08,.12,.2,.3):
                r=k.simplify(e)
                if r.num_tri()<=cap*1.3:break
    g=r.to_mesh();o=trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts)
    for e in(.02,.012,.006,.003,0):
        if o.is_watertight:break
        g=(k.simplify(e) if e else k).to_mesh();o=trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts)
    if not o.is_watertight:o=m
    o.export(f'light/{n}.stl');return n,len(m.faces),len(o.faces),'' if o.is_watertight else 'OPEN'
if __name__=='__main__':
    ns=sys.argv[1:] or list(preg.R)
    with Pool(3) as p:R=list(p.imap_unordered(one,ns))
    print(len(R),sum(r[1] for r in R),'->',sum(r[2] for r in R));print([r for r in R if r[3]]);print(sorted(R,key=lambda r:-r[2])[:30])
