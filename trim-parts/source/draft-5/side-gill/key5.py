import trimesh,numpy as np,cadquery as cq,shutil
C='trim-parts/car/'; d=np.array([2.4,29,9.])
for n in ('trim_ignition_key','trim_ignition_key_blade','trim_key_battery_cover'):
    s=cq.importers.importStep(C+n+'.step').val().moved(cq.Location(cq.Vector(*d)))
    cq.exporters.export(cq.Workplane(obj=s),'out/'+n+'.step')
    m=trimesh.load(C+n+'.stl'); m.apply_translation(d); m.export('out/'+n+'.stl')
    b=s.BoundingBox(); print(n,m.is_watertight,m.bounds.round(1).tolist(),[round(v,1) for v in (b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax)],round(m.volume),round(s.Volume()))
import manifold3d as md
def M(m): return md.Manifold(md.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
I='interior/stl/'
for p in ('ignition_lock','ignition_lock_cylinder','ignition_ring_antenna','ignition_switch'):
    a=trimesh.load(I+p+'.stl'); print(p,a.bounds.round(1).tolist())
    for n in ('trim_ignition_key','trim_ignition_key_blade'):
        b=trimesh.load('out/'+n+'.stl'); print('  ',n,round((M(a)^M(b)).volume(),1))
low=trimesh.load(C+'trim_steering_column_cover_lower.stl')
for n in ('trim_ignition_key','trim_ignition_key_blade'): print('lower',n,round((M(low)^M(trimesh.load('out/'+n+'.stl'))).volume(),1))
