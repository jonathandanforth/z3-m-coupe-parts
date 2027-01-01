from brep import *; from OCP.BRepTools import BRepTools; from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain as US; from OCP.ShapeFix import *; import trimesh
n='side_vent_right'; c=TopoDS_Shape(); BRepTools.Read_s(c,f'out/{n}.0.brep',BRep_Builder())
def rep(s,t):
    a=BRepCheck_Analyzer(s); print(t,a.IsValid(),round(vol(s)/1e3,2))
    e=TopExp_Explorer(s,TopAbs_FACE)
    while e.More():
        if not a.IsValid(e.Current()):
            for k in(TopAbs_WIRE,TopAbs_EDGE):
                w=TopExp_Explorer(e.Current(),k); m=[]
                while w.More():
                    r=a.Result(w.Current()); r.InitContextIterator() if hasattr(r,'InitContextIterator') else 0
                    st=[str(x).split('.')[-1] for x in r.StatusOnShape()] if 0 else a.IsValid(w.Current()); g=GProp_GProps(); BRepGProp.LinearProperties_s(w.Current(),g); m.append((st,round(g.Mass(),2))); w.Next()
                print(k,[x for x in m if not x[0]][:5],len(m),min(x[1] for x in m))
        e.Next()
    return a.IsValid()
rep(c,'raw')
u=US(c,True,True,False); u.Build(); s=u.Shape(); rep(s,'unify')
for tol in(1e-4,1e-3,1e-2):
    f=ShapeFix_Shape(s); f.SetPrecision(tol); f.SetMaxTolerance(tol*20); f.Perform(); q=main(f.Shape()); ok=rep(q[0],f'fix {tol}')
    if ok: BRepTools.Write_s(q[0],f'out/{n}.0.brep'); print('saved'); break
