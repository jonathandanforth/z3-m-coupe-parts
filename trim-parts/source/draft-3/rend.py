import vtk,numpy as np,sys
from vtk.util.numpy_support import vtk_to_numpy
def render(items,out,size=(1100,800),cam=None,up=(0,0,1),d=(1,-1.4,1),zoom=1.35,ortho=False,bg=(.93,.93,.92)):
    ren=vtk.vtkRenderer();ren.SetBackground(*bg);w=vtk.vtkRenderWindow();w.SetOffScreenRendering(1);w.SetMultiSamples(8);w.SetSize(*size);w.AddRenderer(ren)
    for f,c in items:
        r=vtk.vtkSTLReader();r.SetFileName(f);n=vtk.vtkPolyDataNormals();n.SetInputConnection(r.GetOutputPort());n.SetFeatureAngle(28)
        m=vtk.vtkPolyDataMapper();m.SetInputConnection(n.GetOutputPort());m.ScalarVisibilityOff();a=vtk.vtkActor();a.SetMapper(m);p=a.GetProperty();p.SetColor(*c);p.SetSpecular(.25);p.SetSpecularPower(20);p.SetAmbient(.22);p.SetDiffuse(.8);ren.AddActor(a)
    c=ren.GetActiveCamera();b=ren.ComputeVisiblePropBounds();ce=[(b[0]+b[1])/2,(b[2]+b[3])/2,(b[4]+b[5])/2]
    c.SetFocalPoint(*ce);c.SetPosition(*[ce[i]+d[i]*100 for i in range(3)]);c.SetViewUp(*up);c.SetParallelProjection(ortho);ren.ResetCamera();c.Zoom(zoom)
    ren.RemoveAllLights()
    for pos,i in (((-1,-.6,1.6),.75),((1.2,-.4,.7),.35),((0,1,-1),.25)):
        l=vtk.vtkLight();l.SetLightTypeToSceneLight();l.SetPosition(*[ce[j]+pos[j]*3000 for j in range(3)]);l.SetFocalPoint(*ce);l.SetIntensity(i);ren.AddLight(l)
    s=vtk.vtkSSAOPass();
    w.Render();g=vtk.vtkWindowToImageFilter();g.SetInput(w);g.ReadFrontBufferOff();g.Update();o=vtk.vtkPNGWriter();o.SetFileName(out);o.SetInputConnection(g.GetOutputPort());o.Write()
G=(.33,.34,.36)
if __name__=='__main__':
    for n in sys.argv[1:]:
        fs=[(f'out/{x}.stl',G) for x in n.split('+')]
        render(fs,f'r_{n}_top.png',up=(0,1,0),d=(0.12,-.25,1),zoom=1.4)
        render(fs,f'r_{n}_iso.png',up=(0,0,1),d=(-.8,-1.2,1.1))
        render(fs,f'r_{n}_back.png',up=(0,1,0),d=(.35,-.5,-1))
