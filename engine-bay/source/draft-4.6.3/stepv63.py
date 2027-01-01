"""STEP of a part whose quick version came out with crossing facets: try finer sources until the body is valid"""
import sys;sys.path[:0]=['project/w/cad3/sheets','project/w/s3','work']
import trimesh,cadquery as cq,os
from sdfkit import man,unman
from untangle63 import untangle,bad
from OCP.BRepBuilderAPI import BRepBuilderAPI_Sewing as SW,BRepBuilderAPI_MakeSolid as MS
from OCP.TopoDS import TopoDS
def one(a):
    n,src,cap=a;m0=trimesh.load('work/n463/%s/%s.stl'%(src,n));k=man(m0)
    for t in(.01,.02,.03,.05,.08,.12,.2,.3,.4,.5):
        r=k.simplify(t)
        if r.num_tri()<=cap:break
    r=max(r.decompose(),key=lambda d:d.volume());m=untangle(unman(r),40,.3,'%s %s %d t%.2f'%(n,src,len(r.to_mesh().tri_verts),t))
    s=SW(.01)
    for x in m.triangles:
        try:s.Add(cq.Face.makeFromWires(cq.Wire.makePolygon([cq.Vector(*map(float,p)) for p in x],close=True)).wrapped)
        except Exception:pass
    s.Perform();q=max(cq.Shape.cast(s.SewedShape()).Shells(),key=lambda a:len(a.Faces()));g=cq.Solid(MS(TopoDS.Shell_s(q.wrapped)).Solid())
    if g.Volume()<0:g=cq.Shape.cast(g.wrapped.Reversed())
    o='work/stepv_%s_%s_%d.step'%(n,src,cap);ok=g.isValid();cq.exporters.export(cq.Workplane(obj=g),o);return n,src,cap,ok,round(g.Volume()/m0.volume,5),os.path.getsize(o)//1000,o
if __name__=='__main__':
    from multiprocessing import Pool
    A=[('valve-cover','light',c) for c in(5500,8000,12000)]+[('valve-cover','stl',8000)]+[(n,'stl',5500) for n in('intake-manifold','cylinder-head','lower-timing-case')]
    with Pool(4) as p:
        for r in p.imap_unordered(one,A):print(r,flush=True)
