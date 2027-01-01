from brep import *
import sys
from OCP.BRepTools import BRepTools
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_FACE
from OCP.TopoDS import TopoDS
from OCP.BRep import BRep_Tool
from OCP.Geom import Geom_BSplineSurface
from OCP.BRepTools import BRepTools as BT
s=TopoDS_Shape(); BRepTools.Read_s(s,'out/driver_cover.0.brep',BRep_Builder())
e=TopExp_Explorer(s,TopAbs_FACE); L=[]
while e.More():
    f=TopoDS.Face_s(e.Current()); g=BRep_Tool.Surface_s(f); 
    if isinstance(g,Geom_BSplineSurface): L.append((g.NbUPoles()*g.NbVPoles(),g.NbUPoles(),g.NbVPoles(),g.UDegree(),g.VDegree(),[round(x,1) for x in BT.UVBounds_s(f)]))
    else: L.append((0,type(g).__name__))
    e.Next()
L.sort(key=lambda t:-t[0]); print(len(L),sum(x[0] for x in L)); [print(x) for x in L[:14]]
