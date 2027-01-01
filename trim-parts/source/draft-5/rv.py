"""model beside each photo, same camera"""
import vtk,sys; from cf import *; from vtk.util.numpy_support import vtk_to_numpy
S=split(np.load('u5.npy')); s,q=S
def render(stls,c,w,h,k,col=(.27,.27,.285),lights=None,bg=(1,1,1)):
    ren=vtk.vtkRenderer(); ren.SetBackground(*bg)
    for f in stls:
        r=vtk.vtkSTLReader(); r.SetFileName(f); n=vtk.vtkPolyDataNormals(); n.SetInputConnection(r.GetOutputPort()); n.SetFeatureAngle(28); m=vtk.vtkPolyDataMapper(); m.SetInputConnection(n.GetOutputPort()); m.ScalarVisibilityOff(); a=vtk.vtkActor(); a.SetMapper(m); p=a.GetProperty(); p.SetColor(*col); p.SetSpecular(.18); p.SetSpecularPower(18); p.SetAmbient(.18); ren.AddActor(a)
    R=rot(c[:3]); t=c[3:6]; o=-R.T@t; cam_=ren.GetActiveCamera(); cam_.SetPosition(*o); cam_.SetFocalPoint(*(o+R[2]*300)); cam_.SetViewUp(*(-R[1])); cam_.SetViewAngle(2*np.degrees(np.arctan(h/2/c[6]))); cam_.SetWindowCenter(-2*(c[7]-w/2)/w,2*(c[8]-h/2)/h); cam_.SetClippingRange(20,6000)
    ren.RemoveAllLights(); 
    for d,i in(((-.5,-1.2,-.6),.95),((1.2,-.2,-.6),.45),((0,.8,-1),.25)):
        l=vtk.vtkLight(); l.SetLightTypeToSceneLight(); v=R.T@np.array(d); l.SetPosition(*(o*0+v*1000)); l.SetFocalPoint(0,0,0); l.SetIntensity(i); ren.AddLight(l)
    win=vtk.vtkRenderWindow(); win.SetOffScreenRendering(1); win.SetMultiSamples(8); win.SetSize(int(w*k),int(h*k)); win.AddRenderer(ren); win.Render(); g=vtk.vtkWindowToImageFilter(); g.SetInput(win); g.ReadFrontBufferOff(); g.Update(); im=g.GetOutput(); d=im.GetDimensions(); return vtk_to_numpy(im.GetPointData().GetScalars()).reshape(d[1],d[0],-1)[::-1,:,2::-1].copy()
if __name__=='__main__':
    D='project/w/ref/col/'; k=2.4; rows=[]
    for i,f,st in((0,'c_698_1.jpg',['loc_upper.stl']),(1,'c_274_3.jpg',['loc_lower.stl']),(2,'c_274_4.jpg',['loc_lower.stl'])):
        ph=cv2.resize(cv2.imread(D+f),None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); ph=(255*(ph/255.)**.7).astype(np.uint8); m=render(st,cam(i,q[i],s),400,300,k); rows.append(np.hstack([ph,m]))
    cv2.imwrite('rv.png',np.vstack(rows))
    c=cam(3,q[3],s); b=cv2.imread('project/w/ovl/b.jpg'); H,W=b.shape[:2]; m=render(['loc_upper.stl','loc_lower.stl'],c,W,H,1.5 if W*1.5<4000 else 1); f=m.shape[1]/W; x,y,w,h=270,90,420,385
    cr=m[int(y*f):int((y+h)*f),int(x*f):int((x+w)*f)]; B=cv2.resize(b[y:y+h,x:x+w],(cr.shape[1],cr.shape[0]),interpolation=cv2.INTER_CUBIC); B=(255*(B/255.)**.6).astype(np.uint8); cv2.imwrite('rvj.png',cv2.resize(np.hstack([B,cr]),None,fx=1.4,fy=1.4))
