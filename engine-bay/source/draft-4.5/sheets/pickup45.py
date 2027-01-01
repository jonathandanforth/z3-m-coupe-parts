"""oil pickup for the corrected oil pan: same start at the pump, strainer now in the deep part on the car's left; and the drain plug's new place"""
import sys;sys.path[:0]=['project/w/cad3','project/w/cad3/sheets','project/w/s2','work']
import numpy as np,trimesh,cadquery as cq
from sdfkit import *
from p3_za import tube
D='project/w/d3/stl/'
old=trimesh.load(D+'oil-pickup.stl')
def ctr(y):
    s=old.section((0,1,0),(0,y,0));o=max(s.discrete,key=lambda a:np.ptp(a[:,0]));return np.array(((o[:,0].min()+o[:,0].max())/2,y,(o[:,2].min()+o[:,2].max())/2))
E_=np.array((96.,254.,204.))                                    # middle of the strainer's lower rim, 9 mm above the inside of the floor
P=[ctr(-95),ctr(-40),ctr(30),ctr(85),np.array((84.,150.,248.)),np.array((92.,215.,243.)),np.array((96.,246.,232.)),E_+(0,0,20)]
w=tube(P,9.4,8.)
s=cq.Workplane('XZ').polyline([(8,20.5),(9.6,20.5),(12,17.5),(33,11),(34,0),(32.4,0),(31.6,9.6),(10.6,15.6),(8,17.6)]).close().revolve(360,(0,0,0),(0,1,0)).translate(tuple(E_))
m=cq.Workplane('XY').circle(32.8).extrude(1.2).cut(cq.Workplane('XY').pushPoints([(i*7.,j*7.) for i in range(-4,5) for j in range(-4,5) if i*i+j*j<17]).circle(2.2).extrude(3)).translate(tuple(E_+(0,0,1.4)))
new=w.union(s).union(m);cq.exporters.export(new,'work/pu.stl',tolerance=.05,angularTolerance=.12)
k=man(trimesh.load('work/pu.stl'))
head=man(old)-M.Manifold.cube((600,900,600)).translate((-300,-92.,0))
k=k+head;t=big(unman(k));print(t.is_watertight,t.bounds.round(0).tolist(),len(unman(k).split()));save(t,'oil-pickup',14000,fine=40000)
d=np.load('work/drain.npy');q=trimesh.load(D+'oil-drain-plug.stl');b=q.bounds;A=np.radians(4-2.27)*0
import os
if not os.path.exists('work/plug_old.stl'):q.export('work/plug_old.stl')
q=trimesh.load('work/plug_old.stl');c=np.array((10.,272.2,161.4));R=trimesh.transformations.rotation_matrix(np.radians(2.27),(1,0,0),c);q.apply_transform(R);q.apply_translation(d-c+np.array((0,0,.0)))
print('plug',q.bounds.round(1).tolist(),q.is_watertight);save(q,'oil-drain-plug',8000,fine=20000)
