"""Trim touching parts, move to the final seat, write STEP / STL / mesh."""
import json,os,sys
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakePolygon,BRepBuilderAPI_MakeFace
from brep import *
from OCP.BRepTools import BRepTools
from OCP.STEPCAFControl import STEPCAFControl_Writer
from OCP.STEPControl import STEPControl_AsIs,STEPControl_Reader
from OCP.XCAFApp import XCAFApp_Application
from OCP.TDocStd import TDocStd_Document
from OCP.TCollection import TCollection_ExtendedString as ES
from OCP.XCAFDoc import XCAFDoc_DocumentTool,XCAFDoc_ColorType
from OCP.TDataStd import TDataStd_Name
from OCP.Interface import Interface_Static
from OCP.Quantity import Quantity_Color,Quantity_TOC_sRGB
from OCP.TopLoc import TopLoc_Location
def load(p): s=TopoDS_Shape(); BRepTools.Read_s(s,p,BRep_Builder()); return s
man=json.load(open('out/parts.json')); S={n:[load(f'out/{n}.{i}.brep') for i in range(q['n'])] for n,q in man.items()}
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
def vol(q): g=GProp_GProps(); BRepGProp.VolumeProperties_s(q,g); return g.Mass()
def trim(n,*by):
    o=[]
    for s in S[n]:
        for b in by:
            for t in S[b]:
                r=main(cut(s,[t]),.03)
                if len(r)==1 and BRepCheck_Analyzer(r[0]).IsValid(): s=r[0]
                elif r and n in('instrument_plate','clip_legs','window_duct_left','window_duct_right','cover_brackets'): s=max(r,key=lambda q:vol(q)); print('largest piece kept',n,b,[round(vol(q)) for q in r])
                else: print('kept as is',n,b,len(r))
        o.append(s)
    S[n]=o
trim('center_vent','dash_body'); trim('window_outlet_left','driver_cover'); trim('window_outlet_right','passenger_cover'); trim('instrument_tunnel','driver_cover'); trim('instrument_plate','instrument_tunnel'); trim('switch_pocket_2','driver_cover'); trim('clip_legs','driver_cover','passenger_cover','switch_pocket_2'); trim('window_duct_left','window_outlet_left','side_duct_left'); trim('window_duct_right','window_outlet_right','side_duct_right'); trim('cover_brackets','driver_cover','passenger_cover','window_duct_left','window_duct_right','side_duct_left','side_duct_right','gauge_backing','side_vent_left','side_vent_right','window_outlet_left','window_outlet_right'); trim('center_duct','dash_body'); trim('instrument_plate','instrument_cluster')
# the side vents' hidden flanges stop inside the ends of the dash
END=np.array([[666,850,822],[663,870,810],[659,895,792],[655,922,772],[654,921,750],[653,918,690],[650,914,674],[646,910,667]],float)
for n,sx in(('side_vent_left',1),('side_vent_right',-1)):
    f=BRepBuilderAPI_MakePolygon(); [f.Add(gp_Pnt(float(sx*(x-3.4)),800.,float(z))) for x,_,z in END]; [f.Add(gp_Pnt(float(sx*x),800.,float(z))) for x,z in((640,600),(760,600),(760,880),(663,880))]; f.Close()
    c=pos(BRepPrimAPI_MakePrism(BRepBuilderAPI_MakeFace(f.Wire()).Face(),gp_Vec(0,250,0)).Shape()); r=main(cut(S[n][0],[c]),.03); print('end trim',n,len(r),round(vol(S[n][0])/1e3,1),round(vol(r[0])/1e3,1)); S[n]=r[:1]
