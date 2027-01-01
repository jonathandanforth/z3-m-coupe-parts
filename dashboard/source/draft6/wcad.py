"""Apply a smooth space warp to a STEP part: every face and edge becomes a B-spline and its poles move with the warp."""
import sys,time,numpy as np,pickle,os,json
from OCP.STEPControl import STEPControl_Reader
from OCP.BRepBuilderAPI import BRepBuilderAPI_NurbsConvert,BRepBuilderAPI_Copy
from OCP.TopExp import TopExp_Explorer,TopExp
from OCP.TopTools import TopTools_IndexedMapOfShape
from OCP.TopAbs import *
from OCP.TopoDS import TopoDS,TopoDS_Shape
from OCP.TopLoc import TopLoc_Location
from OCP.BRep import BRep_Tool,BRep_Builder
from OCP.BRepLib import BRepLib
from OCP.Geom import Geom_BSplineSurface,Geom_BSplineCurve
from OCP.GeomConvert import GeomConvert
from OCP.TColStd import TColStd_Array1OfReal,TColStd_Array1OfInteger
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.BRepTools import BRepTools
from OCP.StlAPI import StlAPI_Writer
from OCP.ShapeFix import ShapeFix_Shape
from OCP.gp import gp_Pnt
from OCP.BRepAdaptor import BRepAdaptor_Curve
def rd(f):
    if f.endswith('.brep'): s=TopoDS_Shape(); assert BRepTools.Read_s(s,f,BRep_Builder()); return s
    r=STEPControl_Reader(); r.ReadFile(f); r.TransferRoots(); return r.OneShape()
def smap(s,t): m=TopTools_IndexedMapOfShape(); TopExp.MapShapes_s(s,t,m); return [m.FindKey(i) for i in range(1,m.Extent()+1)]
def addk(knots,ev,step,insert):
    """split every knot span longer than step; ev(t) gives points (k,3) at parameter t"""
    ks=sorted(set(knots)); new=[]
    pp=[ev(t) for t in ks]
    for a,b,p,q in zip(ks[:-1],ks[1:],pp[:-1],pp[1:]):
        m=ev((a+b)/2); l=(np.linalg.norm(m-p,axis=1)+np.linalg.norm(q-m,axis=1)).max(); k=int(np.ceil(l/step))
        if k>1: new+=[a+(b-a)*j/k for j in range(1,k)]
    if new:
        A=TColStd_Array1OfReal(1,len(new)); M=TColStd_Array1OfInteger(1,len(new))
        for i,x in enumerate(new): A.SetValue(i+1,x); M.SetValue(i+1,1)
        insert(A,M)
