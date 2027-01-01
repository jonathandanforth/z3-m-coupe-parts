"""Door parts through the photo's camera, beside the photo and its edges laid over it. Private check only. python over.py OUT new|old x0,y0,x1,y1"""
import sys, os, numpy as np, cv2, trimesh, pyvista as pv
from scipy.spatial.transform import Rotation as R
pv.OFF_SCREEN=True
k=np.load('work/w/build/yellow_door_camera2.npz'); Rk=R.from_rotvec(k['rv']).as_matrix(); C=k['C']; f,cx,cy=(float(k[a]) for a in('f','cx','cy')); im=cv2.imread('work/w/d11/L.jpg'); Hh,Ww=im.shape[:2]
out,which,bx=sys.argv[1:4]; x0,y0,x1,y1=map(int,bx.split(','))
COL=dict(door_panel_main='#6d7077',door_molding='#8b8f98',door_insert_front='#7c6f66',door_insert_rear='#7c6f66',door_map_pocket='#4a4c52',door_panel_upper='#74777f',door_tweeter_grille='#55575d',door_grab_handle='#5d5f66',door_handle_bezel='#565860',door_handle_inner='#b9bdc4',mirror_switch='#44464b')
p=pv.Plotter(off_screen=True,window_size=(Ww*2,Hh*2)); p.set_background('white')
for n,c in COL.items():
    q=f'work/w/c13/new/{n}.stl'; q=q if which=='new' and os.path.exists(q) else (f'work/w/c13/out136/{n}.stl' if os.path.exists(f'work/w/c13/out136/{n}.stl') else f'work/w/c13/all/{n}.stl')
    m=trimesh.load(q); v=np.array(m.vertices); v[:,1]=1820+(v[:,1]-1820)/1.0147       # the photo's camera belongs to the unstretched drawing
    p.add_mesh(pv.make_tri_mesh(v,m.faces),color=c,specular=.2,smooth_shading=False)
fwd=Rk.T@[0,0,1]; up=-(Rk.T@[0,1,0]); p.camera.position=C; p.camera.focal_point=C+fwd*1000; p.camera.up=up; p.camera.view_angle=2*np.degrees(np.arctan(Hh/2/f)); p.camera.SetWindowCenter(-2*(cx-Ww/2)/Ww,2*(cy-Hh/2)/Hh); p.camera.clipping_range=(50,6000)
a=p.screenshot(None,return_img=True)[:,:,::-1]; a=cv2.resize(a,(Ww,Hh),interpolation=cv2.INTER_AREA)
e=cv2.Canny(cv2.resize(p.screenshot(None,return_img=True)[:,:,::-1],(Ww*2,Hh*2)),40,110)
s=max(1,int(1100/(x1-x0))); g=lambda q:cv2.resize(q[y0:y1,x0:x1],None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
ph=(255*(im/255.)**.55).astype(np.uint8); P,A=g(ph),g(a); E=cv2.resize(e[2*y0:2*y1,2*x0:2*x1],(P.shape[1],P.shape[0]),interpolation=cv2.INTER_AREA); O=P.copy(); O[E>60]=(60,60,255)
r=np.hstack([O,A]); r=cv2.resize(r,None,fx=min(1,1900/r.shape[1]),fy=min(1,1900/r.shape[1]),interpolation=cv2.INTER_AREA); cv2.imwrite(out,r); print(r.shape)
