import json,numpy as np,cadquery as cq,trimesh,manifold3d as mf,os
from OCP.gp import gp_Trsf
C='trim-parts/car/'; M=np.array(json.load(open('interior/draft-13/source/steering-wheel/covers-move.json'))['matrix'])
u,_,v=np.linalg.svd(M[:3,:3]); R=u@v; print('off square',np.abs(R-M[:3,:3]).max()); M[:3,:3]=R; T=gp_Trsf(); T.SetValues(*M[:3].ravel().tolist())
P=('trim_steering_column_cover_upper','trim_steering_column_cover_lower','trim_ignition_key','trim_ignition_key_blade','trim_key_battery_cover')
src=C if not os.path.isdir('old') else 'old/'
if src==C:
    import shutil; os.makedirs('old'); [shutil.copy(C+n+e,'old/'+n+e) for n in P for e in('.step','.stl')]
mm=lambda m:mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
L={}
for n in P:
    s=cq.importers.importStep('old/'+n+'.step').val(); q=s.moved(cq.Location(T)); cq.exporters.export(cq.Workplane(obj=q),f'car/{n}.step')
    m=trimesh.load('old/'+n+'.stl'); m.merge_vertices(); m.apply_transform(M); m.export(f'car/{n}.stl'); r=cq.importers.importStep(f'car/{n}.step').val(); b=r.BoundingBox(); L[n]=mm(m)
    print(n,'valid',r.isValid(),'solids',len(r.Solids()),'closed',m.is_watertight,'box diff',np.abs(np.array([[b.xmin,b.ymin,b.zmin],[b.xmax,b.ymax,b.zmax]])-m.bounds).max().round(2),m.bounds.round(1).tolist())
I='interior/stl/'
def ld(f): m=trimesh.load(f); m.merge_vertices(); return mm(m)
for k in('upper','lower'):
    a=ld(I+f'steering_column_cover_{k}.stl'); b=L['trim_steering_column_cover_'+k]; print(k,'theirs',round(a.volume()),'mine',round(b.volume()),'only theirs',round((a-b).volume()),'only mine',round((b-a).volume()))
import glob
O=[I+x+'.stl' for x in('turn_signal_stalk','wiper_stalk','cruise_control_stalk','ignition_lock','ignition_lock_cylinder','ignition_ring_antenna','ignition_switch','column_switches','column_switch_carrier','stalk_window_plates','knee_panel','column_cover_clips')]+[f for f in glob.glob(I+'steering_*.stl') if 'column_cover' not in f]+['dashboard/stl/'+x+'.stl' for x in('driver_cover','dash_body','instrument_cluster','cluster_rings','front_panel','instrument_tunnel')]
for f in O:
    if not os.path.exists(f): print('missing',os.path.basename(f)); continue
    try: a=ld(f)
    except Exception as e: print(os.path.basename(f),'skip',e); continue
    if a.status()!=mf.Error.NoError: print(os.path.basename(f),a.status()); continue
    for n in P:
        x=(a^L[n]); 
        if x.volume()>1: print(os.path.basename(f),n[5:],round(x.volume()),np.round(x.bounding_box()).tolist())
for n in P[2:]: print(n,'gaps',{k:round(L[n].min_gap(ld(I+k+'.stl'),30.),1) for k in('ignition_lock','ignition_ring_antenna')},{k[22:]:round(L[n].min_gap(L[k],30.),1) for k in P[:2]})