xyz=lambda p:(p.X(),p.Y(),p.Z())
def warp(s,fn,step=14.):
    s=BRepBuilderAPI_NurbsConvert(s,True).Shape(); seen=set(); g=[]
    for f in smap(s,TopAbs_FACE):
        f=TopoDS.Face_s(f); L=TopLoc_Location(); S=BRep_Tool.Surface_s(f,L)
        if not isinstance(S,Geom_BSplineSurface): raise Exception(type(S).__name__)
        S=S.Copy() if False else S; T=L.Transformation()
        assert L.IsIdentity(),'loc'
        nu,nv=S.NbUPoles(),S.NbVPoles()
        P=np.array([[(lambda p:(p.X(),p.Y(),p.Z()))(S.Pole(i,j)) for j in range(1,nv+1)] for i in range(1,nu+1)])
        lu=np.linalg.norm(np.diff(P,axis=0),axis=2).sum(0).max(); lv=np.linalg.norm(np.diff(P,axis=1),axis=2).sum(1).max()
        S.IncreaseDegree(max(3,S.UDegree()) if lu>4 else S.UDegree(),max(3,S.VDegree()) if lv>4 else S.VDegree())
        ku=[S.UKnot(i) for i in range(1,S.NbUKnots()+1)]; kv=[S.VKnot(i) for i in range(1,S.NbVKnots()+1)]; su=np.linspace(ku[0],ku[-1],7); sv=np.linspace(kv[0],kv[-1],7)
        addk(ku,lambda t:np.array([xyz(S.Value(t,float(v))) for v in sv]),step,lambda A,M:S.InsertUKnots(A,M,1e-9,False)); addk(kv,lambda t:np.array([xyz(S.Value(float(u),t)) for u in su]),step,lambda A,M:S.InsertVKnots(A,M,1e-9,False))
        g.append((S,2))
    for e in smap(s,TopAbs_EDGE):
        e=TopoDS.Edge_s(e)
        if BRep_Tool.Degenerated_s(e): continue
        L=TopLoc_Location(); c=BRep_Tool.Curve_s(e,L,0.,0.)
        if c is None: continue
        if not isinstance(c,Geom_BSplineCurve): raise Exception(type(c).__name__)
        n=c.NbPoles(); P=np.array([(lambda p:(p.X(),p.Y(),p.Z()))(c.Pole(i)) for i in range(1,n+1)]); l=np.linalg.norm(np.diff(P,axis=0),axis=1).sum()
        if l>1: c.IncreaseDegree(max(3,c.Degree()))
        addk([c.Knot(i) for i in range(1,c.NbKnots()+1)],lambda t:np.array([xyz(c.Value(t))]),step,lambda A,M:c.InsertKnots(A,M,1e-9,False)); g.append((c,1))
    Q=[]
    for S,d in g:
        if d==2: Q+=[(lambda p:(p.X(),p.Y(),p.Z()))(S.Pole(i,j)) for i in range(1,S.NbUPoles()+1) for j in range(1,S.NbVPoles()+1)]
        else: Q+=[(lambda p:(p.X(),p.Y(),p.Z()))(S.Pole(i)) for i in range(1,S.NbPoles()+1)]
    V=smap(s,TopAbs_VERTEX); Q+=[(lambda p:(p.X(),p.Y(),p.Z()))(BRep_Tool.Pnt_s(TopoDS.Vertex_s(v))) for v in V]
    W=fn(np.array(Q)); k=0
    for S,d in g:
        if d==2:
            for i in range(1,S.NbUPoles()+1):
                for j in range(1,S.NbVPoles()+1): S.SetPole(i,j,gp_Pnt(*map(float,W[k]))); k+=1
        else:
            for i in range(1,S.NbPoles()+1): S.SetPole(i,gp_Pnt(*map(float,W[k]))); k+=1
    B=BRep_Builder()
    for v in V: v=TopoDS.Vertex_s(v); B.UpdateVertex(v,gp_Pnt(*map(float,W[k])),max(BRep_Tool.Tolerance_s(v),1e-3)); k+=1
    # the warp keeps every parameter, so curves and surfaces still agree; write the real gap as the edge's tolerance
    dev={}
    ed=smap(s,TopAbs_EDGE); from OCP.TopTools import TopTools_IndexedMapOfShape as M_
    im=M_(); [im.Add(e) for e in ed]
    for f in smap(s,TopAbs_FACE):
        f=TopoDS.Face_s(f); S=BRep_Tool.Surface_s(f); x=TopExp_Explorer(f,TopAbs_EDGE)
        while x.More():
            e=TopoDS.Edge_s(x.Current()); x.Next()
            if BRep_Tool.Degenerated_s(e): continue
            c=BRep_Tool.Curve_s(e,0.,0.); p=BRep_Tool.CurveOnSurface_s(e,f,0.,0.); ac=BRepAdaptor_Curve(e); a0,b0=ac.FirstParameter(),ac.LastParameter(); i=im.FindIndex(e)
            for t in np.linspace(a0,b0,25):
                q=p.Value(float(t)); dev[i]=max(dev.get(i,0),S.Value(q.X(),q.Y()).Distance(c.Value(float(t))))
    for i,v in dev.items(): B.UpdateEdge(TopoDS.Edge_s(im.FindKey(i)),float(max(1e-4,v*1.15)))
    BRepLib.UpdateTolerances_s(s,False)
    return s
def tol(s): return max([BRep_Tool.Tolerance_s(TopoDS.Edge_s(e)) for e in smap(s,TopAbs_EDGE)] or [0])
def mesh(s,fn,d=.12,a=.25):
    BRepTools.Clean_s(s); BRepMesh_IncrementalMesh(s,d,False,a,True); w=StlAPI_Writer(); w.ASCIIMode=False; w.Write(s,fn); BRepTools.Clean_s(s)
    import trimesh; m=trimesh.load(fn); m.merge_vertices(digits_vertex=4); return m
def fixed(s):
    if BRepCheck_Analyzer(s).IsValid(): return s,True
    q=ShapeFix_Shape(s); q.Perform(); r=q.Shape(); return (r,True) if BRepCheck_Analyzer(r).IsValid() else (s,False)
if __name__=='__main__':
    import ffd; sys.modules['__main__'].Lat=ffd.Lat
    L=pickle.load(open('ffd.pkl','rb')); os.makedirs('w6',exist_ok=True)
    for n in sys.argv[1:]:
        t=time.time(); f=f'dashboard/step/{n}.step'; f=f if os.path.exists(f) else f.replace('dash_',''); f=f'pre/{n}.step' if os.path.exists(f'pre/{n}.step') else f; s=rd(f); v0=BRepCheck_Analyzer(s).IsValid(); r=warp(s,L); r,ok=fixed(r); BRepTools.Write_s(r,f'w6/{n}.brep'); m=mesh(r,f'w6/{n}.stl'); print(n,'was valid',v0,'valid',ok,'tol',round(tol(r),4),'watertight',m.is_watertight,'vol',round(m.volume/1000,1),'bodies',len(smap(r,TopAbs_SOLID)),round(time.time()-t),'s',flush=True)
