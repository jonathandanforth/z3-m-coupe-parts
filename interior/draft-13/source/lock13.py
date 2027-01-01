"""Ignition lock, draft 13.1, drawn from a photo of a black 1999 M Coupe with a matched camera (circles fit within 1.3 pixels, 0.9 mm). What shows in the column cover's hole are two parts:
the ring antenna, a black ring 43.5 mm across with a funnel inside, and the lock with its lighter raised ring, the 17 mm cylinder and the 11 x 4 mm key slot. That the funnel ring is the ring antenna is read from
BMW repair manual picture R61 0327 and from the room in the cover: nothing wider than about 22 mm fits behind it.
Place: hole in the lower column cover, measured by the trim parts thread on this car's photo IMG_1007, rim 6 mm behind the cover's face. Import: NL (place), LOCKP() (lock, cylinder, ring antenna)."""
import sys,numpy as np; sys.path[:0]=['work/w/build']
from build123d import *
B0=(Align.CENTER,Align.CENTER,Align.MIN)
F=np.array([250.2,1166.,669.5]); A_=np.array([-.65,.73,.22]); A_/=np.linalg.norm(A_); U_=np.cross((0,0,1),A_); U_/=np.linalg.norm(U_)
NL=Plane(origin=tuple(F),x_dir=tuple(U_),z_dir=tuple(A_)).location          # z 0 is the crest of the rim, z to the driver, y up
BK=-34.; RB=10.8                                                          # back end and radius of the lock's barrel
def rv(P): return Solid.revolve(Face(Wire.make_polygon([Vector(r,0,z) for r,z in P],close=True)),360,Axis.Z)
def big(s): return max(s.solids(),key=lambda q:q.volume)
def LOCKP():
    s=rv([(0,BK),(RB,BK),(RB,-10.5),(12.8,-9.5),(12.84,-3.),(12.55,-1.75),(9.3,-1.35),(8.9,-1.7),(8.9,-20.6),(0,-20.6)])
    s=big(s-Pos(0,0,-3.2)*Rot(0,0,40)*Pos(9.5,0,1.2)*Box(1.6,1.3,2.2))          # position mark at the upper right of the cylinder
    c=rv([(0,-20.3),(8.5,-20.3),(8.5,-1.3),(8.1,-.9),(0,-.9)]); sl=Rot(0,0,-65)
    c=big(c-Pos(0,0,-1.6)*sl*extrude(RectangleRounded(11,4.1,.4),3)-Pos(0,0,-17)*sl*extrude(RectangleRounded(9.2,2.4,.3),16))
    r=rv([(13.1,-8.5),(18.3,-8.5),(21.9,-3.5),(21.75,0),(18.9,0),(18.5,-.6),(13.3,-3.2),(13.1,-3.2)])
    e=[q for q in r.edges() if abs(q.center().Z)<.01 and abs(q.bounding_box().min.Z)<.01]; r=big(r.fillet(1.1,[max(e,key=lambda q:q.radius)]))
    p=Rot(0,0,150)*(Pos(17.2,0,-20)*extrude(RectangleRounded(7.2,11,1.),14)-Pos(17.2,0,-21)*extrude(RectangleRounded(5.,8.8,.6),8))        # plug housing at the back of the ring, open to the front of the car
    r=big(r+(p-Pos(0,0,-30)*Cylinder(13.1,60)-rv([(0,-3.2),(13.3,-3.2),(18.5,-.6),(18.5,9),(0,9)]))); return s,c,r
if __name__=='__main__':
    for n,s in zip(('ignition_lock','ignition_lock_cylinder','ignition_ring_antenna'),LOCKP()): print(n,s.is_valid,round(s.volume/1e3,2)); export_step(NL*s,f'work/w/c13/st_{n}.step'); export_stl(NL*s,f'work/w/c13/st_{n}.stl',.03,.15)
