import sys,os
os.environ['DISPLAY']=':98'
import pyvista as pv
C='project/w/cad3/out/';D='project/w/d3/stl/'
p=pv.Plotter(off_screen=True,window_size=(1500,1000),shape=(1,2))
def add(n,c,o=1,q=C):p.add_mesh(pv.read(q+n+'.stl'),color=c,opacity=o,smooth_shading=False)
p.subplot(0,0)
for n,c in(('washer-tank','#e4ead6'),('washer-level-switch','#666a70'),('washer-level-grommet','#883333')):add(n,c)
for n in('washer-hose-main','washer-hose-rear','washer-pump','washer-hose-guard'):add(n,'#4477aa',1,D)
p.camera_position=[(150,-120,420),(-380,-190,590),(0,0,1)];p.camera.view_angle=22
p.subplot(0,1);add('washer-tank','#e4ead6',.25)
for n,c in(('washer-level-switch','#666a70'),('washer-level-grommet','#883333')):add(n,c)
p.camera_position=[(-200,-420,640),(-385,-199,570),(0,0,1)];p.camera.view_angle=22
p.screenshot('work/lsw.png')
