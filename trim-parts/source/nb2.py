"""List and mesh the master parts whose boxes come within 25 mm of each trim part; report overlap volume and nearest gap."""
import sys,glob,os,numpy as np,trimesh,manifold3d as mf
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.TCollection import TCollection_ExtendedString as X
from OCP.XCAFDoc import XCAFDoc_DocumentTool as T,XCAFDoc_ShapeTool as S
from OCP.TDF import TDF_LabelSequence,TDF_Label
from OCP.TDataStd import TDataStd_Name
from OCP.TopLoc import TopLoc_Location
import cadquery as cq
MY={os.path.basename(f)[:-4]:trimesh.load(f) for f in glob.glob('deliver2/car/*.stl') if not f.endswith('right.stl')}
def man(m):
    m.merge_vertices(digits_vertex=3)
    try: return mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
    except Exception: return None
MM={k:man(m) for k,m in MY.items()}
def nm(l):
    a=TDataStd_Name(); return a.Get().ToExtString() if l.FindAttribute(TDataStd_Name.GetID_s(),a) else ''
def walk(l,loc,out):
    r=TDF_Label(); t=l
    if S.IsReference_s(l): loc=loc*S.GetLocation_s(l); S.GetReferredShape_s(l,r); t=r
    n=nm(l) if len(nm(l))>3 else nm(t)
    if S.IsAssembly_s(t):
        q=TDF_LabelSequence(); S.GetComponents_s(t,q)
        for i in range(1,q.Length()+1): walk(q.Value(i),loc,out)
    else: out.append((n or nm(t),cq.Shape.cast(S.GetShape_s(t).Moved(loc))))
for F in sys.argv[1:]:
    d=TDocStd_Document(X('x'));r=STEPCAFControl_Reader();r.SetNameMode(True);r.ReadFile(F);r.Transfer(d); s=T.ShapeTool_s(d.Main()); q=TDF_LabelSequence(); s.GetFreeShapes(q); o=[]
    for i in range(1,q.Length()+1): walk(q.Value(i),TopLoc_Location(),o)
    for n,h in o:
        if 'floor tiles' in n: continue
        b=h.BoundingBox(); lo=np.array([b.xmin,b.ymin,b.zmin]); hi=np.array([b.xmax,b.ymax,b.zmax]); k=[a for a,m in MY.items() if np.all(m.bounds[0]-25<hi) and np.all(m.bounds[1]+25>lo)]
        if not k: continue
        v,f=h.tessellate(1.,.4); m=trimesh.Trimesh([p.toTuple() for p in v],f); M=man(m)
        for a in k:
            if M is None: # open mesh: signed side and distance from sample points on my part
                P=MY[a].sample(1500,seed=1); c,g,t=trimesh.proximity.closest_point(m,P); sd=((P-c)*m.face_normals[t]).sum(1)
                if g.min()<25: print(os.path.basename(F)[:-5],'|',a,'|',n[:50],'| OPEN gap',g.min().round(1),'| deepest inside',(-sd[(g<30)]).max().round(1) if (g<30).any() else '','share inside',(sd<-.5).mean().round(2),flush=True)
                continue
            w=(MM[a]^M).volume()/1e3 
            g=MM[a].min_gap(M,60) if w>=0 else -1
            if g<25: print(os.path.basename(F)[:-5],'|',a,'|',n[:60],'| overlap cm3',round(w,2),'| gap',round(g,1),'|',lo.round().tolist(),hi.round().tolist(),flush=True)
