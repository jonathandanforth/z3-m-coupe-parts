import sys,glob,trimesh,numpy as np; sys.path[:0]=['../texture-library','../texture-tiles/source']
import pyvista as pv; import importlib.util as iu
s=iu.spec_from_file_location('p2','../texture-library/source/plate.py'); P=iu.module_from_spec(s); s.loader.exec_module(P)
pv.OFF_SCREEN=True; p=pv.Plotter(window_size=(1200,1200)); p.set_background('#e4e4e1'); al=[]
for k,(x,y) in P.POS.items():
    f=glob.glob(f'../texture-library/stl/{P.FILES[k]}.stl')[0]; t=trimesh.load(f); c=t.bounds.mean(0); m=pv.read(f).translate((x-c[0],y-c[1],0)).compute_normals(cell_normals=True,point_normals=False,auto_orient_normals=False,consistent_normals=False)
    N=m['Normals']; L=np.array([-.75,-.45,.48]); q=.13+.5*np.clip(N@L/np.linalg.norm(L),0,1)+.08*np.clip(N[:,2],0,1); m['c']=(255*np.clip(q,0,1)[:,None]*np.array([.96,.98,1.02])).astype(np.uint8); p.add_mesh(m,scalars='c',rgb=True,lighting=False)
    al.append(t.apply_translation((x-c[0],y-c[1],0)))
p.add_mesh(pv.Box((0,256,0,256,-2,-.05)),color='#b9b6a4',lighting=False)
p.camera_position=[(128,-190,350),(128,124,0),(0,0,1)]; p.screenshot('o/plate.png'); trimesh.util.concatenate(al).export('o/all.stl')
