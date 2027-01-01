import sys,cadquery as cq
from OCP.BRep import BRep_Tool
from OCP.TopoDS import TopoDS
for n in sys.argv[1:]:
    s=cq.Shape.importBrep(n) if n.endswith('brep') else cq.importers.importStep(n).val()
    e=[(BRep_Tool.Tolerance_s(x.wrapped),x) for x in s.Edges()]; v=[(BRep_Tool.Tolerance_s(x.wrapped),x) for x in s.Vertices()]
    e.sort(key=lambda t:-t[0]); v.sort(key=lambda t:-t[0]); print(n,len(e),'edges, worst tolerances',[(round(t,4),[round(c,1) for c in x.Center().toTuple()]) for t,x in e[:7]],'vertices',[(round(t,4),[round(c,1) for c in x.toTuple()]) for t,x in v[:5]])
