import trimesh,numpy as np
from trimesh.proximity import closest_point,ProximityQuery
D='project/work2/31bc1967/x/';L=lambda n:trimesh.load(D+n+'.stl')
tool=L('tool_right');trim=L('trim')
M=trimesh.transformations.euler_matrix(0,0,np.radians(-2.7));M[:3,3]=[71,46.5,0];tl=trim.copy();tl.apply_transform(np.linalg.inv(M))
for o,n in(([0,-36,0],[0,1,0]),([0,38,0],[0,-1,0]),([-26,0,0],[1,0,0])): tl=trimesh.intersections.slice_mesh_plane(tl,n,o)
def gap(A,B,n=25000):
    P=np.vstack([trimesh.sample.sample_surface(A,n,seed=1)[0],A.vertices]);d=ProximityQuery(B).signed_distance(P);i=d.argmax();return round(float(-d[i]),2),P[i].round(1).tolist()
sw={k:L('switch_right.'+k) for k in('body','base','clips')}
old=trimesh.load('work/w/pr/out/brace-driver-side.stl')
for v in('v_brace','v_brace_torn','v_brace_front','v_brace_both'):
    b=L(v);print(v,{k:gap(m,b) for k,m in sw.items()},'tool',gap(tool,b))
    P=np.vstack([trimesh.sample.sample_surface(b,15000,seed=2)[0],b.vertices]);q,d,_=closest_point(tl,P);i=d.argmin();print('   to trim (right rear wall torn in this trim)',d[i].round(2),P[i].round(1))
P=np.vstack([trimesh.sample.sample_surface(tool,25000,seed=2)[0],tool.vertices]);P=P[P[:,2]<-0.05];q,d,_=closest_point(tl,P);i=d.argmin();print('tool below deck to trim',d[i].round(2),P[i].round(1))
# play of the tool's key in the brace floor window, both sides of the car
from shapely.geometry import Polygon
from shapely.affinity import translate,rotate
def sec(m,z): 
    s=m.section(plane_origin=[0,0,z],plane_normal=[0,0,1]);p,T=s.to_2D();return [translate(rotate(g,0),0,0) for g in p.polygons_full],T
def poly(m,z):
    s=m.section(plane_origin=[0,0,z],plane_normal=[0,0,1]);from shapely.ops import unary_union,polygonize
    r=[Polygon(l[:,:2]) for l in s.discrete];r.sort(key=lambda a:-a.area);o=r[0]
    for h in r[1:]: o=o.difference(h) if o.contains(h.representative_point()) else o.union(h)
    return o
b=L('v_brace');k=poly(tool,-28.);fl=poly(b,-28.);mir=trimesh.Trimesh(b.vertices*[-1,1,1],b.faces[:,::-1]);fm=poly(mir,-28.)
for n,f in(('passenger',fl),('driver',fm)):
    ok=[(x,y) for x in np.arange(-3,3.01,.05) for y in np.arange(-3,3.01,.05) if not translate(k,x,y).intersects(f)];ok=np.array(ok);print(n,'key play x',ok[:,0].min().round(2),ok[:,0].max().round(2),'y',ok[:,1].min().round(2),ok[:,1].max().round(2))
    r=rotate(k,180,origin=(0,0));print('  turned round fits:',any(not translate(r,x,y).intersects(f) for x in np.arange(-2,2,.1) for y in np.arange(-2,2,.1)))
