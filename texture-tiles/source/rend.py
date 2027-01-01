import pyvista as pv, glob, sys, numpy as np
pv.OFF_SCREEN=True
d,out,z=sys.argv[1],sys.argv[2],float(sys.argv[3]); S=int(sys.argv[4])
names=['1 Plain','2 Fine grain','3 Coarse grain','4 Leather','5 Ribs','6 Plain','7 Satin (ironed)','8 Rings','9 Maze','10 Leather','11 Weave','12 Diamond','13 Pebble (plate side)','13 back','4 back']
fs=sorted(glob.glob(d+'/*.stl')); sel=[int(x)-1 for x in sys.argv[5].split(',')] if len(sys.argv)>5 else range(15)
cols=min(5,len(sel)); rows=-(-len(sel)//cols)
p=pv.Plotter(shape=(rows,cols),window_size=(cols*S,rows*S),border=False)
nz=lambda a:np.array(a,float)/np.linalg.norm(a)
for q,i in enumerate(sel):
    p.subplot(q//cols,q%cols); p.set_background('#dcdcd9')
    back=i>=13; f=fs[i] if not back else fs[12 if i==13 else 3]
    m=pv.read(f)
    if '_out' in f: m=m.rotate_x(-90)
    if back: m=m.rotate_y(180)
    m=m.compute_normals(cell_normals=True,point_normals=False,auto_orient_normals=False,consistent_normals=False)
    n=m.cell_data['Normals']; V=nz([.15,-.35,1]); s=.10*np.ones(len(n)); sp=0
    for L,k in ((nz([-.8,.5,.33]),.62),(nz([.3,-.5,.9]),.13)):
        s+=k*np.clip(n@L,0,1)*.62; h=nz(L+V); sp=sp+k*.45*np.clip(n@h,0,1)**14
    c=np.clip((s+sp)[:,None]*np.array([.96,.98,1.03]),0,1)
    m.cell_data['c']=(255*c**.8).astype(np.uint8); ctr=np.array(m.center)
    p.add_mesh(m,scalars='c',rgb=True,lighting=False)
    p.camera_position=[ctr+[14,-34,92],ctr,(0,1,0)]; p.camera.zoom(z)
    p.add_text(names[i],font_size=max(9,S//40),color='black')
p.screenshot(out)
