import numpy as np,pyvista as pv,trimesh,glob
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
from PIL import Image
pv.OFF_SCREEN=True;W,H=720,960;PH='private/5922b6a2-image.png'
def look(pos,tgt,roll=0):
  z=np.array(tgt,float)-pos;z/=np.linalg.norm(z);x=np.cross(z,[0,0,1]);x/=np.linalg.norm(x);y=np.cross(z,x);R=np.array([x,y,z]);return Ro.from_euler('z',roll).as_matrix()@R
def pack(pos,R,f): return np.r_[pos,Ro.from_matrix(R).as_rotvec(),f/1000]
def proj(p,X):
  X=np.atleast_2d(np.asarray(X,float));c=(X-p[:3])@Ro.from_rotvec(p[3:6]).as_matrix().T;return np.c_[W/2+p[6]*1000*c[:,0]/c[:,2],H/2+p[6]*1000*c[:,1]/c[:,2]]
def draw(p,items,scale=2,bg=True,edges=False):
  pl=pv.Plotter(window_size=(W*scale,H*scale));R=Ro.from_rotvec(p[3:6]).as_matrix()
  for m,c,o in items: pl.add_mesh(m,color=c,opacity=o,smooth_shading=False,show_edges=False)
  pl.camera.position=tuple(p[:3]);pl.camera.focal_point=tuple(p[:3]+R[2]*1000);pl.camera.up=tuple(-R[1]);pl.camera.view_angle=float(np.degrees(2*np.arctan(H/2/(p[6]*1000))));pl.camera.clipping_range=(20,6000);pl.background_color='white'
  return Image.fromarray(pl.screenshot(return_img=True))
def load(pat): return [pv.read(f) for f in sorted(glob.glob(pat))]
