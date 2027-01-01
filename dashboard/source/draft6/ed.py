import sys; from wcad import *
from OCP.TopExp import TopExp_Explorer
def chk(s,i0):
    e=TopoDS.Edge_s(smap(s,TopAbs_EDGE)[i0]); print('SP',BRep_Tool.SameParameter_s(e),'tol',BRep_Tool.Tolerance_s(e))
    L=TopLoc_Location(); c=BRep_Tool.Curve_s(e,L,0.,0.); a,b=BRep_Tool.Range_s(e,0.,0.) if False else (c.FirstParameter(),c.LastParameter())
    print(type(c).__name__,getattr(c,'NbPoles',lambda:0)(),a,b)
    for f in smap(s,TopAbs_FACE):
        f=TopoDS.Face_s(f)
        if any(x.IsSame(e) for x in smap(f,TopAbs_EDGE)):
            p=BRep_Tool.CurveOnSurface_s(e,f,0.,0.); S=BRep_Tool.Surface_s(f)
            print(type(S).__name__,type(p).__name__,p.FirstParameter(),p.LastParameter())
            for t in np.linspace(a,b,7):
                q=p.Value(t); x=S.Value(q.X(),q.Y()); y=c.Value(t); print(round(t,2),[round(v,1) for v in xyz(x)],[round(v,1) for v in xyz(y)],round(x.Distance(y),3))
s=rd('dashboard/step/dash_passenger_cover.step'); 
print('converted'); q=BRepBuilderAPI_NurbsConvert(s,True).Shape(); chk(q,18)
print('warped'); chk(rd('w6/dash_passenger_cover.brep'),18)
