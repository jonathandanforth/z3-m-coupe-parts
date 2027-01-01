"""Ignition key, placed in the lock of interior draft 12."""
from lib import *
import trimesh,numpy as np
KEYO=(256,0,0)
def keyframe(w): return w  # filled in below
KS="photo of the BMW key and parts diagram 00036281 item 14 (key with light, battery cover 51218201225); head about 36 mm, blade standard"
def headsolid(e=0,h=10.4):
    return (cq.Workplane('XY',origin=(0,0,-h/2)).moveTo(-9+e,-15).threePointArc((-15.5+e,-11),(-17+e,-3)).lineTo(-14.5+e,11).threePointArc((-11,17.5-e),(-4,19.5-e)).lineTo(4,19.5-e).threePointArc((11,17.5-e),(14.5-e,11)).lineTo(17-e,-3).threePointArc((15.5-e,-11),(9-e,-15)).close().extrude(h))
def kp(w): return at(w,KC,KN,KX)
_c=trimesh.load('interior/stl/ignition_lock_cylinder.stl'); 
_I,_v=np.linalg.eigh(_c.moment_inertia); _i=int(np.argmax([abs(_I[k]-np.delete(_I,k).mean())/_I[k] for k in range(3)])); AXV=_v[:,_i]
print('inertia',_I,_c.bounds)
if AXV[1]<0: AXV=-AXV   # points at the driver
CEN=_c.vertices.mean(0); FACE=float((_c.vertices@AXV).max()-CEN@AXV)
KC=tuple(CEN+AXV*(FACE+17.5)) # local +y is the way out of the lock, so the blade (-y) goes in
_n=np.array((0,0,1.))-AXV*AXV[2]; _n/=np.linalg.norm(_n); KN=tuple(_n); KX=tuple(np.cross(AXV,_n))
@part('trim_ignition_key','Ignition key','Cabin details','one','#17181a','plastic','detailed','f_key',KS,'in the ignition lock','key-battery-cover','','51218201225')
def key():
    k=headsolid().edges('>Z or <Z').fillet(2.4).cut(cq.Workplane('XY',origin=(0,14.6,-9)).slot2D(9,4).extrude(20)).cut(cyl((0,-1,4.2),(0,0,1),7.7,3)).cut(cyl((0,-1,-9),(0,0,1),5.7,4.8))
    k=k.cut(box(-6,6,-17.3,-12.4,-1.2,1.2)); return at(k,KC,KN,KX)
@part('trim_ignition_key_blade','Ignition key, blade','Cabin details','one','#c6c9cd','steel','detailed','f_key',KS+'; the cut is left plain on purpose','in the ignition lock','key-battery-cover','','')
def blade():
    b=box(-4.1,4.1,-17.4-41,-13,-1.2,1.2).union(box(-6,6,-17.2,-12.5,-1.2,1.2)).edges('|Z and <Y').fillet(2.4)
    b=b.cut(box(-1.2,1.2,-55,-18,.5,2)).cut(box(-1.2,1.2,-55,-18,-2,-.5)); return at(b,KC,KN,KX)
@part('trim_key_battery_cover','Key, battery cover','Cabin details','one','#26282b','plastic','detailed','f_key_cover',KS,'in the head of the key','key-battery-cover','','51218201225')
def kcov(): c=cyl((0,-1,4.3),(0,0,1),7.5,1.1).faces('>Z').edges().chamfer(.3).cut(box(-3.4,3.4,-1.6,-.4,4.9,6)); return at(c,KC,KN,KX)
FZ=447.8; SW='stock trunk pieces'
@part('trim_tire_kit_holder_late','Tire kit holder, later version','Cargo area','one','#2b2d30','ABS','approximate','f_mobility_holder_late','parts diagram 00086842 shows the later kit, not its holder; drawn as an open tray for it. Shown loose on the trunk floor','shown loose on the floor, right front, beside the jack tray','mobility-system-holder',SW,'51477894325')
def late():
    s=box(-440,-398,2440,2560,456,495).edges('|Z').fillet(9); s=s.cut(box(-437.6,-400.4,2442.4,2557.6,458.4,520).edges('|Z').fillet(6.8)).cut(box(-450,-390,2475,2525,471,520)); return s.translate((-30,0,0))
if __name__=='__main__':
    import sys; save(sys.argv[1:])
