"""from the scan's frame to the car: the scan reads 1.2% large, so shrink about the centerline and set the bay back on the headlight and the hood.
Evidence: strut towers 981 mm apart in BMW's body drawing R41 0796 (scan 993 to 997), radiator core listed 550 mm wide (scan 557), tape measure in the photos 1.007 to 1.016.
The airboxes have their own true size and are only moved.  out/ + light/ -> car/ + carlight/"""
import numpy as np,trimesh,os,sys
S=.988;T=np.array([0,-7.724,4.]);MOUNTS=np.array([407,-166,606.]);D=MOUNTS*S+T-MOUNTS
fwd=lambda p:np.asarray(p,float)*S+T
inv=lambda p:(np.asarray(p,float)-T)/S
def one(a):
    n,air=a;import cadquery as cq
    from OCP.gp import gp_Trsf,gp_Pnt,gp_Vec
    from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform as BT
    for i,o in(('out','car'),('light','carlight')):
        m=trimesh.load(f'{i}/{n}.stl');m.vertices=m.vertices+D if air else fwd(m.vertices);m.export(f'{o}/{n}.stl');m=trimesh.load(f'{o}/{n}.stl')
        if not m.is_watertight or (o=='car' and len(m.faces)>=20000):return n,'mesh not closed in '+o
        if o=='car':V=m.volume;B=m.bounds
    t=gp_Trsf()
    if air:t.SetTranslation(gp_Vec(*D))
    else:
        t.SetScale(gp_Pnt(0,0,0),S);u=gp_Trsf();u.SetTranslation(gp_Vec(*T));t=u.Multiplied(t)
    s=cq.importers.importStep(f'out/{n}.step').val();q=cq.Shape.cast(BT(s.wrapped,t,True).Shape());so=q.Solids()
    if len(so)==1:q=so[0]
    cq.exporters.export(cq.Workplane(obj=q),f'car/{n}.step',opt={'write_pcurves':n=='throttle-sensor-clip'})
    r=cq.importers.importStep(f'car/{n}.step').val();b=r.BoundingBox()
    e=max(abs(np.array([[b.xmin,b.ymin,b.zmin],[b.xmax,b.ymax,b.zmax]])-B).ravel())
    if not r.isValid() or len(r.Solids())!=1 or abs(r.Volume()/V-1)>.03 or e>1.7:return n,f'valid {r.isValid()} solids {len(r.Solids())} volume {r.Volume()/V:.3f} box {e:.2f}'
if __name__=='__main__':
    import preg,run
    from multiprocessing import Pool
    for d in('car','carlight'):os.makedirs(d,exist_ok=True)
    L=[(n,bool(preg.R[n]['group'])) for n in(sys.argv[1:] or preg.R)]
    with Pool(4) as p:R=[r for r in p.imap_unordered(one,L) if r]
    print(len(L),'placed, problems:',R)
