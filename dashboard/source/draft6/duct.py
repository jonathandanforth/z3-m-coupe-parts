import sys; sys.argv=['x']
exec(open('pad61.py').read()); FB=Fb
from wcad import *
from OCP.STEPControl import STEPControl_Writer,STEPControl_AsIs
from OCP.Interface import Interface_Static
D='dashboard/step/'
s=rd(D+'dash_window_duct_right.step'); w=warp(s,FB,12.); print(type(w),len(smap(w,TopAbs_FACE)),w.ShapeType())
W=STEPControl_Writer(); Interface_Static.SetIVal_s('write.surfacecurve.mode',0); W.Transfer(w,STEPControl_AsIs); print(W.Write('s61/dash_window_duct_right.step')); m=mesh(w,'work/duct.stl'); print(m.bounds.round(),m.is_watertight,m.volume/1e3)
