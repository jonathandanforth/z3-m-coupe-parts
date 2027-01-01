import vtk,numpy as np,cv2,pickle,trimesh
from vtk.util.numpy_support import vtk_to_numpy
def views(f,V,out,bright=.5):
    im=vtk.vtkGLTFImporter(); im.SetFileName(f); w=vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); W,H=1600,1300; w.SetSize(W,H); im.SetRenderWindow(w); im.Update(); R=im.GetRenderer(); R.SetBackground(1,1,1); R.AutomaticLightCreationOff()
    for d in((0,0,1),(0,1,.5),(.5,.5,1),(-.5,.5,1)):
        l=vtk.vtkLight(); l.SetLightTypeToSceneLight(); l.SetPosition(*[10*x for x in d]); l.SetIntensity(1.3); R.AddLight(l)
    info={}
    for n,(d,c,h,up) in V.items():
        k=R.GetActiveCamera(); d=np.array(d,float)/np.linalg.norm(d); k.ParallelProjectionOn(); k.SetParallelScale(h/2); k.SetFocalPoint(*c); k.SetPosition(*(np.array(c)+d*2)); k.SetViewUp(*up); R.ResetCameraClippingRange(); w.Render(); q=vtk.vtkWindowToImageFilter(); q.SetInput(w); q.ReadFrontBufferOff(); q.Update(); z=q.GetOutput(); x,y,_=z.GetDimensions(); a=vtk_to_numpy(z.GetPointData().GetScalars()).reshape(y,x,-1)[::-1,:,:3]
        a=cv2.LUT(a,(255*(np.arange(256)/255)**bright).astype(np.uint8)).copy()
        for i in range(0,W,100): cv2.line(a,(i,0),(i,H),(0,170,220),1); cv2.putText(a,str(i),(i+2,12),0,.45,(255,0,0),1)
        for i in range(0,H,100): cv2.line(a,(0,i),(W,i),(0,170,220),1); cv2.putText(a,str(i),(2,i-2),0,.45,(255,0,0),1)
        cv2.imwrite(f'{out}_{n}.png',a[...,::-1]); u=np.array(up,float); r=np.cross(u,d); r/=np.linalg.norm(r); t=np.cross(d,r); info[n]=(np.array(c,float),d,r,t,h/H,W,H)
    pickle.dump(info,open(out+'.pkl','wb')); return info
class Pick:
    def __init__(s,f,info): g=list(trimesh.load(f).geometry.values())[0]; s.V=g.vertices; s.i=pickle.load(open(info,'rb'))
    def __call__(s,n,u,v,r=6):   # picture point -> point on the scan's front surface
        c,d,a,b,m,W,H=s.i[n]; q=s.V-c; x=q@a/m+W/2; y=H/2-q@b/m; k=(abs(x-u)<r)&(abs(y-v)<r); 
        if not k.any(): return None
        z=(q@d)[k]; z=np.median(z[z>z.max()-.012]); return c+a*(u-W/2)*m+b*(H/2-v)*m+d*z
if __name__=='__main__':
    f='scan/stack.glb'; s=list(trimesh.load(f).geometry.values())[0].vertices; t=s[s[:,1]>.2]; c=t.mean(0); q=t-c; n=np.linalg.svd(q[::20])[2][2]; n*=np.sign(n[2])
    views(f,dict(a=(n,c,.36,(0,1,0)),b=((0,1,.12),(-.04,.15,-.03),.36,(0,0,-1)),c=((0,1,.6),(-.02,.2,-.05),.5,(0,1,0))),'work/ov/sk')
