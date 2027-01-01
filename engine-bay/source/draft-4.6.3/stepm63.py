"""STEP straight from the mesh's own points and edges (no sewing)"""
import sys;sys.path[:0]=['project/w/cad3/sheets','project/w/s3','work']
import trimesh,cadquery as cq,os,time
from sdfkit import man,unman
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeShapeOnMesh as SM,BRepBuilderAPI_MakeSolid as MS
from OCP.Poly import Poly_Triangulation as PT,Poly_Triangle as TR
from OCP.gp import gp_Pnt
from OCP.TopoDS import TopoDS
def solid(m):
    v,f=m.vertices,m.faces;t=PT(len(v),len(f),False)
    for i,p in enumerate(v):t.SetNode(i+1,gp_Pnt(*map(float,p)))
    for i,x in enumerate(f):t.SetTriangle(i+1,TR(*[int(k)+1 for k in x]))
    b=SM(t);b.Build();sh=cq.Shape.cast(b.Shape());F=sh.Faces();assert len(F)==len(f),(len(F),len(f))
    from OCP.BRep import BRep_Builder as BB
    from OCP.TopoDS import TopoDS_Shell
    w=TopoDS_Shell();B=BB();B.MakeShell(w);[B.Add(w,x.wrapped) for x in F];w.Closed(True);g=cq.Solid(MS(w).Solid())
    return g if g.Volume()>0 else cq.Shape.cast(g.wrapped.Reversed())
def one(a):
    t0=time.time();n,src,cap,out=a;m0=trimesh.load('work/n463/%s/%s.stl'%(src,n));k=man(m0);sol=[]
    for t in(.01,.02,.05,.1,.15,.2,.3,.4,.5):
        r=k.simplify(t)
        if r.num_tri()<=cap:break
    for d in r.decompose():
        if d.volume()>1:sol.append(solid(unman(d)))
    o=out or 'work/stepm_%s.step'%n;V=sum(g.Volume() for g in sol);ok=all(g.isValid() for g in sol);cq.exporters.export(cq.Workplane(obj=sol[0] if len(sol)==1 else cq.Compound.makeCompound(sol)),o)
    return n,src,t,r.num_tri(),len(sol),ok,round(V/m0.volume,5),os.path.getsize(o)//1000,round(time.time()-t0)
if __name__=='__main__':print(one((sys.argv[1],'stl',int(sys.argv[2]),None)))
