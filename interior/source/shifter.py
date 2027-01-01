"""Bare gear shift lever and its rubber dust boot, from the phone scan of 27 Dec 2026, 14:40 (knob, leather boot and foam off).
The scan was fitted to the first console scan at that one's corrected scale; it needed times 1.0256."""
from base import *
B0=np.array([0,1296.,523.5]); ax_=np.array([7.,10.,66.]); LEN=np.linalg.norm(ax_)          # same line as the shift knob
A='Center console'; SN='the owner\'s phone scan of the console with the shifter trim open, 27 Dec 2026, about 2 mm'
def rev(p): return revolve(make_face(Plane.XZ*Polyline(*p,close=True)),Axis.Z)
u=ax_/LEN; LP=Plane(origin=tuple(B0),x_dir=tuple(np.cross([1,0,0],u)/np.linalg.norm(np.cross([1,0,0],u))),z_dir=tuple(u)).location   # z along the lever, 0 at the knob's lower edge
# lever: thick lower tube, shoulder, neck, shallow groove, forked tip
lever=rev([(0,-134),(13.2,-134),(13.2,-15),(12.4,-9),(9.2,-4.6),(8.9,-2.6),(8.9,-1.2),(8.5,-.2),(6.98,1.2),(6.98,12),(6.4,16),(6.4,41.2),(5.5,42),(5.5,45.4),(6.4,46.2),(6.4,58.2),(5.6,59.2),(0,59.2)])
lever=one(lever-Pos(0,0,53.7)*Rot(0,0,-15)*Box(3.6,20,12.))          # forked tip: slot about 4 wide in the scan, 9 to 11 deep; its floor just clears the knob's crossbar, 48 mm up (measured by the owner)
a=math.radians(20); lever=one(lever-Pos(0,0,-24)*Rot(0,90,math.degrees(a))*Cylinder(4.2,40))
def shape(g=0):
    return LP*rev([(0,-134),(13.2+g,-134),(13.2+g,-15),(12.4+g,-9+g),(9.2+g,-4.6+g),(8.9+g,.2+g),(7.6+g,1.4+g),(7.4+g,9+g),(6.4+g,16+g),(6.4+g,59.2+g),(0,59.2+g)])
# dust boot: outer wall inside the round hole in the tunnel, one raised fold, valley, sleeve on the lever
C=Pos(-1,1282,482)     # z as in the console's own axes
def pol(p,q): return p+q[::-1]
out=[(56,-80),(55.6,-68),(54.4,-59),(52,-51),(48.4,-45),(44,-42.2),(39.6,-42.4),(35.4,-46),(31.6,-54),(28.6,-63),(26.5,-67.2)]
inn=[(53.2,-80),(52.8,-68),(51.6,-60),(49.4,-52.8),(46.6,-47.6),(43.6,-45.2),(40.8,-45.4),(37.8,-48.6),(34.2,-56),(31,-65.4),(28.5,-70.4),(26.5,-70.4)]
fold=C*rev(pol(out,inn))
f=(-67.2-41.5)*LEN/66.
sleeve=LP*rev([(13.25,f-3.4),(24.6,f-3.4),(24.6,f-.4),(20,f+1.2),(17.6,f+5),(16.4,f+14),(15.8,f+31),(15.2,f+32),(13.25,f+32)])
web=C*Pos(0,0,-68.8)*Cylinder(27.5,3.2)-LP*Pos(0,0,-110)*Cylinder(13.25,80)      # floor of the valley, closes the gap to the tilted sleeve
boot=one(fold+sleeve+web)
if __name__!='__main__':
    add('shift_lever','Gear shift lever, bare',A,LP*lever,'#b08d57','plated steel','detailed',SN+'; the length below the boot is assumed')
    add('shift_dust_boot','Gear shift dust boot, rubber',A,boot,'#26282a','rubber','detailed',SN+'; its inside is assumed')
