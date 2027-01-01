"""Driver's footwell side trim: the opening for the hood release lever follows the lever's own outline, 1.8 mm wider, as one smooth curve."""
import sys; sys.path.insert(0,'work/w/build')
from base import *
from build123d import import_step
from surfmesh import fmesh
from shapely.geometry import Polygon as SP
import trimesh as TM
val=lambda s:s.is_valid if isinstance(s.is_valid,bool) else s.is_valid(); D='work/w/c13/new/'
r=import_step('work/w/c13/all/kick_panel_right.step'); k=r.solids()[0].mirror(Plane.YZ); lv=import_step('work/w/c13/all/hood_release_lever.step')
e=max([e for e in lv.edges() if e.geom_type==GeomType.BSPLINE],key=lambda e:e.length); P=SP([((e@float(t)).Y,(e@float(t)).Z) for t in np.linspace(0,1,500)[:-1]]).buffer(1.8,quad_segs=60)
c=np.array(P.exterior.coords)[:-1]; cc=np.r_[c,c[:1]]; L=np.r_[0,np.cumsum(np.hypot(*np.diff(cc,axis=0).T))]; q=np.linspace(0,L[-1],57)[:-1]; W=Wire([Edge.make_spline([Vector(600,float(np.interp(z,L,cc[:,0])),float(np.interp(z,L,cc[:,1]))) for z in q],periodic=True)])
s=k-Solid.extrude(Face(W),Vector(90,0,0)); s=max(s.solids(),key=lambda q:q.volume); print(val(s),len(s.faces()),round(s.volume))
export_step(s,D+'kick_panel.step')
for t,a in((.06,.2),(.05,.17),(.08,.25),(.1,.3)):
    m=fmesh(s,t,a); m.merge_vertices(digits_vertex=5)
    if m.is_watertight: break
m.export(D+'kick_panel.stl'); x=import_step(D+'kick_panel.step'); print(val(x),round(x.volume),m.is_watertight,round(m.volume),len(m.faces))
r=r.solids()[0]
for t,a in((.06,.2),(.05,.17),(.08,.25),(.1,.3)):
    m=fmesh(r,t,a); m.merge_vertices(digits_vertex=5)
    if m.is_watertight: break
print('right',m.is_watertight,len(m.faces),len(TM.load('work/w/c13/all/kick_panel_right.stl').faces)); m.export(D+'kick_panel_right.stl')
import shutil; shutil.copyfile('work/w/c13/all/kick_panel_right.step',D+'kick_panel_right.step')
