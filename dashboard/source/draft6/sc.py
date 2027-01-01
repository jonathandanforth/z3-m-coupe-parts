import trimesh,sys,numpy as np,cv2,vtk
from vtk.util.numpy_support import vtk_to_numpy
f=sys.argv[1]; s=trimesh.load(f); g=list(s.geometry.values())[0]; b=s.bounds; c=b.mean(0); r=np.linalg.norm(b[1]-b[0]); print(b.round(3),len(g.faces))
import http
rd=vtk.vtkGLTFReader(); rd.SetFileName(f); rd.Update()
im=vtk.vtkGLTFImporter(); im.SetFileName(f); w=vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.SetSize(900,700); im.SetRenderWindow(w); im.Update(); R=im.GetRenderer(); R.SetBackground(1,1,1); R.AutomaticLightCreationOff()
for d in((1,1,1),(-1,1,-1),(0,1,0),(1,.3,-1)):
    l=vtk.vtkLight(); l.SetLightTypeToSceneLight(); l.SetPosition(*[10*x for x in d]); l.SetIntensity(1.2); R.AddLight(l)
o=[]
for d in((0,1,.01),(1,.6,0),(-1,.6,0),(0,.6,1),(0,.6,-1),(.3,.15,1)):
    k=R.GetActiveCamera(); d=np.array(d)/np.linalg.norm(d); k.SetFocalPoint(*c); k.SetPosition(*(c+d*r*1.5)); k.SetViewUp(0,1,0) if abs(d[1])<.9 else k.SetViewUp(0,0,-1); k.SetViewAngle(34); R.ResetCameraClippingRange(); w.Render(); q=vtk.vtkWindowToImageFilter(); q.SetInput(w); q.ReadFrontBufferOff(); q.Update(); z=q.GetOutput(); x,y,_=z.GetDimensions(); o.append(vtk_to_numpy(z.GetPointData().GetScalars()).reshape(y,x,-1)[::-1,:,:3])
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(o[:3]),np.hstack(o[3:])])[...,::-1])
