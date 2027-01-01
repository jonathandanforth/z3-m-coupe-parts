import numpy as np,pyvista as pv,cv2,trimesh
import vtk;vtk.vtkObject.GlobalWarningDisplayOff();pv.OFF_SCREEN=True
from loc import f,F
from vis import OUT
from ed import C,rs
from matplotlib.path import Path
import scipy.spatial as SS
from fa import P as AP,z as az
from asm import px
# photo draped on each piece, moved to where it belongs
im=cv2.imread('rect.png')[:,:,::-1];im=(np.clip(im/255*2.0,0,1)**.6*255).astype('u1');T=pv.numpy_to_texture(im)
def drape(n):
    P=np.array(OUT[n],float);s=1.
    lo,hi=P.min(0),P.max(0);x,y=np.meshgrid(np.arange(lo[0],hi[0],s),np.arange(lo[1],hi[1],s));q=np.c_[x.ravel(),y.ravel()];q=q[Path(P).contains_points(q,radius=-.2)]
    B=np.vstack([np.linspace(a,b,max(2,int(np.linalg.norm(b-a))),endpoint=False) for a,b in zip(P,np.roll(P,-1,0))]);q=np.vstack([B,q])
    if n=='A':
        from scipy.interpolate import griddata
        inner=np.array([(33,11),(40,15),(50,19.6),(62,23.4),(80,24.7),(97.5,24.3),(110,39),(100,52),(88,67),(75,76),(60,82),(45,84.5),(30,85),(25,80)],float);iz=np.array([2,2,2,2,2,2,2,2,2,3,3,3,4,3.])
        z=griddata(np.vstack([AP,inner,[[60,50],[80,40],[45,40],[70,60]]]),np.r_[az,iz,1.5,1.5,1.5,1.5],q,method='linear');z=np.where(np.isfinite(z),z,2)
        p3=np.c_[px(q,z),z]
    else: 
        from asm import lift;p3=lift(n,q)
    t=SS.Delaunay(q).simplices;t=t[Path(P).contains_points(q[t].mean(1))]
    m=pv.PolyData(f(n,p3),np.c_[np.full(len(t),3),t].ravel());m.active_texture_coordinates=np.c_[q[:,0]/250,1-q[:,1]/180];return m
D={n:drape(n) for n in 'EBCDA'}
c=pv.read('cover_local.stl')
def shot(ms,d,u,ctr=(48,-80,-20),L=95):
    pl=pv.Plotter(window_size=(900,900))
    for m,k in ms: pl.add_mesh(m,**k)
    pl.enable_parallel_projection();pl.camera.focal_point=ctr;pl.camera.position=tuple(np.array(ctr)+np.array(d)*300.);pl.camera.up=u;pl.camera.parallel_scale=L;pl.camera.clipping_range=(1,900)
    i=pl.screenshot(None,return_img=True);pl.close();return i
k1=dict(color='#5a5e64',smooth_shading=True,split_sharp_edges=True,specular=.3)
V_=[((0,0,-1),(-1,0,0)),((-.75,-.1,-.65),(0,0,1)),((.3,.75,-.6),(0,0,1))]
rows=[]
for dr in (0,1): rows.append(np.concatenate([shot([(m,dict(texture=T,lighting=False)) for m in D.values()] if dr==0 else [(c,k1)],d,u) for d,u in V_],1))
cv2.imwrite('cmp1.png',np.concatenate(rows,0)[...,::-1])
