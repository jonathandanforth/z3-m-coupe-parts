"""Rewrite STL and STEP of named behind-the-dash parts only: gapfix.py heater_pipes ..."""
import sys,json,trimesh
from OCP.STEPControl import STEPControl_Writer,STEPControl_AsIs
from OCP.Interface import Interface_Static
from OCP.BRepTools import BRepTools
from OCP.BRep import BRep_Builder
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.TopoDS import TopoDS_Shape
from slim import slim
D='dashboard/'; G=json.load(open('gout/parts.json'))
for n in sys.argv[1:]:
    w=STEPControl_Writer(); Interface_Static.SetIVal_s('write.surfacecurve.mode',0); ms=[]
    for i in range(G[n]['n']):
        c=TopoDS_Shape(); BRepTools.Read_s(c,f'gout/{n}.{i}.brep',BRep_Builder()); w.Transfer(c,STEPControl_AsIs); m=trimesh.load(f'gout/{n}.{i}.stl'); m.merge_vertices(digits_vertex=4); print('RES',n,i,BRepCheck_Analyzer(c).IsValid(),m.is_watertight); ms.append(m)
    w.Write(f'{D}step/dash_{n}.step'); slim(f'{D}step/dash_{n}.step'); trimesh.util.concatenate(ms).export(f'{D}stl/{n}.stl')
