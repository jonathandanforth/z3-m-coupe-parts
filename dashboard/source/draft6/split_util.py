from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_SOLID
from OCP.BRepTools import BRepTools
from brep import BRep_Builder,TopoDS_Shape
def solids(s):
    e=TopExp_Explorer(s,TopAbs_SOLID); o=[]
    while e.More(): o.append(e.Current()); e.Next()
    return o
def cnt(n,i): c=TopoDS_Shape(); BRepTools.Read_s(c,f'out/{n}.{i}.brep',BRep_Builder()); return len(solids(c))
