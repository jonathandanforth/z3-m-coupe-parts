from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.TCollection import TCollection_ExtendedString
from OCP.XCAFDoc import XCAFDoc_DocumentTool
from OCP.TDF import TDF_LabelSequence,TDF_Label
from OCP.TDataStd import TDataStd_Name
import cadquery as cq
d=TDocStd_Document(TCollection_ExtendedString('x'));r=STEPCAFControl_Reader();r.SetNameMode(True);r.ReadFile('/home/user/w/oem/oem-airbox/cad/oem-airbox.step');r.Transfer(d)
st=XCAFDoc_DocumentTool.ShapeTool_s(d.Main())
def nm(l):
    a=TDataStd_Name();return a.Get().ToExtString() if l.FindAttribute(TDataStd_Name.GetID_s(),a) else '?'
out=[]
def walk(l,loc,name=None):
    if st.IsReference_s(l):
        t=TDF_Label();st.GetReferredShape_s(l,t);return walk(t,loc*cq.Location(st.GetLocation_s(l)),nm(t))
    if st.IsAssembly_s(l):
        s=TDF_LabelSequence();st.GetComponents_s(l,s)
        for i in range(1,s.Length()+1):walk(s.Value(i),loc)
        return
    out.append((name or nm(l),cq.Shape.cast(st.GetShape_s(l)).moved(loc)))
s=TDF_LabelSequence();st.GetFreeShapes(s)
for i in range(1,s.Length()+1):walk(s.Value(i),cq.Location())
if __name__=='__main__':
    for n,x in out:b=x.BoundingBox();print(n,len(x.Solids()),round(x.Volume()/1e3,1),[round(v) for v in(b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax)])
