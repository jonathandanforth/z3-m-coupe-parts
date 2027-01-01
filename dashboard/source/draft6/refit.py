"""Draft 5.2: swap refitted parts into dash.step, take the covers' outer corners back from the hood, write their STL and STEP."""
import json,os,trimesh,numpy as np
from brep import *
from split_util import solids,cnt
from slim import slim
from OCP.BRepTools import BRepTools
from OCP.STEPCAFControl import STEPCAFControl_Writer
from OCP.STEPControl import STEPControl_AsIs,STEPControl_Reader,STEPControl_Writer
from OCP.XCAFApp import XCAFApp_Application
from OCP.TDocStd import TDocStd_Document
from OCP.TCollection import TCollection_ExtendedString as ES
from OCP.XCAFDoc import XCAFDoc_DocumentTool,XCAFDoc_ColorType
from OCP.TDataStd import TDataStd_Name
from OCP.Interface import Interface_Static
from OCP.Quantity import Quantity_Color,Quantity_TOC_sRGB
from OCP.TopLoc import TopLoc_Location
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakePolygon,BRepBuilderAPI_MakeFace
D='dashboard/'; NEW=['defrost_strip_left','defrost_strip_center','defrost_strip_right','dash_screw_cap','front_panel']; COV=['driver_cover','passenger_cover']
man=json.load(open('out/parts.json')); r=STEPControl_Reader(); r.ReadFile('dash51.step'); r.TransferRoots(); q=solids(r.OneShape()); S={}; k=0
for n,m in man.items():
    c=sum(cnt(n,i) for i in range(m['n'])) if n in('cluster_markings','cluster_needles','cluster_blue_marks','light_switch_symbols','vent_marks') else m['n']; S[n]=q[k:k+c]; k+=c
assert k==len(q),(k,len(q))
t=gp_Trsf(); t.SetTranslation(gp_Vec(0,26,-6)); piv=gp_Pnt(0,1100,800); a_=gp_Trsf(); a_.SetScale(piv,1.025); b_=gp_Trsf(); b_.SetRotation(gp_Ax1(piv,gp_Dir(1,0,0)),np.radians(3.)); c_=gp_Trsf(); c_.SetTranslation(gp_Vec(0,3,8)); t=c_.Multiplied(b_).Multiplied(a_).Multiplied(t)
assert np.allclose([[t.Value(i,j) for j in range(1,5)] for i in range(1,4)],json.load(open('seat.json')))
def ld(p): s=TopoDS_Shape(); BRepTools.Read_s(s,p,BRep_Builder()); return s
for n in NEW: S[n]=[mv(ld(f'out/{n}.{i}.brep'),t) for i in range(man[n]['n'])]
for n,sx in zip(COV,(1,-1)):   # wedge outside a slanting line: 671.5 at the top, 682 lower down
    f=BRepBuilderAPI_MakePolygon(); [f.Add(gp_Pnt(float(sx*x),760.,float(z))) for x,z in((671.5,900),(671.5,815),(682.5,770),(720,770),(720,900))]; f.Close()
    w=pos(BRepPrimAPI_MakePrism(BRepBuilderAPI_MakeFace(f.Wire()).Face(),gp_Vec(0,240,0)).Shape()); o=main(cut(S[n][0],[w]),.03); print('corner',n,len(o),[BRepCheck_Analyzer(x).IsValid() for x in o]); assert len(o)==1; S[n]=o
for n in NEW+COV:
    ms=[]; W=STEPControl_Writer(); Interface_Static.SetIVal_s('write.surfacecurve.mode',0)
    for i,s in enumerate(S[n]):
        f=f'fin/{n}.{i}.stl'
        for e in((.06,.045,.08,.1,.2) if n in COV else (.2,.1,.27,.05,.14)):
            BRepTools.Clean_s(s); BRepMesh_IncrementalMesh(s,e,False,.18,True); w=StlAPI_Writer(); w.ASCIIMode=False; w.Write(s,f); m=trimesh.load(f); m.merge_vertices(digits_vertex=4)
            if m.is_watertight and m.is_volume: break
        print(n,i,BRepCheck_Analyzer(s).IsValid(),m.is_watertight,m.bounds.round(1).tolist(),flush=True); ms.append(m); W.Transfer(s,STEPControl_AsIs)
    trimesh.util.concatenate(ms).export(D+f'stl/{n}.stl'); p=D+'step/'+(n if n.startswith('dash_') else 'dash_'+n)+'.step'; W.Write(p); slim(p)
app=XCAFApp_Application.GetApplication_s(); doc=TDocStd_Document(ES('x')); app.NewDocument(ES('MDTV-XCAF'),doc); st=XCAFDoc_DocumentTool.ShapeTool_s(doc.Main()); ct=XCAFDoc_DocumentTool.ColorTool_s(doc.Main()); root=st.NewShape(); TDataStd_Name.Set_s(root,ES('Z3 dashboard, car axes'))
for n,m in man.items():
    for i,s in enumerate(S[n]):
        nm=m['title']+(f', {i+1}' if len(S[n])>1 else ''); BRepTools.Clean_s(s); l=st.AddShape(s,False); TDataStd_Name.Set_s(l,ES(nm)); h=m['col']; ct.SetColor(l,Quantity_Color(*[int(h[j:j+2],16)/255 for j in(0,2,4)],Quantity_TOC_sRGB),XCAFDoc_ColorType.XCAFDoc_ColorSurf); TDataStd_Name.Set_s(st.AddComponent(root,l,TopLoc_Location()),ES(nm))
st.UpdateAssemblies(); Interface_Static.SetCVal_s('write.step.unit','MM'); Interface_Static.SetIVal_s('write.surfacecurve.mode',0); w=STEPCAFControl_Writer(); w.SetNameMode(True); w.SetColorMode(True); w.Transfer(doc,STEPControl_AsIs); w.Write('dash.step'); print('dash.step written',sum(map(len,S.values())),'solids')
