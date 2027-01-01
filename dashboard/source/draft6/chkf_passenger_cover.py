import sys,trimesh,numpy as np,os
from OCP.STEPControl import STEPControl_Reader
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
from OCP.BRepCheck import BRepCheck_Analyzer
n=sys.argv[1]; D='dashboard/'
r=STEPControl_Reader(); r.ReadFile(f'{D}step/dash_{n}.step'); r.TransferRoots(); s=r.OneShape()
BRepMesh_IncrementalMesh(s,.05,False,.08,True); w=StlAPI_Writer(); w.ASCIIMode=False; w.Write(s,f'work/f_{n}.stl')
a=trimesh.load(f'work/f_{n}.stl'); b=trimesh.load(f'{D}stl/{n}.stl'); g=GProp_GProps(); BRepGProp.VolumeProperties_s(s,g)
print(n,'valid',BRepCheck_Analyzer(s).IsValid(),'box diff',np.abs(a.bounds-b.bounds).max().round(3),'vol step/mesh/stl cm3',round(g.Mass()/1e3,2),round(a.volume/1e3,2),round(b.volume/1e3,2))
