"""thin.py names…: bring a mesh in out/ under 19,500 triangles and keep it closed"""
import sys,trimesh,numpy as np,manifold3d as M,pyvista as pv
for n in sys.argv[1:]:
    f=f'out/{n}.stl';m=trimesh.load(f);v0=m.volume;ok=False
    for cap in(19300,18800,18000,17000):
        d=pv.PolyData.from_regular_faces(np.array(m.vertices),np.array(m.faces)).decimate(1-cap/len(m.faces),volume_preservation=True);d=trimesh.Trimesh(d.points,d.regular_faces)
        if d.is_watertight and abs(d.volume/v0-1)<.01:
            k=M.Manifold(M.Mesh(np.asarray(d.vertices,'f4'),np.asarray(d.faces,'u4')));ok=k.status()==M.Error.NoError
            if ok:d.export(f);print(n,len(m.faces),'->',len(d.faces),round(d.volume/v0,4));break
    if not ok:
        me=M.Mesh(np.asarray(m.vertices,'f4'),np.asarray(m.faces,'u4'));me.merge();k=M.Manifold(me);print(n,'status',k.status(),k.num_tri())
        for e in(.05,.1,.2,.3,.5):
            q=k.simplify(e)
            if q.num_tri()<19500:g=q.to_mesh();t=trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts);t.export(f);print(n,'simplified',e,len(t.faces),t.is_watertight);break
