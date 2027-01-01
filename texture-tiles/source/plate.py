import sys,glob,trimesh,numpy as np; sys.path.insert(0,'../texture-tiles/source')
import pyvista as pv; from make_print import POS
pv.OFF_SCREEN=True; p=pv.Plotter(window_size=(1200,1200),off_screen=True); p.set_background('#e4e4e1')
al=[]
for n,(x,y) in POS.items():
    m=pv.read(glob.glob(f'pv/t{n:02d}_*')[0]).translate((x,y,0)); m=m.compute_normals(cell_normals=True,point_normals=False,auto_orient_normals=False,consistent_normals=False)
    N=m['Normals']; L=np.array([-.75,-.45,.48]); s=.13+.5*np.clip(N@L/np.linalg.norm(L),0,1)+.08*np.clip(N[:,2],0,1); m.cell_data['c']=(255*np.clip(s,0,1)[:,None]*np.array([.96,.98,1.02])).astype(np.uint8); p.add_mesh(m,scalars='c',rgb=True,lighting=False)
    al.append(trimesh.load(glob.glob(f'pr/t{n:02d}_*')[0]).apply_translation((x,y,0)))
p.add_mesh(pv.Box((0,256,0,256,-2,-.05)),color='#b9b6a4',lighting=False)
p.camera_position=[(128,-150,330),(128,124,0),(0,0,1)]; p.camera.zoom(1.0); p.screenshot('plate.png')
trimesh.util.concatenate(al).export('all.stl')
