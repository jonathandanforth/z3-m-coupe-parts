from wcad import *
from OCP.STEPControl import STEPControl_Writer,STEPControl_AsIs
from OCP.Interface import Interface_Static
from OCP.BRepBuilderAPI import BRepBuilderAPI_Sewing,BRepBuilderAPI_MakeSolid
from OCP.ShapeCustom import ShapeCustom
s=rd('f6_passenger_cover.brep'); o=sys.argv[1]
if o=='pc0': STEPControl_Writer(); Interface_Static.SetIVal_s('write.surfacecurve.mode',0)
if o=='fix': q=ShapeFix_Shape(s); q.Perform(); s=q.Shape()
if o=='sew': q=BRepBuilderAPI_Sewing(.5); [q.Add(f) for f in smap(s,TopAbs_FACE)]; q.Perform(); s=q.SewedShape(); print('OUT sew',s.ShapeType()); s=BRepBuilderAPI_MakeSolid(TopoDS.Shell_s(smap(s,TopAbs_SHELL)[0])).Solid(); 
if o=='tol': 
    from OCP.ShapeFix import ShapeFix_ShapeTolerance; ShapeFix_ShapeTolerance().LimitTolerance_s(s,1e-4,.05) if hasattr(ShapeFix_ShapeTolerance,'LimitTolerance_s') else ShapeFix_ShapeTolerance().LimitTolerance(s,1e-4,.05)
w=STEPControl_Writer(); w.Transfer(s,STEPControl_AsIs); w.Write('work/q1.step'); r=rd('work/q1.step')
E_=smap(r,TopAbs_EDGE); print('OUT',o,len(E_),'no curve',sum(BRep_Tool.Curve_s(TopoDS.Edge_s(e),0.,0.) is None for e in E_),BRepCheck_Analyzer(r).IsValid())
m=mesh(r,'work/q2.stl',.2,.4); print('OUT',m.is_watertight,m.volume/1e3,m.bounds.round(0).tolist(),flush=True)
if abs(m.volume/1e3-299)<6: import shutil; shutil.copy('work/q1.step','work/pc_good.step')
