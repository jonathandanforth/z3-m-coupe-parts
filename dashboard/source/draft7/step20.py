"""STEP files of the parts changed in draft 7"""
import numpy as np,shutil,glob,os,subprocess
from vent8 import *; from OCP.BRepTools import BRepTools; from OCP.BRep import BRep_Builder; from OCP.TopoDS import TopoDS_Shape,TopoDS_Compound; from OCP.STEPControl import *; from OCP.Interface import Interface_Static; from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform,BRepBuilderAPI_GTransform; from OCP.GProp import GProp_GProps; from OCP.BRepGProp import BRepGProp
import trimesh
from step_read import rd
A=np.load('work/A18.npy'); AR=np.load('work/AR18.npy'); TT=np.load('work/TT18.npz'); F=np.diag([-1,1,1,1.])
def tr(M):
    k=abs(np.linalg.det(M[:3,:3]))**(1/3); neg=np.linalg.det(M[:3,:3])<0; R=M[:3,:3]/k; U,_,Vt=np.linalg.svd(R); R=U@Vt; return R,k,neg,M[:3,3]
def go(s,M):
    R,k,neg,t=tr(M)
    if neg: a=gp_Trsf(); a.SetMirror(gp_Ax2(gp_Pnt(0,0,0),gp_Dir(1,0,0))); s=BRepBuilderAPI_Transform(s,a,True).Shape(); R=R@np.diag([-1,1,1.])
    a=gp_Trsf(); a.SetValues(*[float(x) for x in np.c_[R,t].ravel()]); q=gp_Trsf(); q.SetScale(gp_Pnt(0,0,0),float(k)); s=BRepBuilderAPI_Transform(s,q,True).Shape(); return BRepBuilderAPI_Transform(s,a,True).Shape()
def br(n): s=TopoDS_Shape(); BRepTools.Read_s(s,f'v8/{n}.brep',BRep_Builder()); return s
def save(n,L):
    W=STEPControl_Writer(); Interface_Static.SetIVal_s('write.surfacecurve.mode',0); v=0
    for s in L: W.Transfer(s,STEPControl_AsIs); g=GProp_GProps(); BRepGProp.VolumeProperties_s(s,g); v+=g.Mass()
    W.Write(f'st8/dash_{n}.step'); print(f'{n:22s} step {v/1e3:.2f}  stl {trimesh.load(f"n8/{n}.stl").volume/1e3:.2f} cm3',flush=True)
def sh(s,dz): t=gp_Trsf(); t.SetTranslation(gp_Vec(0,0,dz)); return BRepBuilderAPI_Transform(s,t,True).Shape()
RM=F@AR
os.makedirs('st8',exist_ok=True)
for f in glob.glob('st7/*.step'):
    if not os.path.exists('st8/'+os.path.basename(f)): shutil.copy(f,'st8/')
save('side_vent_left',[go(fuse(br('frame'),br('grille')),A)]); save('side_vent_right',[go(fuse(br('rframe'),br('rgrille')),RM)])
mids=lambda n:[s for s in rd(f'st7/dash_{n}.step') if abs((lambda g:(BRepGProp.VolumeProperties_s(s,g),g.CentreOfMass().X())[1])(GProp_GProps()))<400]
save('vent_tabs',mids('vent_tabs')+[go(br('tab'),A),go(br('rtab'),RM)]); save('vent_wheels',mids('vent_wheels')+[go(br('wheel'),A),go(br('rwheel'),RM)])
save('vent_marks',mids('vent_marks')+[go(br(k),A) for k in('m0','m1','m2')]+[go(sh(br(k),d),RM) for k,d in(('m0',-18),('m1',-7.4),('m2',-4.4))])
save('switch_panel_left',[go(br('panel'),A)]); save('light_switch',[go(br('knob'),A)]); save('light_switch_rim',[go(br('rim'),A)]); save('light_switch_body',[go(cut(br('body'),br('knob')),A)])
