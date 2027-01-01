import vtk,numpy as np,cv2
from vtk.util.numpy_support import vtk_to_numpy
def shot(L,eye,up,tgt,zoom,w=900,h=640):
    ren=vtk.vtkRenderer(); ren.SetBackground(.93,.94,.95)
    for f,c,off in L:
        r=vtk.vtkSTLReader(); r.SetFileName(f); n=vtk.vtkPolyDataNormals(); n.SetInputConnection(r.GetOutputPort()); n.SetFeatureAngle(14); m=vtk.vtkPolyDataMapper(); m.SetInputConnection(n.GetOutputPort()); a=vtk.vtkActor(); a.SetMapper(m); a.SetPosition(*off); p=a.GetProperty(); p.SetColor(*c); p.SetAmbient(.18); p.SetDiffuse(.75); p.SetSpecular(.12); p.SetSpecularPower(20); ren.AddActor(a)
    c=ren.GetActiveCamera(); c.SetPosition(*(np.array(tgt)+np.array(eye)*600)); c.SetFocalPoint(*tgt); c.SetViewUp(*up); c.SetViewAngle(zoom); ren.ResetCameraClippingRange()
    for d,i in(((1,.3,1.5),.7),((-1,.6,.8),.5),((0,-1,-.6),.3)):
        l=vtk.vtkLight(); l.SetLightTypeToSceneLight(); l.SetPosition(*(np.array(d)*1000)); l.SetIntensity(i); ren.AddLight(l)
    W=vtk.vtkRenderWindow(); W.SetOffScreenRendering(1); W.SetMultiSamples(8); W.SetSize(w,h); W.AddRenderer(ren); W.Render(); g=vtk.vtkWindowToImageFilter(); g.SetInput(W); g.ReadFrontBufferOff(); g.Update(); o=g.GetOutput(); x,y,_=o.GetDimensions(); return vtk_to_numpy(o.GetPointData().GetScalars()).reshape(y,x,-1)[::-1,:,::-1].copy()
U='loc_upper.stl'; L='loc_lower.stl'; g1=(.30,.31,.33); g2=(.36,.36,.37); z=(0,0,0)
P=[(U,g1,z),(L,g2,z)]
a=shot(P,(-.9,.35,.15),(0,0,1),(0,48,0),19); b=shot(P,(.8,.45,.45),(0,0,1),(0,48,0),19); c=shot(P,(-.5,-.35,-.85),(0,0,1),(0,48,0),20); d=shot([(U,g1,(0,0,35)),(L,g2,(0,0,-35))],(-.55,-.75,.35),(0,0,1),(0,48,0),26)
cv2.imwrite('covers55.png',np.vstack([np.hstack([a,b]),np.hstack([c,d])]))
e=shot([(U,g1,z)],(-.3,.25,-.9),(0,1,0),(0,48,20),20); f=shot([(L,g2,z)],(.25,-.3,.9),(0,1,0),(0,48,-20),20); cv2.imwrite('inside55.png',np.hstack([e,f]))
