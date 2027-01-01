import sys; from wcad import *
for f in sys.argv[1:]:
    s=rd(f); T=sorted([(BRep_Tool.Tolerance_s(TopoDS.Edge_s(e)),i) for i,e in enumerate(smap(s,TopAbs_EDGE))],reverse=True)[:5]; print(f,T)
    for t,i in T[:3]:
        e=TopoDS.Edge_s(smap(s,TopAbs_EDGE)[i]); vs=smap(e,TopAbs_VERTEX); print([tuple(round(x,1) for x in (lambda p:(p.X(),p.Y(),p.Z()))(BRep_Tool.Pnt_s(TopoDS.Vertex_s(v)))) for v in vs])
