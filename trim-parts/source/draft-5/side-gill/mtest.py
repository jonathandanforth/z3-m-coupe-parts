import cadquery as cq, numpy as np, trimesh, time, pickle
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.IMeshTools import IMeshTools_Parameters
from OCP.BRepTools import BRepTools
import gcad as G
sf=pickle.load(open('surf.pkl','rb'))
def M(q,defl,ang,di=None,ai=None,minsz=None):
    BRepTools.Clean_s(q.wrapped); p=IMeshTools_Parameters(); p.Deflection=defl; p.Angle=ang; p.InParallel=True
    if di: p.DeflectionInterior=di
    if ai: p.AngleInterior=ai
    if minsz: p.MinSize=minsz
    BRepMesh_IncrementalMesh(q.wrapped,p); v,f=q.tessellate(1e3,10); return trimesh.Trimesh([a.toTuple() for a in v],f)
if __name__=='__main__':
    b=cq.Shape.importBrep('bodyp.brep').Solids()[0]
    for a in((.05,.1),(.05,.1,.02,.06),(.02,.05),(.02,.1,.005,.03),(.01,.1),(.01,.05,.004,.02)):
        t=time.time(); m=M(b,*a); c=m.triangles_center; n=m.face_normals; k=(n[:,0]>.3); x=G.ev(sf['cF'],c[k,1],c[k,2]); e=(c[k,0]-x)*n[k,0]; e=e[abs(c[k,0]-x)<2.2]
        print(a,len(m.faces),m.is_watertight,round(m.volume),'surface error max',abs(e).max().round(3),'99%',np.percentile(abs(e),99).round(3),round(time.time()-t,1),flush=True)
