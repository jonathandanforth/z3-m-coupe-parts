import glob,trimesh,numpy as np,cv2,vtk,subprocess
from vtk.util.numpy_support import vtk_to_numpy
F=[f for f in sorted(glob.glob('*')) if open(f,'rb').read(4)==b'glTF']; T=[]
for i,f in enumerate(F):
    s=trimesh.load(f,file_type='glb'); b=s.bounds; print(i,f[-36:-28],np.ptp(b,0).round(2),sum(len(g.faces) for g in s.geometry.values()))
    open('work/ov/x.glb','wb').write(open(f,'rb').read())
    im=vtk.vtkGLTFImporter(); im.SetFileName('work/ov/x.glb'); w=vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.SetSize(420,340); im.SetRenderWindow(w); im.Update(); R=im.GetRenderer(); R.SetBackground(1,1,1); R.AutomaticLightCreationOff()
    for d in((0,0,1),(0,1,.5),(1,.5,-1),(-1,.5,1)):
        l=vtk.vtkLight(); l.SetLightTypeToSceneLight(); l.SetPosition(*[10*x for x in d]); l.SetIntensity(1.3); R.AddLight(l)
    c=b.mean(0); r=np.linalg.norm(np.ptp(b,0)); row=[]
    for d in((0,1,.01),(1,.7,1),(-1,.7,-1),(0,.3,1)):
        k=R.GetActiveCamera(); d=np.array(d,float)/np.linalg.norm(d); k.SetViewAngle(30); k.SetFocalPoint(*c); k.SetPosition(*(c+d*r*1.6)); k.SetViewUp(0,1,0) if d[1]<.99 else k.SetViewUp(0,0,-1); R.ResetCameraClippingRange(); w.Render(); q=vtk.vtkWindowToImageFilter(); q.SetInput(w); q.ReadFrontBufferOff(); q.Update(); z=q.GetOutput(); x,y,_=z.GetDimensions(); a=vtk_to_numpy(z.GetPointData().GetScalars()).reshape(y,x,-1)[::-1,:,:3].copy(); row.append(a)
    a=np.hstack(row)[...,::-1].copy(); cv2.putText(a,str(i),(5,30),0,1,(0,0,255),2); T.append(a)
cv2.imwrite('work/ov/glb.png',np.vstack([np.hstack([T[i],T[i+1]]) if i+1<len(T) else np.hstack([T[i],T[i]*0]) for i in range(0,len(T),2)]))
