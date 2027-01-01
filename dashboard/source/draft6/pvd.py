from brep import *; from OCP.BRepTools import BRepTools; from OCP.ShapeFix import ShapeFix_Shape; from OCP.TopAbs import *; import trimesh
for n in('side_vent_left','side_vent_right'):
    c=TopoDS_Shape(); BRepTools.Read_s(c,f'out/{n}.0.brep',BRep_Builder())
    a=BRepCheck_Analyzer(c); e=TopExp_Explorer(c,TopAbs_FACE); bad=0
    while e.More():
        if not a.IsValid(e.Current()): bad+=1; g=GProp_GProps(); BRepGProp.SurfaceProperties_s(e.Current(),g); p=g.CentreOfMass(); print(n,'bad face',round(g.Mass(),2),[round(x,1) for x in(p.X(),p.Y(),p.Z())])
        e.Next()
    f=ShapeFix_Shape(c); f.Perform(); s=main(f.Shape()); print(n,bad,'fixed',[BRepCheck_Analyzer(x).IsValid() for x in s],[vol(x)/1e3 for x in s],trimesh.load(f'out/{n}.0.stl').is_watertight)
    if len(s)==1 and BRepCheck_Analyzer(s[0]).IsValid(): BRepTools.Write_s(s[0],f'out/{n}.0.brep')
