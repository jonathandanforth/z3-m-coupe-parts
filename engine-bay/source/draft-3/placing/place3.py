"""draft 3 parts in the car's axes: new parts copied, kept draft 2.1 parts moved.  -> d3/{stl,step,light}"""
import os,sys,shutil,json,numpy as np,trimesh
sys.path.insert(0,'/home/user/w/s2')
from moves3 import *
import reg3
from cmp import reg_new
N3='/home/user/w/cad3/';D3='/home/user/w/d3/'
R=reg();N=reg_new();KEEP=[n for n in R if n not in N and n not in reg3.DROP]
CUTS=('engine-block','expansion-tank');CAP=(-293.0,-310.5,694.0)
AIR=np.array([13,1,19.])
def mat(n):
    """3x4 matrix from draft 2.1 car axes to the new ones"""
    if R[n]['group']:
        c=np.array([420,-170,560.]);return np.c_[np.eye(3),(BR@c+Bt-c+AIR).round(1)]
    M=move(n);M=np.c_[np.eye(3),np.zeros(3)] if M is None else M;return np.c_[M[:,:3]@BR,M[:,:3]@Bt+M[:,3]]
def one(n):
    import cadquery as cq
    from OCP.gp import gp_GTrsf,gp_Trsf,gp_Mat,gp_XYZ
    from OCP.BRepBuilderAPI import BRepBuilderAPI_GTransform as GT,BRepBuilderAPI_Transform as BT
    A=mat(n);L=A[:,:3];rig=abs(L@L.T-np.eye(3)).max()<1e-6
    if np.linalg.det(L)<.5 or np.linalg.det(L)>1.6:return n,'odd matrix %.2f'%np.linalg.det(L)
    for i,o in(('car','stl'),('carlight','light')):
        m=trimesh.load(f'/home/user/w/cad/{i}/{n}.stl');m.vertices=m.vertices@L.T+A[:,3]
        if n=='cowl-seal':
            import manifold3d as M;q=M.Mesh(np.asarray(m.vertices,'f4'),np.asarray(m.faces,'u4'));q.merge();g=M.Manifold(q).trim_by_plane((1,0,0),-322).to_mesh();m=trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts)
        if n in CUTS:
            import manifold3d as M;mk=lambda a:(lambda q:(q.merge(),M.Manifold(q))[1])(M.Mesh(np.asarray(a.vertices,'f4'),np.asarray(a.faces,'u4')));g=mk(m)
            if n=='engine-block':g=g-mk(trimesh.load(N3+'out/cylinder-head.stl'))
            else:g=g-M.Manifold.cylinder(60,35.6,35.6,64).translate(CAP)
            g=max(g.decompose(),key=lambda k:k.volume()).to_mesh();m=trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts)
        m.export(D3+f'{o}/{n}.stl');m=trimesh.load(D3+f'{o}/{n}.stl')
        if not m.is_watertight or (o=='stl' and len(m.faces)>=20000):return n,'mesh not closed in '+o
        if o=='stl':V=m.volume;B=m.bounds
    s=cq.importers.importStep(f'/home/user/w/cad/car/{n}.step').val()
    if rig:
        t=gp_Trsf();t.SetValues(*[float(v) for v in A.ravel()]);q=BT(s.wrapped,t,True).Shape()
    else:
        t=gp_GTrsf();[t.SetValue(i+1,j+1,float(A[i,j])) for i in range(3) for j in range(4)];q=GT(s.wrapped,t,True).Shape()
    q=cq.Shape.cast(q);so=q.Solids();q=so[0] if len(so)==1 else q
    if n in CUTS:
        t=cq.importers.importStep(N3+'out/cylinder-head.step').val() if n=='engine-block' else cq.Solid.makeCylinder(35.6,60,cq.Vector(*CAP));q=q.cut(t);so=sorted(q.Solids(),key=lambda k:-k.Volume());q=so[0]
    if n=='cowl-seal':q=q.intersect(cq.Workplane('XY').box(1200,900,900,centered=(False,True,True)).translate((-322,500,800)).val());so=q.Solids();q=so[0] if len(so)==1 else q
    cq.exporters.export(cq.Workplane(obj=q),D3+f'step/{n}.step',opt={'write_pcurves':n=='throttle-sensor-clip'});r=cq.importers.importStep(D3+f'step/{n}.step').val();b=r.BoundingBox();e=max(abs(np.array([[b.xmin,b.ymin,b.zmin],[b.xmax,b.ymax,b.zmax]])-B).ravel())
    if not r.isValid() or len(r.Solids())!=1 or abs(r.Volume()/V-1)>.03 or e>1.9:return n,f'valid {r.isValid()} solids {len(r.Solids())} volume {r.Volume()/V:.3f} box {e:.2f} rigid {rig}'
if __name__=='__main__':
    for d in('stl','step','light'):os.makedirs(D3+d,exist_ok=True)
    L=sys.argv[1:] or KEEP
    from multiprocessing import Pool
    with Pool(4) as p:r=[x for x in p.imap_unordered(one,L) if x]
    print(len(L),'moved, problems:',r)
    if not sys.argv[1:]:
        for n in N:
            for k in('stl','step'):shutil.copy(N3+f'out/{n}.{k}',D3+f'{k}/{n}.{k}')
        print(len(N),'new');print('growl move',(np.array([366.1,-213.2,465.2])+mat('growl-tub')[:,3]).round(1).tolist());json.dump({n:mat(n).round(6).tolist() for n in KEEP},open(D3+'moves.json','w'))
        for d in('stl','step','light'):
            for f in os.listdir(D3+d):
                if f.rsplit('.',1)[0] not in KEEP and f.rsplit('.',1)[0] not in N:os.remove(D3+d+'/'+f)
