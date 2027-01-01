import vtk,cv2,numpy as np
from vtk.util.numpy_support import vtk_to_numpy
R=vtk.vtkRenderer(); R.SetBackground(1,1,1); w=vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.SetSize(1600,1000); w.AddRenderer(R)
for f,c in(('out/center_vent.0.stl',(.35,.35,.37)),('interior/stl/radio.stl',(.6,.5,.4))):
    r=vtk.vtkSTLReader(); r.SetFileName(f); a=vtk.vtkActor(); mp=vtk.vtkPolyDataMapper(); mp.SetInputConnection(r.GetOutputPort()); a.SetMapper(mp); a.GetProperty().SetColor(*c); a.GetProperty().SetInterpolationToFlat()
    if 'center_vent' in f: R.AddActor(a); b=a.GetBounds()
c=[(b[i]+b[i+1])/2 for i in(0,2,4)]
k=R.GetActiveCamera(); k.ParallelProjectionOn(); k.SetParallelScale(75); k.SetFocalPoint(*c); k.SetPosition(c[0]+80,c[1]+800,c[2]+250); k.SetViewUp(0,0,1); R.ResetCameraClippingRange(); w.Render(); q=vtk.vtkWindowToImageFilter(); q.SetInput(w); q.Update(); z=q.GetOutput(); x,y,_=z.GetDimensions(); cv2.imwrite('work/ph/cv.png',vtk_to_numpy(z.GetPointData().GetScalars()).reshape(y,x,-1)[::-1,:,::-1])
