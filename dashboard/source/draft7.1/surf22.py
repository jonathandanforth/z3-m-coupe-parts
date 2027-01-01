from ov8 import *
from scipy.interpolate import RBFInterpolator
p=C['bd']; d=trimesh.load('n8old/driver_cover.stl'); d.merge_vertices()
nn=d.face_normals; c=d.triangles_center
# rear-facing outer skin: first hit from behind
gx,gz=np.meshgrid(np.arange(236,476,4.),np.arange(684,782,3.)); O=np.c_[gx.ravel(),np.full(gx.size,1400.),gz.ravel()]
from trimesh.ray.ray_triangle import RayMeshIntersector
L,ri,ti=RayMeshIntersector(d).intersects_location(O,np.tile([0,-1.,0],(len(O),1)),multiple_hits=True)
Y=np.full(len(O),-1e9); N=np.zeros(len(O))
for l,r,t in zip(L,ri,ti):
    if l[1]>Y[r]: Y[r]=l[1]; N[r]=nn[t][1]
k=(Y>1060)&(N>.35); from scipy.ndimage import binary_erosion as be_; k=be_(k.reshape(gx.shape),np.ones((3,3)),border_value=1).ravel()&k; P=np.c_[O[k,0],O[k,2]]; Yk=Y[k]
S=RBFInterpolator(P,Yk,smoothing=40.,kernel='thin_plate_spline')
if __name__=='__main__':
    r=S(P)-Yk; print(k.sum(),'fit',np.abs(r).mean(),np.abs(r).max())
    def b(px):
        R=ray(p,np.array(px,float))[0]; o=p[3:6]; t=(1115-o[1])/R[1]
        for _ in range(12): q=o+R*t; t=(S([[q[0],q[2]]])[0]-o[1])/R[1]
        q=o+R*t; return np.round(q,1)
    for n,L_ in dict(slotL=[(390,804),(476,802),(484,830),(410,839)],open=[(727,824),(718,812),(708,804),(690,803),(660,806),(630,808),(600,811),(560,815),(530,816),(528,834),(510,838),(510,863)],slotR=[(757,790),(836,788),(836,818),(757,823)]).items(): print(n,[b(q).tolist() for q in L_])
    for f in('aim_control_cover','switch_pocket_1'): m=trimesh.load(f'n8/{f}.stl'); print(f,m.bounds.round(1).tolist())
    fg=[f'{x}: '+' '.join('%5.0f'%Y[(O[:,0]==x)&(O[:,2]==z)][0] if k[(O[:,0]==x)&(O[:,2]==z)][0] else '    .' for z in np.arange(684,782,6.)) for x in np.arange(236,476,12.)]; print('\n'.join(fg))
