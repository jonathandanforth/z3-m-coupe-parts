import trimesh,numpy as np
from shapely.geometry import Polygon
from shapely.affinity import translate
def poly(m,z):
    s=m.section(plane_origin=[0,0,z],plane_normal=[0,0,1]);r=[Polygon(l[:,:2]) for l in s.discrete];r.sort(key=lambda a:-a.area);o=r[0]
    for h in r[1:]: o=o.difference(h) if o.contains(h.representative_point()) else o.union(h)
    return o
D='switch-trim/old/draft-0.8/stl/';t=trimesh.load('x/tool_right.stl');k=poly(t,-28.)
for n,m in(('0.8 left',trimesh.load(D+'brace_left.stl')),('0.8 right',trimesh.load(D+'brace_right.stl')),('0.9.1 torn',trimesh.load('x/v_brace_torn.stl'))):
    print(n,m.bounds.round(1).tolist());f=poly(m,m.bounds[0][2]+7.6)
    ok=np.array([(x,y) for x in np.arange(-3,3.01,.1) for y in np.arange(-3,3.01,.1) if not translate(k,x,y).intersects(f)]);print('  key fits:',len(ok)>0, ok.min(0).round(1) if len(ok) else '',ok.max(0).round(1) if len(ok) else '')
    # tool foot and collar against the brace's walls, brace floor against the foot
    c=m.copy();c.apply_translation([0,0,-26.1-(m.bounds[0][2]+10)]);g=trimesh.proximity.ProximityQuery(c);P=np.vstack([trimesh.sample.sample_surface(t,15000,seed=1)[0],t.vertices]);P=P[P[:,2]>-26];d=g.signed_distance(P);print('  deepest touch above the floor %.2f'%d.max(),P[d.argmax()].round(1))
