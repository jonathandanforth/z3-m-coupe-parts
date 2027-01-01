"""room for the headlights 3.2: openings in the splash panel, set back front edge, notch in both inner fenders, lamp cable led round the aiming drive"""
import sys;sys.path[:0]=['project/w/cad3/sheets','work']
import numpy as np,trimesh,manifold3d as M,os
from sdfkit import save
D='project/w/d3/';O='work/lipf/';os.makedirs(O+'fine',exist_ok=True)
def man(t):t.merge_vertices();return M.Manifold(M.Mesh(np.asarray(t.vertices,'f4'),np.asarray(t.faces,'u4')))
def un(k):q=k.to_mesh();return trimesh.Trimesh(q.vert_properties[:,:3],q.tri_verts)
def rbox(x0,x1,y0,y1,z0,z1,r=5.,ax=1):
    """box with rounded corners, straight along ax (0 x, 1 y, 2 z)"""
    a=[(y0,y1,z0,z1),(x0,x1,z0,z1),(x0,x1,y0,y1)][ax];h=[(x0,x1),(y0,y1),(z0,z1)][ax]
    c=M.CrossSection.square((a[1]-a[0]-2*r,a[3]-a[2]-2*r)).translate((a[0]+r,a[2]+r)).offset(r,M.JoinType.Round,2.,48);k=M.Manifold.extrude(c,h[1]-h[0])
    T=[np.array([[0,0,1,h[0]],[1,0,0,0],[0,1,0,0.]]),np.array([[1,0,0,0],[0,0,-1,h[1]],[0,1,0,0.]]),np.array([[1,0,0,0],[0,1,0,0],[0,0,1,h[0]]])][ax];return k.transform(T)
cyl=lambda x,y,r,z0,z1:M.Manifold.cylinder(z1-z0,r,r,96).translate((x,y,z0))
CUT={'air-duct':[rbox(445,482,-405,-318,584,646,6),rbox(495,515,-420,-386,470,660,.5,0),rbox(495,515,-420,-365,534,557,5,0),rbox(430,515,-420,-388,628,650,.5,2),cyl(575,-348,22.5,620,645),cyl(597,-344,15,620,645)],
'front-apron':[rbox(588,615,-330,-309.5,584,612,4)],'front-apron-right':[rbox(-615,-588,-330,-309.5,584,612,4)]}
for n,L in CUT.items():
    c=M.Manifold.batch_boolean(L,M.OpType.Add)
    for f,cap in(('stl',19000),('light',50000)):
        t=trimesh.load(D+f'{f}/{n}.stl');k=man(t);v=k.volume();q=k-c;P=q.decompose();q=max(P,key=lambda d:d.volume())
        for e in(0,.003,.006,.01,.02,.03):
            w=un(q.simplify(e) if e else q);p=O+('fine/' if f=='light' else '')+n+'.stl';w.export(p);w=trimesh.load(p)
            if w.is_watertight and len(w.faces)<(20000 if f=='stl' else 60000):break
        print(n,f,'cut',round(v-q.volume()),'pieces',[round(d.volume()) for d in P],len(w.faces),w.is_watertight)
for f in('stl','light'):
    t=trimesh.load(D+f+'/lamp-cable.stl');V=np.asarray(t.vertices);c=np.array([466,-342,622.]);d=np.linalg.norm(V-c,axis=1);w=np.exp(-(d/34)**2)[:,None];t.vertices=V+w*np.array(SH:=(-1.,15.,11.));p=O+('fine/' if f=='light' else '')+'lamp-cable.stl';t.export(p);print('lamp-cable',f,trimesh.load(p).is_watertight,V.min(0).round(),V.max(0).round())
