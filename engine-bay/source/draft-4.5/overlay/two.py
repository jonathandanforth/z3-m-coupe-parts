import sys,pyvista as pv
# two.py out view zoom files...
o,v,z=sys.argv[1:4];F=sys.argv[4:];P=pv.Plotter(off_screen=True,window_size=(1500,560*len(F)),shape=(len(F),1),border=False)
for i,f in enumerate(F):
    P.subplot(i,0);m=pv.read(f).compute_normals(feature_angle=28,split_vertices=True);P.add_mesh(m,color='#e8c11c',ambient=.25,specular=.4,specular_power=20)
    if v=='xy':P.view_xy()
    else:P.view_vector([float(q) for q in v.split(',')],viewup=(0,0,1) if v!='0,0,1' else (0,1,0))
    P.camera.zoom(float(z))
P.screenshot(o)
