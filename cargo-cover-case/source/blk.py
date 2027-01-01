import numpy as np,cv2,sys,vtk
from scipy.optimize import least_squares
src=open('trim-parts/source/draft-4/ovt.py').read();exec(src)
K1=(2397-2380.5)/166.;fy=lambda z:2380.5+(788-z)*K1
P='trim-parts/compare/draft-4/luggage-cover-before-and-now.png'
im=cv2.imread(P);im=im[552:1104]
pts=[((-389,fy(622),622),(1383,1057)),((389,fy(622),622),(373,1080)),((540.5,fy(756),756),(145,912)),((-540.5,fy(756),756),(1622,880)),
((-157.3,fy(692),692),(1078,970)),((-360.7,fy(692),692),(1360,967)),((-259,fy(728.7),728.7),(1220,921)),((-259,fy(655.3),655.3),(1218,1019)),
((393,fy(712.8)+2,712.8),(337,962)),((138,fy(712.8)+2,712.8),(687,958)),((265.5,fy(773.8)+2,773.8),(510,887)),((265.5,fy(651.8)+2,651.8),(522,1040)),
((620,2284,833),(60,770)),((-620,2284,833),(1709,718)),((535,2278,828),(173,777)),((-535,2278,828),(1588,734)),((435,2184,870),(321,675)),((-435,2184,870),(1446,639))]
X=[a for a,b in pts];uv=[(b[0],b[1]-552) for a,b in pts];h,w=im.shape[:2]
def pr(v,X):
  Y=Ro.from_rotvec(v[:3]).apply(X)+v[3:6];return np.c_[v[6]*1000*Y[:,0]/Y[:,2]+v[7],v[6]*1000*Y[:,1]/Y[:,2]+v[8]]
f,r,t,e=pnp(uv,X,w,h);best=None
o=least_squares(lambda v:(pr(v,X)-uv).ravel(),np.r_[r,t,f/1000,w/2,h/2],loss='soft_l1',f_scale=3,x_scale=[.05,.05,.05,20,20,20,.05,50,50]);v=o.x
print('px err',np.abs(pr(v,X)-uv).max(1).round(1),v[6:].round(1));C=-Ro.from_rotvec(v[:3]).as_matrix().T@v[3:6];print('cam',C.round(0))
import pyvista as pv
pv.OFF_SCREEN=True;R=Ro.from_rotvec(v[:3]).as_matrix()
def ren(ms,s=2):
  pl=pv.Plotter(window_size=(w*s,h*s))
  for m,c in ms: pl.add_mesh(pv.read(m),color=c)
  c=pl.camera;c.position=tuple(C);c.focal_point=tuple(C+R[2]*1000);c.up=tuple(-R[1]);c.view_angle=float(np.degrees(2*np.arctan(h/2/(v[6]*1000))));c.clipping_range=(20,6000);pl.background_color='white'
  pl.camera.SetWindowCenter(-2*(v[7]-w/2)/w,2*(v[8]-h/2)/h);return pl.screenshot(return_img=True)[:,:,::-1]
N='project/w/case/out/cargo_cover_case'
ms=[(N+'.stl','#c0c0a0'),(N+'_end_left.stl','#4060a0'),(N+'_end_right.stl','#4060a0'),(N+'_bracket_right.stl','#90c0b0'),(N+'_bracket_left.stl','#90c0b0'),('trim-parts/car/trim_amplifier_cover.stl','#909090'),('trim-parts/car/trim_subwoofer_cover.stl','#909090'),('trim-parts/car/trim_luggage_cover_lip.stl','#a08060')]
nb=pv.read('trim-parts/car/trim_luggage_net_bar.stl');nb.translate((0,-26,-5),inplace=True);nb.save('work/nb.stl');ms.append(('work/nb.stl','#333333'))
g=ren(ms);o2=cv2.dilate(cv2.Canny(g,30,80),np.ones((2,2)))>0
ph=cv2.resize(cv2.imread(P)[0:552],(w*2,h*2),interpolation=cv2.INTER_CUBIC);ph=cv2.resize(im,(w*2,h*2));q=ph.copy();q[o2]=(40,40,255)
a=np.concatenate([np.concatenate([q[100:620,0:900],q[20:540,2700:3528][:,:828]],1),np.concatenate([g[100:620,0:900],g[20:540,2700:3528]],1)],0);cv2.imwrite('blk.png',a)
