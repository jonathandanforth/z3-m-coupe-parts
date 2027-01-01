import pyvista as pv, glob, sys, numpy as np
pv.OFF_SCREEN=True
d,out,S,sel,views=sys.argv[1],sys.argv[2],int(sys.argv[3]),[int(x) for x in sys.argv[4].split(',')],sys.argv[5].split(',')
CAM=dict(side=((10,-100,22),(0,0,1),'handle'),top=((0,-45,95),(0,1,0),'handle'),lid=((8,-70,75),(0,0,1),'lid'),under=((0,20,-100),(0,1,0),'lid'),underh=((0,20,-100),(0,1,0),'handle'),low=((60,-80,-25),(0,0,1),'handle'))
nz=lambda a:np.array(a,float)/np.linalg.norm(a)
p=pv.Plotter(shape=(len(views),len(sel)),window_size=(len(sel)*S,len(views)*S),border=False)
for r,vw in enumerate(views):
  for c,n in enumerate(sel):
    p.subplot(r,c); p.set_background('#dcdcd9'); o,up,kind=CAM[vw]; f=glob.glob(f'{d}/s{n}_*_{kind}.stl')[0]
    m=pv.read(f).compute_normals(cell_normals=True,point_normals=False,auto_orient_normals=False,consistent_normals=False); N=m['Normals']
    V=nz(o); u=nz(np.array(up)-np.dot(up,V)*V); R=np.cross(u,V); s=.09*np.ones(len(N)); sp=0
    for L,k in ((nz(-.75*R+.5*u+.42*V),.42),(nz(.6*R-.1*u+.7*V),.12)):
        s+=k*np.clip(N@L,0,1); sp=sp+k*.5*np.clip(N@nz(L+V),0,1)**16
    m['c']=(255*np.clip((s+sp)[:,None]*[.96,.98,1.03],0,1)**.8).astype(np.uint8); ctr=np.array(m.center)
    p.add_mesh(m,scalars='c',rgb=True,lighting=False); p.camera_position=[ctr+np.array(o),ctr,up]; p.camera.zoom(1.05 if kind=='handle' else 1.15)
    if r==0: p.add_text(f'{n} '+f.split('_')[1],font_size=10,color='black')
p.screenshot(out)
