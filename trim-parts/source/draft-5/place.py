"""Where the separately measured sets sit in the car. Change only here when better cameras arrive."""
import cadquery as cq
KIT=cq.Location(cq.Vector(0,0,0))
KIT_CAR=cq.Location(cq.Vector(-452.,2841.,609.))*cq.Location(cq.Vector(0,0,0),cq.Vector(0,0,1),6.2)
import os
if os.environ.get('CAR'): KIT=KIT_CAR
V=cq.Vector; L=cq.Location
FL_=L(V(13.,-116.,-182.))
FLAP=KIT*FL_
CUPS=[L(V(8,-170,-118))]
SILL=L(V(0,0,0))
# solved places, car axes (cameras 0948, 0946, 0941 of 31 December)
import math
KIT_CAR=L(V(-504.3,2815.5,608.))*L(V(0,0,0),V(0,0,1),-4.3)
def cup(x,y,z,yaw): return L(V(x,y,z))*L(V(0,0,0),V(0,0,1),yaw)
CUPCAR=[cup(435.5,2638,500.,180-20),cup(-435.5,2638,500.,20),cup(0,3000,496.,-90)]
if os.environ.get('CAR'):
    KIT=KIT_CAR; FLAP=KIT*FL_; CUPS=CUPCAR

# 1 January 2027: seven photos of the right rear corner solved together (joint.py), car axes from the sill pads (0948) and the car model's camera 0941
RX=lambda a:L(V(0,0,0),V(1,0,0),a); RY=lambda a:L(V(0,0,0),V(0,1,0),a); RZ=lambda a:L(V(0,0,0),V(0,0,1),a)
KS=.96                                                        # final solve of ten photos with photo 0941's true zoom (joint9a): label 114 x 144 mm
BS=.9697                                                      # bracket: its two clips 148.8 mm apart, as far as the flap's two holes
KIT_CAR=L(V(-484.,2810.85,608.6))*RX(-.4)*RY(-.12)*RZ(1.18)
import flapsurf as _F
_lo=(0.,36.8*_F.SC,(117.-_F.W0)*_F.SC); _mid=(0.,37.9*_F.SC,(193.05-_F.W0)*_F.SC)
FLAP_CAR=L(V(-472.,2740.,540.6))*RZ(.25)*RY(-.4)*RX(2.3)*L(V(*[-c for c in _lo]))
GAP=9.                                                        # from the molded back to the bracket; the ribbed buttons reach 15.8 mm
BR_=L(V(5.*BS-_F.TB-GAP,_mid[1]+80.*BS+1.2,_mid[2]-9.75*BS-.5))     # bracket is drawn with its face at x -5, hole line y -80, middle z 9.75
CUPCAR=[cup(451.4,2632.5,483.2,180-19.5)*RX(-1.8),cup(-451.4,2632.,482.7,19.3)*RX(1.8),cup(1.5,3000.3,502.5,-90)*RY(-3.7)]   # solved from 60 edge points in 0946 and 0948 (cupfit.py), held near the car model's carpets
if os.environ.get('CAR'): KIT=KIT_CAR; FLAP=FLAP_CAR; CUPS=CUPCAR
BRACKET=FLAP*BR_
