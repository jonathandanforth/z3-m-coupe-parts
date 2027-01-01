import re,time
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.TCollection import TCollection_ExtendedString
from OCP.XCAFDoc import XCAFDoc_DocumentTool
from OCP.TDF import TDF_LabelSequence
from OCP.TDataStd import TDataStd_Name
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
from OCP.XCAFApp import XCAFApp_Application
t=time.time()
app=XCAFApp_Application.GetApplication_s(); doc=TDocStd_Document(TCollection_ExtendedString('x')); app.NewDocument(TCollection_ExtendedString('MDTV-XCAF'),doc)
r=STEPCAFControl_Reader(); r.SetNameMode(True); r.ReadFile('step/m-coupe-master.step'); r.Transfer(doc); print('read',time.time()-t,flush=True)
st=XCAFDoc_DocumentTool.ShapeTool_s(doc.Main()); L=TDF_LabelSequence(); st.GetShapes(L)
for i in range(1,L.Length()+1):
    l=L.Value(i)
    if not st.IsSimpleShape_s(l): continue
    n=TDataStd_Name(); 
    if not l.FindAttribute(TDataStd_Name.GetID_s(),n): continue
    nm=re.sub(r'\W+','_',n.Get().ToExtString()).strip('_'); s=st.GetShape_s(l)
    BRepMesh_IncrementalMesh(s,1.5,False,.35,True); w=StlAPI_Writer(); w.ASCIIMode=False; w.Write(s,f'car/{nm}.stl')
print('done',time.time()-t)
