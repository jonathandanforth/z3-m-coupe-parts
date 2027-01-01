import numpy as np, cv2, vtk, sys, cadquery as cq
from vtk.util.numpy_support import vtk_to_numpy, numpy_to_vtk, numpy_to_vtkIdTypeArray
def mesh(path,mir=False,tol=.05):
    s=cq.Shape.importBrep(path) if isinstance(path,str) else path
    from OCP.BRepTools import BRepTools
    BRepTools.Clean_s(s.wrapped); v,f=s.tessellate(tol,.12); v=np.array([p.toTuple() for p in v]); f=np.array(f)
    if mir: v=v*[-1,1,1]; f=f[:,::-1]
    return v,f
COL=dict(yellow=(.93,.80,.10),black=(.06,.06,.07),chrome=(.75,.77,.8),grey=(.42,.43,.46),red=(.8,.1,.1))
def render(items,R,t,f,c,W,H,bg=(1,1,1),light=None):
    ren=vtk.vtkRenderer(); ren.SetBackground(*bg)
    for v,fc,col in items:
        pd=vtk.vtkPolyData(); p=vtk.vtkPoints(); p.SetData(numpy_to_vtk(v.astype(np.float32),deep=1)); pd.SetPoints(p); ca=vtk.vtkCellArray(); a=np.c_[np.full(len(fc),3),fc].astype(np.int64); ca.SetCells(len(fc),numpy_to_vtkIdTypeArray(a.ravel(),deep=1)); pd.SetPolys(ca)
        n=vtk.vtkPolyDataNormals(); cl=vtk.vtkCleanPolyData(); cl.SetInputData(pd); cl.SetTolerance(1e-6); n.SetInputConnection(cl.GetOutputPort()); n.SetFeatureAngle(28); n.SplittingOn(); m=vtk.vtkPolyDataMapper(); m.SetInputConnection(n.GetOutputPort()); m.ScalarVisibilityOff(); ac=vtk.vtkActor(); ac.SetMapper(m); pr=ac.GetProperty(); pr.SetColor(*COL[col]); pr.SetSpecular(.5 if col!='grey' else .15); pr.SetSpecularPower(25); pr.SetAmbient(.25); pr.SetDiffuse(.7); ren.AddActor(ac)
    R=np.asarray(R); C=-R.T@t; cm=ren.GetActiveCamera(); cm.SetPosition(*C); cm.SetFocalPoint(*(C+R[2]*1000)); cm.SetViewUp(*(-R[1])); cm.SetViewAngle(np.degrees(2*np.arctan(H/2/f))); cm.SetWindowCenter(-2*(c[0]-W/2)/W,2*(c[1]-H/2)/H)
    w=vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.SetMultiSamples(8); w.SetSize(W,H); w.AddRenderer(ren); cm.SetClippingRange(*((50,6000) if f<6000 and abs(C[0])<3000 else (1500,25000)))
    for d,i in ((-R[1]*1.2-R[2]-R[0]*.6,.65),(-R[2],.35)): l=vtk.vtkLight(); l.SetLightTypeToSceneLight(); l.SetPositional(0); p=d*1000+C; l.SetPosition(*(d*1000)); l.SetFocalPoint(0,0,0); l.SetIntensity(i); ren.AddLight(l)
    w.Render(); g=vtk.vtkWindowToImageFilter(); g.SetInput(w); g.ReadFrontBufferOff(); g.Update(); o=g.GetOutput(); return vtk_to_numpy(o.GetPointData().GetScalars()).reshape(H,W,3)[::-1,:,::-1].copy()
