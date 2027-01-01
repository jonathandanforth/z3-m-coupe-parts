# draft 13.2: trim under the steering column with one clean opening. The round notch for the old place of the ignition lock is gone, the edge beside the covers stands 4 to 5 mm further off.
import sys,os,re; sys.path.insert(0,'work/w/build')
from build123d import *; import numpy as np
from scipy.interpolate import PchipInterpolator as _PC
src=open('work/w/build/lining.py').read(); a=src.index('KP={152'); b=src.index('_m=len(REG); import controls')
exec(src[a:b])
import controls as CT
ax=Plane(origin=tuple(CT.c0),x_dir=(-1,0,0),z_dir=tuple((CT.c1-CT.c0).normalized())).location; B=(Align.CENTER,Align.CENTER,Align.MIN)
W=float(os.environ.get('W','14'))      # the tunnel side of the opening moves out by W; the door side stays
def rr(w,h,r,d): return extrude(Pos(W/2,0)*RectangleRounded(w+W,h,r),d)
kn=kn-ax*(Pos(0,-7,-3)*rr(164,150,44,64)+Pos(0,-16,60)*rr(164,166,44,220)+Pos(0,0,-260)*Cylinder(33,270,align=B))
one=lambda s:max(s.solids(),key=lambda q:q.volume)
kn=one(kn); kn=one(kn-__import__('consoleside').beside(1))
rd=lambda n:import_step(os.path.realpath(f'work/w/c13/all/{n}.step')).solids()
for c in [max(rd('console_shell'),key=lambda q:q.volume)]+list(rd('bracket_driver')):
    for d in(0,1.): kn=one(kn-Pos(d,0,0)*c)
from surfmesh import fmesh
m=fmesh(kn,.1,.3); print(kn.is_valid,m.is_watertight,len(kn.faces()),round(m.volume),kn.bounding_box())
export_step(kn,'work/w/c13/new/knee_panel.step'); m.export('work/w/c13/new/knee_panel.stl')
