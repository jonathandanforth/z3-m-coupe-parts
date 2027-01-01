"""All parts behind and under the dash in one STEP file."""
import json,glob
from OCP.STEPControl import STEPControl_Writer,STEPControl_AsIs
from OCP.BRepTools import BRepTools
from OCP.BRep import BRep_Builder
from OCP.TopoDS import TopoDS_Shape
from OCP.APIHeaderSection import APIHeaderSection_MakeHeader
w=STEPControl_Writer(); m=json.load(open('gout/parts.json')); k=0
for n,q in m.items():
    for i in range(q['n']):
        s=TopoDS_Shape(); assert BRepTools.Read_s(s,f'gout/{n}.{i}.brep',BRep_Builder()); w.Transfer(s,STEPControl_AsIs); k+=1
print(k,w.Write('z3-dashboard-behind-and-under.step'))
