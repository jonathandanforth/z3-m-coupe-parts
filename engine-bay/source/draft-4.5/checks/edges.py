"""edges.py out az el zoom files.. : shaded view with every edge sharper than 20 degrees drawn, like the page's picture"""
import sys,pyvista as pv,numpy as np
out,az,el,z=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4])
P=pv.Plotter(off_screen=True,window_size=(1500,900));B=None
for f in sys.argv[5:]:
    f,c=(f.split(':')+['#e8c11c'])[:2];f=f if '/' in f else f'project/w/d3/light/{f}.stl';m=pv.read(f).clean(tolerance=1e-5);P.add_mesh(m,color=c,ambient=.35,diffuse=.8);P.add_mesh(m.extract_feature_edges(20,boundary_edges=False,manifold_edges=False,non_manifold_edges=False),color='k',line_width=1.2)
b=np.array(P.bounds).reshape(3,2);c=b.mean(1);a,e=np.radians(az),np.radians(el);d=np.array((np.cos(e)*np.cos(a),np.cos(e)*np.sin(a),np.sin(e)));P.camera.focal_point=c;P.camera.position=c+d*2000;P.camera.up=(0,0,1);P.enable_parallel_projection();P.camera.parallel_scale=np.linalg.norm(b[:,1]-b[:,0])/2/z;P.set_background('w');P.camera.clipping_range=(1,5000);P.screenshot(out)
