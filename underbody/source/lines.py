"""Hoses and cables that move with the wheels."""
from lib import *
from chassis import LP,ST
B='Wheels and brakes'
def hose(p,r=5.5,R=45,ends=(1,1)):
    p=[np.array(q,float) for q in p]; s=[tube(p,r,R)]
    for e,(a,b) in zip(ends,((p[0],p[1]),(p[-1],p[-2]))):
        if e: u=(b-a)/np.linalg.norm(b-a); s+=[cyl(tuple(a-u*8),tuple(a+u*22),r+2),W(cq.Plane(tuple(a-u*10),normal=tuple(u))).polygon(6,17).extrude(12).val()]
    return fuse(*s)
@part('brake_hose_rear','Rear brake hose',B,True,'#17181a','rubber','approximate',LP+'; routed as in the photo, exact bends guessed')
def hr(): return hose([(462,2546,410),(462,2546,322),(490,2566,280),(556,2590,282),(585,2588,318),(616.6,2570.2,345)],R=40)
@part('brake_hose_front','Front brake hose',B,True,'#17181a','rubber','approximate',LP+'; routed as in the photo, exact bends guessed')
def hf(): return hose([(486,96,430),(500,98,350),(542,104,298),(574,107,282.9),(601.6,108.1,293.5)],R=40)
PC0=[(628,2428,306.5),(560,2431,306.5),(404,2434,306.5),(280,2388,322),(190,2310,346),(110,2200,350)]
# the front ends meet the handbrake's two tubes at X 52 and 24.7, Z 366.3 (interior set, scan with the console out)
PCL=PC0+[(50,2110,351),(47,1985,351),(51,1900,366.3),(52,1789.5,366.3)]; PCR=PC0+[(50,2120,351),(38,2010,351),(-10,1895,366.3),(-24.7,1850,366.3),(-24.7,1789.5,366.3)]
def pc(x): return hose(PCL if x<500 else PCR,4.5,60 if x<500 else 40,(1,0))      # behind the arm, then over its inner leg into the tunnel (3809, 3810 show the part behind the arm)
part('parking_brake_cable_left','Parking brake cable, left',B,False,'#1b1c1e','coated steel cable','approximate',LP+' and two close-ups of the right rear wheel; the run forward into the tunnel is hidden and estimated')(lambda:pc(484))
part('parking_brake_cable_right','Parking brake cable, right',B,False,'#1b1c1e','coated steel cable','approximate','as the left one')(lambda:pc(572).mirror('YZ'))
