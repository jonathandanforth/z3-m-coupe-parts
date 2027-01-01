"""Camera matching and overlay. Image px, OpenCV camera, principal point at the image centre."""
import vtk,cv2,numpy as np,json,sys
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
from vtk.util.numpy_support import vtk_to_numpy
def K(f,w,h): return np.array([[f,0,w/2],[0,f,h/2],[0,0,1.]])
def proj(f,r,t,X,w,h):
    Y=Ro.from_rotvec(r).apply(X)+t; return np.c_[f*Y[:,0]/Y[:,2]+w/2,f*Y[:,1]/Y[:,2]+h/2]
def pnp(uv,X,w,h,f=None,f0=None,rob=3.):
    """solve pose (and focal length when f is None); returns f,r,t,residual px"""
    uv=np.array(uv,float);X=np.array(X,float);best=None
    for g in ([f] if f else (f0 or [w*.6,w*.8,w*1.1,w*1.6])):
        for fl in (cv2.SOLVEPNP_SQPNP,cv2.SOLVEPNP_ITERATIVE,cv2.SOLVEPNP_EPNP):
            try: ok,r,t=cv2.solvePnP(X,uv,K(g,w,h),None,flags=fl)
            except cv2.error: continue
            if not ok: continue
            v0=np.r_[r.ravel(),t.ravel(),np.log(g)]
            fn=lambda v:(proj(f or np.exp(v[6]),v[:3],v[3:6],X,w,h)-uv).ravel()
            o=least_squares(fn,v0,loss='soft_l1',f_scale=rob,x_scale=np.r_[.05,.05,.05,20,20,20,.05])
            if o.x[5]>0 and (best is None or o.cost<best.cost): best=o
    v=best.x; g=f or np.exp(v[6]); return g,v[:3],v[3:6],proj(g,v[:3],v[3:6],X,w,h)-uv
def draw(imgf,cam,meshes,out,hide=(),alpha=.0,crop=None,scale=1,ang=22,lw=1.4,side=False,bg=None,shade=False):
    """meshes: [(stl,(r,g,b)),...]. Edges and outlines of the model, hidden lines removed, on the photo."""
    im=cv2.imread(imgf) if isinstance(imgf,str) else imgf; h,w=im.shape[:2]; f,r,t=cam[:3]; R=Ro.from_rotvec(r).as_matrix(); C=-R.T@t
    s=scale; h0,w0=h,w; x0,y0=(crop[0],crop[1]) if crop else (0,0)
    if crop: im=im[int(crop[1]):int(crop[3]),int(crop[0]):int(crop[2])]; h,w=im.shape[:2]
    W=vtk.vtkRenderWindow(); W.SetOffScreenRendering(1); W.SetMultiSamples(0 if not shade else 8); W.SetSize(int(w*s),int(h*s))
    ren=vtk.vtkRenderer(); ren.SetBackground(0,0,0); W.AddRenderer(ren)
    for n,c in list(meshes)+[(q,None) for q in hide]:
        rd=vtk.vtkSTLReader(); rd.SetFileName(n); rd.Update()
        m=vtk.vtkPolyDataMapper(); m.SetScalarVisibility(0)
        a=vtk.vtkActor(); a.SetMapper(m)
        if shade:
            nn=vtk.vtkPolyDataNormals(); nn.SetInputConnection(rd.GetOutputPort()); nn.SetFeatureAngle(30); m.SetInputConnection(nn.GetOutputPort()); a.GetProperty().SetColor(*(c or (.5,.5,.5))); a.GetProperty().SetAmbient(.25); a.GetProperty().SetDiffuse(.75); ren.AddActor(a); continue
        m.SetInputConnection(rd.GetOutputPort()); a.GetProperty().LightingOff(); a.GetProperty().SetColor(0,0,0.004)
        m.SetResolveCoincidentTopologyToPolygonOffset(); m.SetRelativeCoincidentTopologyPolygonOffsetParameters(1.5,1.5); ren.AddActor(a)
        if c is None: continue
        e=vtk.vtkFeatureEdges(); e.SetInputConnection(rd.GetOutputPort()); e.BoundaryEdgesOn(); e.FeatureEdgesOn(); e.SetFeatureAngle(ang); e.NonManifoldEdgesOff(); e.ManifoldEdgesOff(); e.ColoringOff()
        em=vtk.vtkPolyDataMapper(); em.SetInputConnection(e.GetOutputPort()); em.SetScalarVisibility(0); ea=vtk.vtkActor(); ea.SetMapper(em); ea.GetProperty().LightingOff(); ea.GetProperty().SetColor(*c); ea.GetProperty().SetLineWidth(lw*s); ren.AddActor(ea)
        sl=vtk.vtkPolyDataSilhouette(); sl.SetInputConnection(rd.GetOutputPort()); sl.SetCamera(ren.GetActiveCamera()); sl.SetEnableFeatureAngle(0)
        sm=vtk.vtkPolyDataMapper(); sm.SetInputConnection(sl.GetOutputPort()); sm.SetScalarVisibility(0); sa=vtk.vtkActor(); sa.SetMapper(sm); sa.GetProperty().LightingOff(); sa.GetProperty().SetColor(*c); sa.GetProperty().SetLineWidth(lw*1.5*s); ren.AddActor(sa)
    c=ren.GetActiveCamera(); c.SetPosition(*C); c.SetFocalPoint(*(C+R[2]*100)); c.SetViewUp(*(-R[1])); c.SetViewAngle(2*np.degrees(np.arctan(h/2/f)))
    cx,cy=w0/2-x0,h0/2-y0; c.SetWindowCenter(-2*(cx-w/2)/w,2*(cy-h/2)/h)
    ren.ResetCameraClippingRange()
    if shade: 
        l=vtk.vtkLight(); l.SetLightTypeToHeadlight(); ren.AddLight(l)
    W.Render(); ren.ResetCameraClippingRange(); W.Render()
    g=vtk.vtkWindowToImageFilter(); g.SetInput(W); g.ReadFrontBufferOff(); g.Update(); o=g.GetOutput(); a=vtk_to_numpy(o.GetPointData().GetScalars()).reshape(int(h*s),int(w*s),-1)[::-1,:,:3][:,:,::-1]
    big=cv2.resize(im,(int(w*s),int(h*s)),interpolation=cv2.INTER_CUBIC); mask=a.max(2)>40; res=big.copy()
    if alpha: b=a.max(2)>0; res[b]=(res[b]*(1-alpha)+np.array([255,200,60])*alpha).astype(np.uint8)
    res[mask]=a[mask]
    if side: res=np.concatenate([big,res],0 if w>1.4*h else 1)
    if out: cv2.imwrite(out,res)
    return res
