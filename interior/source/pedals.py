"""Driver's footwell floor: foot rest, gas pedal with its floor hinge, clutch and brake pads, floor mat with binding."""
from base import *
from shapely.geometry import Polygon as SP,Point
from build123d.topology.shape_core import SkipClean
SkipClean.clean=False
A='Steering and pedals'
# --- foot rest: ribbed plate on a hollow wedge that stands on the floor and against the toe board
FS='photo of the driver\'s footwell of a 1999 M Coupe, and BMW parts drawing 00006878; '
RC=np.array([589.,661.7,352.]); RN=np.array([-.107,.883,.457]); RN/=np.linalg.norm(RN); RD=np.array([-12.5,106.1,-207.5]); RD-=RN*(RD@RN); RD/=np.linalg.norm(RD)       # the owner's scan of 29 December: middle of the ribbed face, its normal, and down along the ribs
RP=Plane(origin=tuple(RC-RN*7.),x_dir=tuple(np.cross(-RD,RN)),z_dir=tuple(RN)).location; RL0,RL1=175.,-181.                 # up and down along the ribs from the middle
def rr(x0,x1,y0,y1,h): return Pos((x0+x1)/2,(y0+y1)/2,h/2)*Box(x1-x0,y1-y0,h)
f=rr(-43.5,43.5,RL1,RL0,7.); f=fil(f,f.edges().filter_by(Axis.Z),8); f=fil(f,f.faces().sort_by(Axis.Z)[-1].edges(),3); LR=RL0-RL1-30
for i in range(8): r_=Pos(-34.65+i*9.9,(RL0+RL1)/2+3,5.2)*(Rot(90,0,0)*Cylinder(3.3,LR)+Pos(0,LR/2,0)*Sphere(3.3)+Pos(0,-LR/2,0)*Sphere(3.3)); f+=r_
f=one(f)
for sx in(-1,1): f+=Pos(sx*42,(RL0+RL1)/2,-18.5)*Box(3,RL0-RL1-10,37.4)                       # sides down to the toe board
f+=Pos(0,RL1+6.5,-14)*Box(84,3,29)+Pos(0,RL0-6.5,-18)*Box(84,3,36)
f=RP*one(f); f=one(f-bx(500,680,600,860,100,191.5))
FS='the owner\'s own scan of 29 December (place 1 cm, sizes 2 mm) and a photo of the driver\'s footwell of a 1999 M Coupe; '
add('foot_rest','Driver\'s foot rest',A,one(f),'#1d1e20','rubber on plastic','detailed',FS+'eight round lengthwise ribs that stop short of the plain lower end; lies flat on the toe board, about 4 cm thick; length at the top, under the dash, is a guess',side='one')
# --- clutch and brake pads: truncated pyramids with narrow grooves between them, plain rim
PO=[(-21.5,37.5),(21.5,37.5),(30.3,28.5),(30.6,-2),(27.8,-16),(20.5,-37.5),(-20.5,-37.5),(-27.8,-16),(-30.6,-2),(-30.3,28.5)]
def pad(c,n):
    """c = middle of the face, n = its normal. Raised lattice, sunken diamonds 20 x 12 mm apart, an upright block in each (the owner's scan)"""
    s=extrude(make_face(Polyline(*PO,close=True)),11.); s=fil(s,s.edges().filter_by(Axis.Z),8.5); s=fil(s,s.faces().sort_by(Axis.Z)[-1].edges(),1.6)
    q=SP(PO).buffer(-3.2,join_style=2); q=q.buffer(-6,quad_segs=8).buffer(6,quad_segs=8); K=[]
    hx,hy=10.,6.; bw=1.75; L=math.hypot(hx,hy); ex,ey=hx-bw*L/hy,hy-bw*L/hx          # half diagonals of a pocket, after the bars
    for i in range(-4,5):
        for j in range(-8,9):
            if (i+j)%2: continue
            cx,cy=i*hx+1.5,j*hy; dm=SP([(cx-ex,cy),(cx,cy-ey),(cx+ex,cy),(cx,cy+ey)]).intersection(q)
            if dm.is_empty or dm.area<6: continue
            for g in getattr(dm,'geoms',[dm]):
                p=Pos(0,0,8.3)*extrude(make_face(Polyline(*[tuple(a) for a in np.array(g.exterior.coords)[:-1]],close=True)),4)
                if q.buffer(-1.6).contains(Point(cx,cy)): p=p-Pos(cx,cy,8.2)*Box(2.6,4.6,2.3,align=(Align.CENTER,Align.CENTER,Align.MIN))
                K.append(p)
    for k in K: s=s-k
    n=np.array(n,float); n/=np.linalg.norm(n); o=np.array(c)-n*10.6; x=np.cross([0,0,1.],n); x/=np.linalg.norm(x)      # local x to the car's right, local y up
    return Plane(origin=tuple(o),x_dir=tuple(x),z_dir=tuple(n)).location*one(s)
