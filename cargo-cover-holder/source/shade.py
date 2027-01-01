import pyvista as pv,sys,numpy as np
pv.OFF_SCREEN=True
m=pv.read(sys.argv[1]);out=sys.argv[2]
m=m.compute_normals(feature_angle=35,split_vertices=True)
p=pv.Plotter(window_size=(2100,1500),shape=(2,3),border=False)
c=np.array(m.center)
V=[((0,0,-1),(0,1,0)),((-.3,-.5,-.9),(0,1,0)),((.45,.2,-.9),(0,1,0)),((0,0,1),(0,1,0)),((-.3,-.8,.6),(0,0,1)),((.5,.9,.6),(0,0,1))]
if len(sys.argv)>3: V=eval(sys.argv[3])
for i,(d,u) in enumerate(V):
  p.subplot(i//3,i%3);p.add_mesh(m,color='#6a6c70',smooth_shading=True,specular=.5,specular_power=18,ambient=.15)
  p.enable_parallel_projection();d=np.array(d,float);p.camera_position=[tuple(c+300*d/np.linalg.norm(d)),tuple(c),u];p.camera.parallel_scale=52 if len(sys.argv)<=4 else float(sys.argv[4])
p.screenshot(out)
