# render the cabin with a photo's camera; outline over the photo; 3D point under a pixel
import numpy as np,pickle,pyvista as pv,cv2,os,sys,vtk
from PIL import Image,ImageDraw
pv.OFF_SCREEN=True
U=''
def load(extra=(),hide=(),only=None):
    A=[(n,m,c) for n,m,c in pickle.load(open(os.environ.get('BPKL','work/w/d11/B.pkl'),'rb'))]
    for f in extra:
        for n,m in pickle.load(open(f'work/w/d11/{f}.pkl','rb')).items(): A.append((f'{f}|{n}',m,'#4a4a4c'))
    o=[a for a in A if not any(a[0].startswith(h) for h in hide)]
    return [a for a in o if only is None or any(a[0].startswith(k) for k in only)]
class Cam:                                   # car mm -> pixels: K (R (P-C)), k1 radial
    def __init__(s,rv,C,f,W,H,cx=None,cy=None,k1=0.): s.rv=np.array(rv,float); s.C=np.array(C,float); s.f=float(f); s.W=W; s.H=H; s.cx=W/2 if cx is None else cx; s.cy=H/2 if cy is None else cy; s.k1=float(k1); s.R=cv2.Rodrigues(s.rv)[0]
    def pj(s,P):
        q=(np.atleast_2d(P)-s.C)@s.R.T; x=q[:,:2]/q[:,2:]; r=(x**2).sum(1,keepdims=True); return x*(1+s.k1*r)*s.f+[s.cx,s.cy]
    def ray(s,uv):
        x=(np.atleast_2d(uv)-[s.cx,s.cy])/s.f; y=x.copy()
        for _ in range(8): y=x/(1+s.k1*(y**2).sum(1,keepdims=True))
        d=np.c_[y,np.ones(len(y))]@s.R; return d
    def save(s,p): np.savez(p,rv=s.rv,C=s.C,f=s.f,W=s.W,H=s.H,cx=s.cx,cy=s.cy,k1=s.k1)
def camload(p): z=np.load(p); return Cam(z['rv'],z['C'],z['f'],int(z['W']),int(z['H']),float(z['cx']),float(z['cy']),float(z['k1']))
def look(C,T,f,W,H,up=(0,0,1)):               # first guess from eye and target
    C=np.array(C,float); z=np.array(T,float)-C; z/=np.linalg.norm(z); x=np.cross(z,up); x/=np.linalg.norm(x); y=np.cross(z,x); R=np.array([x,y,z]); return Cam(cv2.Rodrigues(R)[0].ravel(),C,f,W,H)
_BG='#c9cdd2'
class Scene:
    def __init__(s,parts,lights='three lights'):
        s.P=pv.Plotter(window_size=(800,600),lighting=lights); s.P.set_background(_BG); s.parts=parts; s.a=[]
        for n,m,c in parts:
            if len(m.faces)==0: continue
            k=pv.wrap(m); s.a.append((n,s.P.add_mesh(k,color=c if len(str(c))<8 else str(c)[:7],smooth_shading=True,split_sharp_edges=True,specular=.2),c))
    def cam(s,c,scale):                         # renders without distortion, principal point by window center
        W,H=int(c.W*scale),int(c.H*scale); s.P.window_size=(W,H); k=s.P.camera; k.position=c.C; k.focal_point=c.C+c.R[2]*1000; k.up=-c.R[1]; k.view_angle=float(np.degrees(2*np.arctan(c.H/2/c.f)))
        wc=(-2*(c.cx-c.W/2)/c.W,2*(c.cy-c.H/2)/c.H); k.SetWindowCenter(*wc); k.clipping_range=(30,9000); s.c=c; s.sc=scale
    def _shot(s): s.P.render(); return np.array(s.P.screenshot(None,return_img=True))[:,:,:3]
    def rgb(s,c,scale=.6): s.cam(c,scale); return s._shot()
    def depth(s): 
        z=s.P.get_image_depth(fill_value=np.nan); return -np.asarray(z)
    def ids(s):
        for i,(n,a,c) in enumerate(s.a): p=a.prop; p.lighting=False; j=i+1; a.prop.color=((j&255)/255,(j>>8)/255,0.); a.prop.interpolation='flat'
        s.P.set_background('black'); aa=s.P.render_window.GetMultiSamples(); s.P.render_window.SetMultiSamples(0); o=s._shot().astype(int); s.P.set_background(_BG); s.P.render_window.SetMultiSamples(aa)
        for n,a,c in s.a: a.prop.lighting=True; a.prop.color=c; a.prop.interpolation='phong'
        return o[:,:,0]+256*o[:,:,1]
def dist(img,c,sc):                          # move a straight render to the photo's lens
    if abs(c.k1)<1e-9: return img
    h,w=img.shape[:2]; v,u=np.mgrid[0:h,0:w]; x=np.stack([(u/sc-c.cx)/c.f,(v/sc-c.cy)/c.f],-1); y=x.copy()
    for _ in range(8): y=x/(1+c.k1*(y**2).sum(-1,keepdims=True))
    m=(y*c.f+[c.cx,c.cy])*sc; return cv2.remap(img,m[...,0].astype(np.float32),m[...,1].astype(np.float32),cv2.INTER_NEAREST if img.ndim==2 else cv2.INTER_LINEAR)
def lines(dep,idm,c,sc):
    d=np.nan_to_num(dep,nan=9e3).astype(np.float32); g=np.zeros(d.shape,bool)
    for ax in(0,1):
        a=np.roll(d,1,ax); b=np.roll(d,-1,ax); g|=np.abs(a+b-2*d)>np.maximum(4,.012*d)         # steps and folds in depth
    e=(idm!=np.roll(idm,1,0))|(idm!=np.roll(idm,1,1)); return g|e,e
def over(photo,ln,col=(255,40,200)):
    o=photo.copy(); o[ln]=col; return o
def photo(n):
    import glob; p=glob.glob(U+n+'*') if not os.path.exists(n) else [n]; return np.array(Image.open(p[0]).convert('RGB'))
def pick(c,dep,uv,sc):                        # 3D point of the model under render pixel (photo px units)
    uv=np.atleast_2d(uv).astype(float); o=[]
    for u in uv:
        x,y=(u*sc).astype(int); w=dep[max(0,y-1):y+2,max(0,x-1):x+2]; z=np.nanmin(w) if np.isfinite(w).any() else np.nan; q=c.ray(u)[0]; o.append(c.C+q*z)   # ray has unit depth
    return np.array(o)
def solve(c,X,uv,w=None,f=None,k1=False,fpr=.1):
    from scipy.optimize import least_squares
    X=np.array(X,float); uv=np.array(uv,float); w=np.ones(len(X)) if w is None else np.array(w,float); f0=f or c.f
    def mk(x): return Cam(x[:3],x[3:6]*100,np.exp(x[6])*f0,c.W,c.H,c.cx,c.cy,x[7] if k1 else c.k1)
    def r(x): e=(mk(x).pj(X)-uv)/w[:,None]; return np.r_[e.ravel(),x[6]/fpr*3,x[7]/.05]
    s=least_squares(r,np.r_[c.rv,c.C/100,np.log(c.f/f0),c.k1],loss='soft_l1',f_scale=6,max_nfev=400); q=mk(s.x); return q,np.linalg.norm(q.pj(X)-uv,axis=1)