PP=FS+'face, pattern, slope and place measured in the scan'
for n,t,c_,n_ in(('clutch_pedal','Clutch pedal',(479.8,766.4,398.5),(.016,.762,.648)),('brake_pedal','Brake pedal',(348.8,741.2,387.1),(-.021,.909,.417))): add(n+'_pad',t+' rubber pad',A,pad(c_,n_),'#1b1c1e','rubber','detailed',PP)
# --- gas pedal: five broad flat ribs, hollow below, hinged on a base clipped to the floor
gt=lambda y:22.3+.0385*y; gm=lambda y:.146*y        # half width and middle along the pedal; local +y runs down: 18.5 wide at the top, 26 at the floor, leaning away from the brake at the top
YT,YB_=-103.,98.
g=extrude(make_face(Polyline((gm(YB_)-gt(YB_),YB_),(gm(YB_)+gt(YB_),YB_),(gm(YT)+gt(YT),YT),(gm(YT)-gt(YT),YT),close=True)),12); g=one(Pos(0,0,-6)*g); g=fil(g,g.edges().filter_by(Axis.X)+g.faces().sort_by(Axis.Z)[-1].edges().filter_by(Axis.X,reverse=True),2.6)
for i in range(5): g+=polyloft([[(gm(yy)+gt(yy)/24*(-17.6+i*8.8+u),yy,z_) for u,z_ in((-3.1,5.5),(3.1,5.5),(2.7,7.7),(-2.7,7.7))] for yy in(YB_-4,YT+4)])
g-=polyloft([[(gm(yy)+a*(gt(yy)-2.6),yy,z_) for a,z_ in((-1,-7),(1,-7),(1,2.4),(-1,2.4))] for yy in(YT+12,YB_-44)])
for yy in(50,16,-18): g+=Pos(gm(yy),yy,-1.6)*Box(2*gt(yy)-3.4,1.8,8.6)
g=Location((251,715.2,306.3),(-72.4,0,0))*one(g); ax_=(752.4,216.4)
HX=265.
hg=extrude(make_face(Polyline((HX-26,731),(HX+26,731),(HX+26,765),(HX+20,767),(HX-20,767),(HX-26,765),close=True)),3.2); hg=Pos(0,0,204.)*hg
for x in(HX-26.6,HX+22.9): hg+=prx([(743,204.5),(762,204.5),(758.4,218.4),(752.4,222.1),(746.4,218.4)],x,x+3.7)
hg+=Pos(HX,*ax_)*Rot(0,90,0)*Cylinder(4.2,52)
for x in(HX-10,HX+10): hg-=Pos(x,738,204)*Cylinder(2.3,12); hg-=Pos(x,738,207.4)*Cylinder(4.2,2.)
hg=one(hg)
g=one(g-Pos(HX,*ax_)*Rot(0,90,0)*Cylinder(4.6,80)-bx(HX-28,HX-22.4,734,772,196,226)-bx(HX+22.4,HX+28,734,772,196,226)-bx(200,320,728,772,185,208.4))
GPS=FS+'face, slope, width and lean measured in the scan; the foot at the floor is hidden there'
add('gas_pedal','Gas pedal',A,g,'#1d1e20','rubber on plastic','detailed','five broad lengthwise ribs; '+GPS,side='one')
add('gas_pedal_hinge','Floor hinge of the gas pedal',A,one(hg),'#141517','nylon','approximate','the photo shows the end of a black hinge under the pedal; the base below it is a guess; '+GPS,side='one')
