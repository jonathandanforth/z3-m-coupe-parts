import sys
from OCP.STEPControl import STEPControl_Reader
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
n=sys.argv[1]; r=STEPControl_Reader(); r.ReadFile(f'dashboard/step/dash_{n}.step'); r.TransferRoots(); s=r.OneShape()
for e in(1e-2,1e-3,1e-4):
    g=GProp_GProps(); BRepGProp.VolumeProperties_s(s,g,e,False,False); print(n,e,round(g.Mass()/1e3,2),flush=True)
