from wcad import *
from OCP.STEPControl import STEPControl_Writer,STEPControl_AsIs
b=sys.argv[1]; s=rd(b); w=STEPControl_Writer(); w.Transfer(s,STEPControl_AsIs); w.Write('work/q1.step'); r=rd('work/q1.step')
for t in [r]:
    print('OUT',b,BRepCheck_Analyzer(t).IsValid(),tol(t),len(smap(t,TopAbs_FACE)),len(smap(s,TopAbs_FACE)),flush=True)
    m=mesh(t,'work/q2.stl',.2,.4); print('OUT',m.is_watertight,m.volume/1e3,m.bounds.round(0).tolist(),flush=True)
