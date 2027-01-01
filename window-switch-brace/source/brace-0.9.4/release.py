# STEP and STL in print orientation, both sides: python3 gen/release.py OUT
import sys,math
from OCP.STEPControl import STEPControl_Reader,STEPControl_Writer,STEPControl_AsIs
from OCP.gp import gp_Trsf,gp_Ax1,gp_Ax2,gp_Pnt,gp_Dir,gp_Vec
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.Interface import Interface_Static
O=gp_Pnt(0,0,0)
def rd(f): r=STEPControl_Reader();r.ReadFile(f);r.TransferRoots();return r.OneShape()
def mv(s,t): return BRepBuilderAPI_Transform(s,t,True).Shape()
def rot(s,ax,deg): t=gp_Trsf();t.SetRotation(gp_Ax1(O,gp_Dir(*ax)),math.radians(deg));return mv(s,t)
def mir(s): t=gp_Trsf();t.SetMirror(gp_Ax2(O,gp_Dir(1,0,0)));return mv(s,t)
def drop(s):
    b=Bnd_Box();BRepBndLib.AddOptimal_s(s,b,False,False);m=b.CornerMin();t=gp_Trsf();t.SetTranslation(gp_Vec(-m.X(),-m.Y(),-m.Z()));return mv(s,t)
def out(s,n):
    w=STEPControl_Writer();Interface_Static.SetCVal_s('write.step.unit','MM');w.Transfer(s,STEPControl_AsIs);w.Write(f'{sys.argv[1]}/step/{n}.step')
    BRepMesh_IncrementalMesh(s,.02,False,.15,True);a=StlAPI_Writer();a.ASCIIMode=False;a.Write(s,f'{sys.argv[1]}/stl/{n}.stl')
for v,n in(('brace','plain'),('brace_torn','new-rear-wall'),('brace_front','new-front-wall'),('brace_both','new-front-and-rear-walls')):
    s=rd(f'x/s/{v}.step')
    out(drop(rot(s,(0,1,0),-90)),f'brace-0.9.4-passenger-{n}')
    out(drop(rot(mir(s),(0,1,0),90)),f'brace-0.9.4-driver-{n}')
out(drop(rot(rd('x/s/tool.step'),(1,0,0),180)),'setting-tool-0.9.4')
