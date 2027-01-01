"""4.6: strap of the fan tube goes under the lip of the front panel, not over it; the panel keeps clear of the hood catch cover's groove. After move46 and trim46"""
import trimesh,numpy as np,manifold3d as M,sys
from scipy.interpolate import CubicSpline as CS
sys.path.insert(0,'project/w/s2/t46');sys.argv=['x','12'];import trim46
D='project/w/d3/';N='project/w/s2/t46/n46/'
P=np.array([(-597.5,621.6),(-593,622),(-588,622.3),(-582,624.2),(-575,627.9),(-569,630.3),(-562,631.2),(-555,632),(-546,633)])+[0,9.4];t=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];q=CS(t,P)(np.linspace(0,t[-1],60))
c=M.CrossSection.circle(1.2,24);cs=M.CrossSection.batch_boolean([M.CrossSection.batch_hull([c.translate(a),c.translate(b)]) for a,b in zip(q[:-1],q[1:])],M.OpType.Add)
k=M.Manifold.extrude(cs,17.6).transform([[0,0,1,118.],[1,0,0,0],[0,1,0,0]]);k=k-M.Manifold.cylinder(20,3.3,3.3,48).translate([126.8,-555,632])
def put(k,n,dirs=('stl/','light/'),cap=19000,new=False):
    for d in dirs:
        q=k[d] if isinstance(k,dict) else k;e=.005
        while d=='stl/' and q.num_tri()>cap:q=q.simplify(e);e*=1.3
        g=q.to_mesh();trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts).export(D+d+n+'.stl');m=trimesh.load(D+d+n+'.stl');print(n,d,len(m.faces),m.is_watertight,round(m.volume/1e3,2),len(q.decompose()))
        if new:m.export((N if d=='stl/' else N+'light/')+n+'.stl')
put(k.simplify(.004),'aux-fan-frame-strap',new=True)
o={}
for d in('stl/','light/'):
    a=trim46.load(D+d+'front-panel.stl')[0];b=trim46.grow(trim46.load(D+'light/hood-latch-cover.stl')[0],.3);x=(a-b).simplify(.004);o[d]=max(x.decompose(),key=lambda z:z.volume());print(round(a.volume()-o[d].volume()))
put(o,'front-panel')
