import pyvista as pv,trimesh,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont
pv.OFF_SCREEN=True
z=np.load('T.npz');F=z['F'];O=z['O']
def tx(g):
  im=np.asarray(g.visual.material.baseColorTexture.convert('RGB')).astype(np.float32)/255;return pv.Texture((np.clip(im,0,1)**.6*255).astype(np.uint8))
def mk(g,v,fs=None):
  f=g.faces if fs is None else g.faces[fs];m=pv.PolyData(v,np.c_[np.full(len(f),3),f]);m.active_texture_coordinates=np.asarray(g.visual.uv,dtype=np.float32);return m
g2=list(trimesh.load('scan/scan2.glb').geometry.values())[0]
k=[-0.00978776,0.01027061,4.42345352];N=np.array([-k[0],1,-k[1]]);N/=np.linalg.norm(N);X=np.array([1,0,0.]);X-=X@N*N;X/=np.linalg.norm(X);R=np.array([X,np.cross(N,X),N])
v2=((g2.vertices*1000-[0,k[2],0])@R.T*1.0185-O)@F.T
idx2=np.load('B.npz')['idx']
g3=list(trimesh.load('scan/scan3.glb').geometry.values())[0]
# recover scan3 transform from the saved part triangles
Tc=np.load('Tc.npy');import scipy.spatial as ss
z3=np.load('reg3.npz');v3=z3['s']*(g3.vertices*1000)@z3['R'].T+z3['t'];idx3=z3['idx']
mod=pv.read(sys.argv[1]);cc=mod.cell_centers().points;rb=(np.hypot(cc[:,0]+2,cc[:,1]-4.2)<7.21)&(cc[:,2]>17.95);mod.cell_data['c']=np.where(rb[:,None],np.uint8([224,115,42]),np.uint8([91,93,97]));mod=mod.compute_normals(feature_angle=35,split_vertices=True)
c=np.array([11.,1.,8.]);S=(1000,700)
def shot(kind,d,u,g=None,v=None,ix=None):
  p=pv.Plotter(window_size=S)
  if kind=='m': p.add_mesh(mod,scalars='c',rgb=True,preference='cell',smooth_shading=True,specular=.45,specular_power=15,ambient=.2)
  else: p.add_mesh(mk(g,v,ix),texture=tx(g),lighting=False)
  p.enable_parallel_projection();d=np.array(d,float);p.camera_position=[tuple(c+300*d/np.linalg.norm(d)),tuple(c),u];p.camera.parallel_scale=53;p.background_color='white'
  return Image.fromarray(p.screenshot(return_img=True))
fr=((.35,-.3,-.9),(0,1,0));bk=((-.1,-.45,.9),(0,1,0))
I=[shot('s',*fr,g3,v3,idx3),shot('m',*fr),shot('s',*bk,g2,v2,idx2),shot('m',*bk)]
W=Image.new('RGB',(2000,1500),'white');d=ImageDraw.Draw(W);ft=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',34)
for i,(im,t) in enumerate(zip(I,('Your scan, front','Model, front (orange = rebuilt)','Your scan, back','Model, back (orange = rebuilt)'))):
  x,y=i%2*1000,i//2*750;W.paste(im,(x,y+50));d.text((x+30,y+14),t,fill='#222',font=ft)
W.save(sys.argv[2],quality=92)
