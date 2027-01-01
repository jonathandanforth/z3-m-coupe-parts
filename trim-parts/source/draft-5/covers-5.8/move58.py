# draft 5.8: place the new covers, and carry the key with the lock hole. Matrices: place58.npz (from the nine-photo fit w12.npy)
import numpy as np,cadquery as cq,trimesh,manifold3d as mf
from OCP.gp import gp_Trsf
z=np.load('place58.npz'); C='trim-parts/car/'
def orth(M): M=M.copy(); u,_,v=np.linalg.svd(M[:3,:3]); print('off square',np.abs(u@v-M[:3,:3]).max()); M[:3,:3]=u@v; return M
T,KM=orth(z['T']),orth(z['KM']); mm=lambda m:mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32))); L={}
for n,src,M in(('trim_steering_column_cover_upper','cad/loc_upper.step',T),('trim_steering_column_cover_lower','cad/loc_lower.step',T),('trim_ignition_key',0,KM),('trim_ignition_key_blade',0,KM),('trim_key_battery_cover',0,KM)):
    g=gp_Trsf(); g.SetValues(*M[:3].ravel().tolist()); s=cq.importers.importStep(src or C+n+'.step').val(); s=s.Solids()[0] if len(s.Solids())==1 else s
    cq.exporters.export(cq.Workplane(obj=s.moved(cq.Location(g))),f'car58/{n}.step')
    m=trimesh.load('cad/fine_'+n.split('_')[-1]+'.stl' if src else C+n+'.stl'); m.merge_vertices(); m.apply_transform(M); m.export(f'car58/{n}.stl')
    r=cq.importers.importStep(f'car58/{n}.step').val(); b=r.BoundingBox(); L[n]=mm(m)
    print(n,'valid',r.isValid(),'solids',len(r.Solids()),'closed',m.is_watertight,len(m.faces),'box diff',np.abs(np.array([[b.xmin,b.ymin,b.zmin],[b.xmax,b.ymax,b.zmax]])-m.bounds).max().round(2),m.bounds.round(1).tolist())
I='interior/draft13/stl/'; k=list(L)
for a in k[2:]: print(a,'covers gap',[round(L[a].min_gap(L[c],30),1) for c in k[:2]],'overlap',[round((L[a]^L[c]).volume(),1) for c in k[:2]])
for p in('turn_signal_stalk','wiper_stalk','cruise_control_stalk','ignition_lock'):
    for w,M in(('now',np.eye(4)),('with the covers',z['CM']),('with the lock',KM)):
        t=trimesh.load(I+p+'.stl'); t.merge_vertices(); t.apply_transform(M); q=mm(t); print(p,w,'gaps',[round(q.min_gap(L[c],30),1) for c in k[:2]])
