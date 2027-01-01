import trimesh,sys,numpy as np,cv2,vtk
from vtk.util.numpy_support import vtk_to_numpy
f='scan/stack.glb'
im=vtk.vtkGLTFImporter(); im.SetFileName(f); w=vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); W,H=1600,1300; w.SetSize(W,H); im.SetRenderWindow(w); im.Update(); R=im.GetRenderer(); R.SetBackground(1,1,1); R.AutomaticLightCreationOff()
for d in((0,0,1),(0,1,.5),(.5,.5,1),(-.5,.5,1)):
    l=vtk.vtkLight(); l.SetLightTypeToSceneLight(); l.SetPosition(*[10*x for x in d]); l.SetIntensity(1.3); R.AddLight(l)
def view(d,c,h,fn):
    k=R.GetActiveCamera(); d=np.array(d,float)/np.linalg.norm(d); k.ParallelProjectionOn(); k.SetParallelScale(h/2); k.SetFocalPoint(*c); k.SetPosition(*(np.array(c)+d*2)); k.SetViewUp(0,1,0); R.ResetCameraClippingRange(); w.Render(); q=vtk.vtkWindowToImageFilter(); q.SetInput(w); q.ReadFrontBufferOff(); q.Update(); z=q.GetOutput(); x,y,_=z.GetDimensions(); a=vtk_to_numpy(z.GetPointData().GetScalars()).reshape(y,x,-1)[::-1,:,:3]
    a=cv2.LUT(a,(255*(np.arange(256)/255)**.5).astype(np.uint8)); mm=H/(h*1000)
    a=a.copy()
    for i in range(0,int(W/mm)+1,20): cv2.line(a,(int(i*mm),0),(int(i*mm),14 if i%100 else 30),(255,0,0),2)
    cv2.imwrite(fn,a[...,::-1]); print(fn,'px/mm',round(mm,3))
s=trimesh.load(f); m=list(s.geometry.values())[0]; V=m.vertices; t=V[V[:,1]>.2]; print('top part bounds',t.min(0),t.max(0))
c=t.mean(0); q=t-c; n=np.linalg.svd(q[::20])[2][2]; n*=np.sign(n[2]); print('normal',n)
view(n,c,.36,'work/ph/st1.png'); view((0,0,1),(c[0],.33,c[2]),.26,'work/ph/st2.png'); view((1,0,0),(c[0],.25,c[2]),.42,'work/ph/st3.png')
view(n,(c[0],.40,c[2]-.02),.11,'work/ph/st4.png')
view((-.6,.45,1),(.10,.22,-.18),.34,'work/ph/st5.png'); view((.7,.35,1),(-.15,.25,-.18),.34,'work/ph/st6.png'); view((0,1,.15),(0,.2,-.05),.72,'work/ph/st7.png')
view((0,1,.12),(-.04,.2,-.03),.40,'work/ph/st8.png')
