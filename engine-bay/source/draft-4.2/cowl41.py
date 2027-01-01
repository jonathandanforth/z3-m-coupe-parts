"""draft 4.1: cowl cover and grille as the master bent them to its corrected windshield (12:08 UTC, 28 December), raised by the 10 mm that the master lowers this set"""
import trimesh,manifold3d as M,numpy as np,cadquery as cq,pyvista as pv,shutil,os
B='m-coupe-master/body-update-2026-12-27/';D='project/w/d3/';K='project/w/d3keep41/'
for a,n in(('cowl_cover','cowl-cover'),('cowl_grille','cowl-grille')):
    for k,e in(('stl','stl'),('step','step'),('light','stl')):
        if not os.path.exists(f'{K}{k}/{n}.{e}'):shutil.copy(f'{D}{k}/{n}.{e}',f'{K}{k}/{n}.{e}')
    m=trimesh.load(B+a+'.stl');m.merge_vertices();print(n,m.is_watertight,len(m.faces),m.body_count,m.bounds.round(1).tolist())
    q=M.Mesh(np.asarray(m.vertices,'f4'),np.asarray(m.faces,'u4'));q.merge();k=M.Manifold(q);v=k.volume();e=.005
    if k.num_tri()>19500:
        k=k.simplify(.004)
        for t in(19400,18800,18000):
            g=k.to_mesh();d=pv.PolyData.from_regular_faces(np.array(g.vert_properties[:,:3],float),np.array(g.tri_verts)).decimate(1-t/k.num_tri(),volume_preservation=True);d=trimesh.Trimesh(d.points,d.regular_faces);z=M.Manifold(M.Mesh(np.asarray(d.vertices,'f4'),np.asarray(d.faces,'u4'))) if d.is_watertight else None
            if z is not None and z.status()==M.Error.NoError and z.num_tri()>1000:k=z;break
            print('   decimate',t,d.is_watertight)
    k=k.translate((0,0,10));g=k.to_mesh();o=trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts);o.export(f'out41/{n}.stl')
    w=cq.importers.importStep(B+a+'.step').val().moved(cq.Location(cq.Vector(0,0,10)));cq.exporters.export(cq.Workplane(obj=w),f'out41/{n}.step',opt={'write_pcurves':False})
    old=trimesh.load(f'{K}stl/{n}.stl');print('  ->',o.is_watertight,len(o.faces),'tol %.3f'%e,'vol %.4f'%(k.volume()/v),'step %.4f'%(k.volume()/w.Volume()),w.isValid(),[round(x,1) for x in(w.BoundingBox().xmin,w.BoundingBox().ymin,w.BoundingBox().zmin,w.BoundingBox().xmax,w.BoundingBox().ymax,w.BoundingBox().zmax)],len(w.Solids()),'old',old.bounds.round(1).tolist(),'new',o.bounds.round(1).tolist())
