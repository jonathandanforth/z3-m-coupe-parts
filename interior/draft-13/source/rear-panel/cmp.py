import numpy as np,trimesh,math,sys; from raw import H,X,U
TH=math.radians(32); R=np.array([[1,0,0],[0,-math.cos(TH),-math.sin(TH)],[0,0,0]]); ex=np.array([1,0,0]); eu=np.array([0,-math.cos(TH),math.sin(TH)]); en=np.cross(ex,eu)
E=np.c_[ex,np.array([0,0,0]),en]
import importlib
# LP: x_dir=(1,0,0), z_dir=(0,-cos,sin) -> y_dir = z x x
z=np.array([0,-math.cos(TH),math.sin(TH)]); y=np.cross(z,ex); o=np.array([0,2095.,620.])
x_,u_=np.meshgrid(X,U); ok=np.isfinite(H)&(H>-20); P=o+x_[ok][:,None]*ex+u_[ok][:,None]*y+H[ok][:,None]*z
for d in('work/w/c13/all/','work/w/c13/new/'):
    m=trimesh.util.concatenate([trimesh.load(d+n+'.stl') for n in('trim_storage_box','trim_storage_box_cover')]); i=np.random.default_rng(0).choice(len(P),9000,False); q,dd,_=trimesh.proximity.closest_point(m,P[i]); g=dd<15
    print(d,'points',g.sum(),'median %.2f p90 %.2f p98 %.2f rms %.2f'%(*np.percentile(dd[g],[50,90,98]),np.sqrt((dd[g]**2).mean())))
