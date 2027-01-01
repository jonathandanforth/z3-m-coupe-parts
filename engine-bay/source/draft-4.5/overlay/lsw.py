import trimesh,numpy as np,glob,os
D='project/w/d3/stl/';T=trimesh.load(D+'washer-tank.stl');import trimesh.proximity as X
N=[]
b=T.bounds
for p in glob.glob(D+'*.stl'):
    n=os.path.basename(p)[:-4]
    if n.startswith(('growl','washer-tank')) or n in('washer-pump-grommet',):continue
    m=trimesh.load(p)
    if (m.bounds[0]>b[1]+70).any() or (m.bounds[1]<b[0]-10).any():continue
    N.append((n,m))
O=trimesh.util.concatenate([m for _,m in N]);Q=X.ProximityQuery(O)
for y in range(-215,-90,20):
    for z in range(535,700,15):
        o=np.array([[-250.,y,z]]);l,_,f=T.ray.intersects_location(o,[[-1.,0,0]])
        if not len(l):continue
        i=l[:,0].argmax();q=l[i];nn=T.face_normals[f[i]]
        # inside depth
        s=q-nn*np.linspace(8,45,8)[:,None];ins=T.contains(s)==False
        # inside cavity: signed distance to tank surface
        cl=X.ProximityQuery(T).on_surface(s)[1].min()
        out=q+nn*np.linspace(6,42,8)[:,None];d=Q.on_surface(out)[1].min()
        cav=np.linspace(8,45,8);
        if d>13 and cl>4:print(y,z,q.round(1),nn.round(2),'out clear',round(float(d),1),'in clear',round(float(cl),1),ins.all())
