# room to the things the owner's photos show around the holes (plan-0.9.4/README.md); both sides mirrored into one, worst of the two
import trimesh,numpy as np
X='project/work2/31bc1967/x/'
def hull(p): return trimesh.convex.convex_hull(np.array(p,float))
def box(a,b): return hull([[x,y,z] for x in(a[0],b[0]) for y in(a[1],b[1]) for z in(a[2],b[2])])
def cyl(a,b,r): return trimesh.creation.cylinder(r,segment=[a,b],sections=48)
n=np.array([10.6-15.5,0,-1.7]);n/=np.linalg.norm(n);c=np.array([10.6,-4.4,-21.7])
E={'ledge':box((-9.5,22.4,-17.0),(18,40,-14.5)),'frame wall':box((-19,-28,-21.5),(12,-24.9,-3)),
'bracket screw head':cyl(c-n*1.5,c+n*1.0,5.5),'bracket plate':hull([(13.4,18,-19),(12.9,-10,-22.8),(19.4,2,-48.3),(15.6,-16,-44.4),(18.9,30.7,-46),(14.4,18,-19),(20.4,2,-48.3),(19.9,30.7,-46)]),
'bracket front strip':hull([(14,39,-20),(7.5,43.5,-20),(18.9,30.7,-46),(-2.2,42.4,-37.6)])}
if __name__=='__main__':
    from trimesh.proximity import closest_point
    for v in('v_brace','v_brace_torn','v_brace_front','v_brace_both'):
        b=trimesh.load(X+v+'.stl');P=np.vstack([trimesh.sample.sample_surface(b,30000,seed=1)[0],b.vertices]);o=[]
        for k,m in E.items():
            d=closest_point(m,P)[1];s=np.where(m.contains(P),-1,1)*d;i=s.argmin();o.append(f'{k} {s[i]:.2f} @{P[i].round(1).tolist()}')
        print(v,'; '.join(o))
