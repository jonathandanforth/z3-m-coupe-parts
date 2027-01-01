"""Overlay check: solve a photo's camera from known points of the model, then draw the model's outlines on the photo."""
import vtk,numpy as np,cv2,trimesh,glob,os,csv,json
from vtk.util.numpy_support import vtk_to_numpy
from scipy.spatial.transform import Rotation as Ro
from scipy.optimize import least_squares
from view import actor
I='interior/stl/'; D='dashboard/stl/'
def proj(p,X): # p = rotvec,pos,f,cx,cy,k1
    q=(np.atleast_2d(X)-p[3:6])@Ro.from_rotvec(p[:3]).as_matrix().T; u=q[:,:2]/q[:,2:]; r=(u**2).sum(1,keepdims=True); return u*(1+p[9]*r)*p[6]+p[7:9]
def ray(p,uv):
    u=(np.atleast_2d(uv)-p[7:9])/p[6]; v=u.copy()
    for _ in range(8): v=u/(1+p[9]*(v**2).sum(1,keepdims=True))
    d=np.c_[v,np.ones(len(v))]@Ro.from_rotvec(p[:3]).as_matrix(); return d/np.linalg.norm(d,axis=1,keepdims=True)
def solve(X,U,size,pos,look,f0=1200,free=('f',),up=(0,0,1),w=None):
    X=np.array(X,float); U=np.array(U,float); W,H=size; best=None
    z=np.array(look,float)-pos; z/=np.linalg.norm(z); x=np.cross(z,up); x/=np.linalg.norm(x); y=np.cross(z,x)
    b=np.r_[Ro.from_matrix(np.array([x,y,z])).as_rotvec(),pos,f0,W/2,H/2,0.]; k=[0,1,2,3,4,5]+([6] if 'f' in free else [])+([7,8] if 'c' in free else [])+([9] if 'k' in free else [])
    w=np.ones(len(X)) if w is None else np.array(w,float)
    def r(v): q=b.copy(); q[k]=v; return np.r_[((proj(q,X)-U)*w[:,None]).ravel(),*( [(q[7:9]-[W/2,H/2])/30] if 'c' in free else []),*([[q[9]*20]] if 'k' in free else [])]
    for ff in((f0,f0*1.5,f0*.7) if 'f' in free else (f0,)):
        v=b.copy(); v[6]=ff
        s=least_squares(r,v[k],x_scale=np.array([.05]*3+[50]*3+[100]+[10,10]+[.05])[k],loss='soft_l1',f_scale=3,max_nfev=400)
        if best is None or s.cost<best.cost: best=s
    q=b.copy(); q[k]=best.x; e=np.linalg.norm(proj(q,X)-U,axis=1); d=np.linalg.norm(X-q[3:6],axis=1); return q,e,e*d/q[6]
def mat(p): R=Ro.from_rotvec(p[:3]).as_matrix(); return R
def render(parts,p,size,lines=True):
    """parts: list of (V,F,color). returns color picture and outline mask, seen through camera p"""
    W,H=size; R=mat(p); out=[]
    def go(flat):
        r=vtk.vtkRenderer(); r.SetBackground(1,1,1) if not flat else r.SetBackground(0,0,0); w=vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.SetMultiSamples(0 if flat else 8); w.SetSize(W,H); w.AddRenderer(r)
        for i,(V,F,c) in enumerate(parts):
            if flat: c='%02x%02x%02x'%((i*67)%200+55,(i*131)%200+55,(i*29)%200+55)
            a=actor(V,F,c); 
            if flat: a.GetProperty().SetLighting(False)
            r.AddActor(a)
        k=r.GetActiveCamera(); k.SetPosition(*p[3:6]); k.SetFocalPoint(*(p[3:6]+R[2]*1000)); k.SetViewUp(*(-R[1])); k.SetViewAngle(np.degrees(2*np.arctan(H/2/p[6]))); k.SetWindowCenter(-2*(p[7]-W/2)/W,2*(p[8]-H/2)/H)
        r.RemoveAllLights()
        for d,i in(((.3,.6,1),.8),((-.8,.8,.5),.45),((.9,.7,.3),.4)):
            l=vtk.vtkLight(); l.SetPositional(0); l.SetPosition(*[1000*x for x in d]); l.SetFocalPoint(0,0,0); l.SetIntensity(i); r.AddLight(l)
        r.ResetCameraClippingRange(); w.Render()
        g=vtk.vtkWindowToImageFilter(); g.SetInput(w); g.ReadFrontBufferOff(); g.Update(); im=g.GetOutput(); z=vtk_to_numpy(im.GetPointData().GetScalars()).reshape(H,W,-1)[::-1,:,:3].copy()
        g=vtk.vtkWindowToImageFilter(); g.SetInput(w); g.SetInputBufferTypeToZBuffer(); g.ReadFrontBufferOff(); g.Update(); zz=vtk_to_numpy(g.GetOutput().GetPointData().GetScalars()).reshape(H,W)[::-1].copy(); n,f=k.GetClippingRange(); return z,n*f/(f-zz*(f-n))
    c,_=go(False); i,d=go(True)
    # outlines: part changes and creases of the depth picture
    e=np.zeros((H,W),bool); e[1:]|=(i[1:]!=i[:-1]).any(2); e[:,1:]|=(i[:,1:]!=i[:,:-1]).any(2)
    yy,xx=np.mgrid[:H,:W]; P=np.dstack([(xx-p[7])/p[6]*d,(yy-p[8])/p[6]*d,d]); a=cv2.GaussianBlur(P,(0,0),.8); gx=np.gradient(a,axis=1); gy=np.gradient(a,axis=0); n=np.cross(gx,gy); n/=np.linalg.norm(n,axis=2,keepdims=True)+1e-9
    c1=(n[1:]*n[:-1]).sum(2)<.93; c2=(n[:,1:]*n[:,:-1]).sum(2)<.93; e2=np.zeros((H,W),bool); e2[1:]|=c1; e2[:,1:]|=c2; bg=(i==0).all(2)
    return c[...,::-1],e,e2&~bg,i
def load(names):
    o=[]
    for f,c in names:
        s=trimesh.load(f); o.append((np.asarray(s.vertices),np.asarray(s.faces),c))
    return o
def named(src,want):
    C={}
    for r in csv.DictReader(open(f'{src}/parts.csv')):
        n=r['name']; k=n[5:] if src=='dashboard' and n.startswith('dash_') else n
        f=f'{src}/'+(r.get('stl') or f'stl/{n}.stl')
        if any(n.startswith(w) or k.startswith(w) for w in want) and os.path.exists(f): C[n]=(f,r['color'].lstrip('#'))
    return C
def undist(im,p):   # take the lens bend out, so that a straight-line picture of the model lies on it
    if abs(p[9])<1e-4: return im
    return cv2.undistort(im,np.array([[p[6],0,p[7]],[0,p[6],p[8]],[0,0,1.]]),np.array([p[9],0,0,0]))
def overlay(im,p,parts,fn,thin=None):
    im=undist(im,p); H,W=im.shape[:2]; c,e,e2,i=render(parts,p,(W,H)); o=im.copy(); o[e2]=(0,200,255); o[e]=(80,255,80); cv2.imwrite(fn,np.vstack([im,o,c])); return c,e
