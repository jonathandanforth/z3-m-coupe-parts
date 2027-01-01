import sys; A=sys.argv[1:]; sys.argv=['x']
from ov6 import *
import vtk
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
P=parts()
def shot(eye,at,fn,fov=30,size=(1400,900),keep=None):
    r=vtk.vtkRenderer(); r.SetBackground(.85,.87,.9)
    for V,F,c in P:
        if V[:,1].min()>1180 or V[:,2].max()<580: continue
        pd=vtk.vtkPolyData(); p=vtk.vtkPoints(); p.SetData(numpy_to_vtk(np.asarray(V,float),1)); q=np.c_[np.full(len(F),3),F].astype(np.int64).ravel(); ca=vtk.vtkCellArray(); ca.SetCells(len(F),numpy_to_vtkIdTypeArray(q,1)); pd.SetPoints(p); pd.SetPolys(ca)
        n=vtk.vtkPolyDataNormals(); n.SetInputData(pd); n.SetFeatureAngle(28); n.SplittingOn(); mp=vtk.vtkPolyDataMapper(); mp.SetInputConnection(n.GetOutputPort()); mp.ScalarVisibilityOff(); a=vtk.vtkActor(); a.SetMapper(mp); k=[min(1,int(c[i:i+2],16)/255*1.9+.12) for i in(0,2,4)]; a.GetProperty().SetColor(k); a.GetProperty().SetSpecular(.5); a.GetProperty().SetSpecularPower(25); a.GetProperty().SetAmbient(.15); r.AddActor(a)
    c=r.GetActiveCamera(); c.SetPosition(eye); c.SetFocalPoint(at); c.SetViewUp(0,0,1); c.SetViewAngle(fov); r.ResetCameraClippingRange(); w=vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.SetMultiSamples(8); w.SetSize(*size); w.AddRenderer(r)
    for d,i in(((-800,2200,1800),.7),((900,1800,1200),.4),((0,-300,1700),.4)): l=vtk.vtkLight(); l.SetPosition(d); l.SetFocalPoint(0,950,750); l.SetIntensity(i); r.AddLight(l)
    w.Render(); g=vtk.vtkWindowToImageFilter(); g.SetInput(w); g.Update(); o=g.GetOutput(); s=o.GetDimensions(); im=vtk_to_numpy(o.GetPointData().GetScalars()).reshape(s[1],s[0],-1)[::-1,:,::-1]; cv2.imwrite(fn,im)
shot((-1050,1750,950),(-480,980,740),'work/ov/k1.png'); shot((1050,1750,950),(480,980,760),'work/ov/k2.png'); shot((0,1900,1300),(0,950,750),'work/ov/k3.png',fov=48); shot((-700,500,1500),(-300,950,780),'work/ov/k4.png',fov=40)
a=[cv2.imread(f'work/ov/k{i}.png') for i in(1,2,3,4)]; cv2.imwrite('work/ov/k.png',np.vstack([np.hstack(a[:2]),np.hstack(a[2:])]))