# final seat: 2.5 % larger, front edge tipped down 3 degrees about the center vent's top edge, from two of the owner's photos of the real dash
t=gp_Trsf(); t.SetTranslation(gp_Vec(0,26,-6)); piv=gp_Pnt(0,1100,800); a_=gp_Trsf(); a_.SetScale(piv,1.025); b_=gp_Trsf(); b_.SetRotation(gp_Ax1(piv,gp_Dir(1,0,0)),np.radians(3.)); c_=gp_Trsf(); c_.SetTranslation(gp_Vec(0,3,8)); t=c_.Multiplied(b_).Multiplied(a_).Multiplied(t); json.dump([[t.Value(i,j) for j in range(1,5)] for i in range(1,4)],open('seat.json','w')); D='dashboard/'; os.makedirs(D+'stl',exist_ok=True); os.makedirs('fin',exist_ok=True)
app=XCAFApp_Application.GetApplication_s(); doc=TDocStd_Document(ES('x')); app.NewDocument(ES('MDTV-XCAF'),doc); st=XCAFDoc_DocumentTool.ShapeTool_s(doc.Main()); ct=XCAFDoc_DocumentTool.ColorTool_s(doc.Main()); root=st.NewShape(); TDataStd_Name.Set_s(root,ES('Z3 dashboard, car axes')); N=0
def corner(n,s):   # outer front corner: back from the hood and pillar (671.5 at the top, 682 lower down), and 3.5 mm under the windshield
    from glass import K,Cc
    sx=1 if n[0]=='d' else -1; f=BRepBuilderAPI_MakePolygon(); [f.Add(gp_Pnt(float(sx*x),760.,float(z))) for x,z in((671.5,900),(671.5,815),(682.5,770),(720,770),(720,900))]; f.Close(); T=[pos(BRepPrimAPI_MakePrism(BRepBuilderAPI_MakeFace(f.Wire()).Face(),gp_Vec(0,240,0)).Shape())]
    zc=lambda x,y:float(K(x)*y+Cc(x))-3.6*1.25
    X=np.linspace(600,668,18); A=[np.array([[sx*x,y,z] for y,z in((770,zc(x,770)),(870,zc(x,870)),(870,960),(770,960))]) for x in X]; T.append(pos(loft(A,True)))
    for w in T:
        r=main(cut(s,[w]),.03); ok=len(r)==1 and BRepCheck_Analyzer(r[0]).IsValid(); print('corner',n,len(r),ok)
        if ok: s=r[0]
    return s
import trimesh
for n,q in man.items():
    ms=[]
    for i,s in enumerate(S[n]):
        s=mv(s,t); s=corner(n,s) if n in('driver_cover','passenger_cover') else s; nm=q['title']+(f', {i+1}' if q['n']>1 else ''); l=st.AddShape(s,False); TDataStd_Name.Set_s(l,ES(nm)); h=q['col']; ct.SetColor(l,Quantity_Color(*[int(h[k:k+2],16)/255 for k in(0,2,4)],Quantity_TOC_sRGB),XCAFDoc_ColorType.XCAFDoc_ColorSurf); TDataStd_Name.Set_s(st.AddComponent(root,l,TopLoc_Location()),ES(nm)); N+=1
        f=f'fin/{n}.{i}.stl'
        for e in((.06,.045,.08,.1,.2) if n in('driver_cover','passenger_cover') else (.2,.1,.27,.05,.14)):
            BRepTools.Clean_s(s); BRepMesh_IncrementalMesh(s,e,False,.18,True); w=StlAPI_Writer(); w.ASCIIMode=False; w.Write(s,f); m=trimesh.load(f); m.merge_vertices(digits_vertex=4)
            if m.is_watertight and m.is_winding_consistent and m.is_volume: break
            print('remesh',n,i,e)
        ms.append(m)
        if not m.is_watertight: print('open mesh',n,i)
    trimesh.util.concatenate(ms).export(D+f'stl/{n}.stl')
st.UpdateAssemblies(); Interface_Static.SetCVal_s('write.step.unit','MM'); Interface_Static.SetIVal_s('write.surfacecurve.mode',0); w=STEPCAFControl_Writer(); w.SetNameMode(True); w.SetColorMode(True); w.Transfer(doc,STEPControl_AsIs); w.Write('dash.step')
r=STEPControl_Reader(); r.ReadFile('dash.step'); r.TransferRoots(); q=solids(r.OneShape()); print('written',N,'read back',len(q),'valid',all(BRepCheck_Analyzer(x).IsValid() for x in q),round(os.path.getsize('dash.step')/1e6,1),'MB')
import shutil; pass; json.dump(man,open('fin/parts.json','w'),indent=1)
