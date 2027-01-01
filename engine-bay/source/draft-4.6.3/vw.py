"""vw.py out.png 'pos;focal;angle' name[:color[:op]] ...   names: path or working-set part (local axes; work/p463/stl first)"""
import sys,os;sys.path[:0]=['work','project/w/s3']
os.environ['DISPLAY']=':98'
import trimesh,pyvista as pv
from lo import lo
p=pv.Plotter(off_screen=True,window_size=(1400,1000))
for a in sys.argv[3:]:
    n,c,o=(a.split(':')+['#a9adb2','1'][len(a.split(':'))-1:])[:3]
    f='work/p463/stl/%s.stl'%n
    t=trimesh.load(n) if n[0]=='/' else trimesh.load(f) if os.path.exists(f) else lo(n)
    p.add_mesh(pv.wrap(t),color=c,opacity=float(o))
e=lambda s:tuple(float(x) for x in s.split(','))
P,F,A=sys.argv[2].split(';');p.camera_position=[e(P),e(F),(0,0,1)];p.camera.view_angle=float(A);p.screenshot(sys.argv[1])
