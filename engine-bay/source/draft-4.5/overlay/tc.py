import sys,os
os.environ['DISPLAY']=':98'
import pyvista as pv
fs=sys.argv[2:];o=sys.argv[1]
p=pv.Plotter(off_screen=True,window_size=(1000*min(2,len(fs)),760*((len(fs)+1)//2)),shape=((len(fs)+1)//2,min(2,len(fs))),border=False)
for i,a in enumerate(fs):
    f,mode=a.split('@');p.subplot(i//2,i%2);m=pv.read(f);p.set_background('#30343c')
    p.add_mesh(m.compute_normals(split_vertices=True,feature_angle=28) if 's' in mode else m,color='#6a6c72',smooth_shading='s' in mode,show_edges='e' in mode,edge_color='#c08040',line_width=1,specular=.25)
    v={'t':(0,-.7,.7),'f':(0,-1,.12),'l':(.75,-.6,.35),'r':(-.6,-.6,.5),'b':(.2,.8,.5)}[mode[0]]
    c=m.center;d=520;p.camera_position=[tuple(c[k]+v[k]*d for k in range(3)),c,(0,0,1)];p.camera.view_angle=32
p.screenshot(o)
