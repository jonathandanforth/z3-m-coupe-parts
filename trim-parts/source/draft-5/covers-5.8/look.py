# look.py file out  az el : shaded close view with grazing light
import sys,vtk,numpy as np
f,out,az,el,zoom=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]) if len(sys.argv)>5 else 1.
ren=vtk.vtkRenderer(); ren.SetBackground(1,1,1)
for i,g in enumerate(f.split(',')):
    r=vtk.vtkSTLReader(); r.SetFileName(g); n=vtk.vtkPolyDataNormals(); n.SetInputConnection(r.GetOutputPort()); n.SetFeatureAngle(20); m=vtk.vtkPolyDataMapper(); m.SetInputConnection(n.GetOutputPort()); m.ScalarVisibilityOff(); a=vtk.vtkActor(); a.SetMapper(m); p=a.GetProperty(); p.SetColor(*[(.45,.46,.48),(.5,.47,.43)][i%2]); p.SetSpecular(.5); p.SetSpecularPower(25); p.SetAmbient(.08); p.SetDiffuse(.8); ren.AddActor(a)
w=vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.SetSize(1100,800); w.SetMultiSamples(8); w.AddRenderer(ren); c=ren.GetActiveCamera(); b=ren.ComputeVisiblePropBounds(); C=[(b[0]+b[1])/2,(b[2]+b[3])/2,(b[4]+b[5])/2]; A,E=np.radians(az),np.radians(el); d=900
c.SetFocalPoint(*C); c.SetPosition(C[0]+d*np.cos(E)*np.sin(A),C[1]+d*np.cos(E)*np.cos(A),C[2]+d*np.sin(E)); c.SetViewUp(0,0,1); c.SetViewAngle(18/zoom); ren.ResetCameraClippingRange(); ren.RemoveAllLights()
for dx,dy,dz,I in((.3,.2,1,.7),(-.8,.5,.3,.5),(.9,-.3,.2,.5)): l=vtk.vtkLight(); l.SetPositional(0); l.SetFocalPoint(*C); l.SetPosition(C[0]+dx*900,C[1]+dy*900,C[2]+dz*900); l.SetIntensity(I); ren.AddLight(l)
w.Render(); g=vtk.vtkWindowToImageFilter(); g.SetInput(w); g.Update(); o=vtk.vtkPNGWriter(); o.SetFileName(out); o.SetInputConnection(g.GetOutputPort()); o.Write()
