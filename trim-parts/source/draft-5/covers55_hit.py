import sys; sys.path[:0]=['project/w/n9']
import v1007 as V,trimesh,manifold3d as mf,numpy as np,os
def M(f): m=trimesh.load(f); m.merge_vertices(); return mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32))),m.bounds
C='project/w/n9/car/trim_steering_column_cover_'; u,ub=M(C+'upper.stl'); l,lb=M(C+'lower.stl'); print('upper x lower mm3',round((u^l).volume(),1))
for f,_ in V.scene():
    if 'column_cover' in f or not os.path.exists(f): continue
    try: a,b=M(f)
    except Exception as e: print(os.path.basename(f),'skip',e); continue
    if a.status()!=mf.Error.NoError: print(os.path.basename(f),a.status()); continue
    o=[]
    for n,c,cb in(('upper',u,ub),('lower',l,lb)):
        if (b[0]<cb[1]).all() and (b[1]>cb[0]).all():
            i=a^c; 
            if i.volume()>2: bb=i.bounding_box(); o.append((n,round(i.volume()),[round(x) for x in bb]))
    if o: print(os.path.basename(f),o)
