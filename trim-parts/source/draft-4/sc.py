import trimesh,numpy as np,sys
from scan_to_car import to_car
U=''
import glob
for f in glob.glob(U+'984a*')+glob.glob(U+'c475*')+glob.glob(U+'4f28*')+glob.glob(U+'9891*')+glob.glob(U+'b9f3*'):
    m=trimesh.load(f,file_type='glb',force='mesh'); print(f[-36:-28],m.extents.round(2),len(m.faces))
    if m.extents.max()<4: continue
    V=to_car(m.vertices); print(' car',np.percentile(V,[1,50,99],axis=0).round().tolist())
    m2=trimesh.Trimesh(V,m.faces,process=False); np.save('work/scan_%s.npy'%f[-36:-28],V); 
    for z in(395,430):
        print(z,[ (x,round(float(np.min(h[:,1]))) if len(h) else None) for x in(-250,-200,-130,-60,0,60,130,200,250) for h in [m2.ray.intersects_location([(x,-1500,z)],[(0,1,0)])[0]]])
b=trimesh.load('nb3/exterior-trim__Front_bumper.stl')
for z in(395,430): print('model',z,[(x,round(float(b.ray.intersects_location([(x,-1500,z)],[(0,1,0)])[0][:,1].min()))) for x in(-250,-200,-130,-60,0,60,130,200,250)])