# ---- loose parts lying on the tiled floor
def floor(k,mm=310.):
    from calib import fit
    from scipy.spatial.transform import Rotation
    return FL[k]
FL={}
def loose(f,Rf,tf,uv,X,V,w,h,mode='iso'):
    """floor camera: X_cam=Rf X_floor+tf (mm, floor z=0, up = -z). Part points X seen at uv; V all vertices. The lowest vertex rests on the floor.
    Free: turn, place on floor, scale (one or per axis). returns pose and scale"""
    uv=np.array(uv,float);X=np.array(X,float);c=V.mean(0); n=1 if mode=='iso' else 3
    H=V if len(V)<400 else V[np.random.default_rng(0).choice(len(V),400,False)]
    from scipy.spatial import ConvexHull
    H=V[ConvexHull(V).vertices]
    def pose(v):
        s=np.exp(v[5:5+n]); R=Ro.from_rotvec(v[:3]).as_matrix()
        q=(H-c)*s@R.T; z=-q[:,2].max()  # floor z=0, up is -z, so lowest = max z
        return s,R,np.r_[v[3:5],z]
    def pr(v,P):
        s,R,t=pose(v); Y=(((P-c)*s)@R.T+t)@Rf.T+tf; return np.c_[f*Y[:,0]/Y[:,2]+w/2,f*Y[:,1]/Y[:,2]+h/2]
    # start from plain pnp
    g,r,t,_=pnp(uv,X,w,h,f=f); R0=Rf.T@Ro.from_rotvec(r).as_matrix(); T0=Rf.T@(Ro.from_rotvec(r).apply(c)+t-tf)
    v0=np.r_[Ro.from_matrix(R0).as_rotvec(),T0[:2],np.zeros(n)]
    o=least_squares(lambda v:np.r_[(pr(v,X)-uv).ravel(),v[5:]*3],v0,loss='soft_l1',f_scale=3,x_scale=np.r_[.05,.05,.05,10,10,np.full(n,.02)])
    s,R,t=pose(o.x); return s,(R,t,c),pr(o.x,X)-uv,o.x
