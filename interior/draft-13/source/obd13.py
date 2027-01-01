"""Diagnostic socket cover (BMW 51162497214 black, 51168412639 beige), draft 13.
Front: scoop, rounded edges and raised OBD from BMW's photos of the part (as in draft 11.1).
Back: redrawn from the owner's photo of it (bench-IMG_1009), straightened with the cover's outline 80.6 x 57.6 mm; positions about 0.5 mm, heights about 1 mm (read from the shift between foot and top in that photo).
Local axes: x along the cover, away from the finger scoop; y toward the rear of the car; z outward, 0 on the plastic side."""
from obdgeom import *
import sys
B=.3; KX=.55    # B: how far everything on the back starts inside the plate
def rib(x0,x1,y,h=2.7,t=1.35,s0=1.2,s1=0.): return xz([(x0,B),(x0+s0,-h),(x1-s1,-h),(x1,B)],y-t/2,y+t/2)
def cross(x,y0,y1,h=2.7,t=1.35): return bx(x-t/2,x+t/2,y0,y1,-h,B)
H_=dict(rib=2.7,fence=2.9,hook=5.1,catch=11.5)
RIBS=((-31.0,23.3,-16.65),(-27.4,23.3,-1.75),(-31.5,-15.2,13.75),(-4.6,23.3,13.75))
ZW_=3.; HKZ=4.3                       # wall of the console side; how far hooks and catches reach behind the plate
SX=(-16.1,15.6)                       # middle of both pairs along the cover
def plate():
    p=Pos(0,0,.1)*extrude(RectangleRounded(L,W,R),T-.1); top=p.faces().sort_by(Axis.Z)[-1]; p=fil(p,top.edges(),2.7)
    y0,y1=-9.8,9.8; sc=Solid.make_loft([Wire.make_polygon([Vector(x,y0-e,T+.6),Vector(x,y0+f,T-d),Vector(x,y1-f,T-d),Vector(x,y1+e,T+.6)],close=True) for x,e,f,d in((-L/2-1,.6,1.6,2.),(-L/2+3.5,.4,1.4,1.25),(-L/2+8.5,-1.2,1.6,.0))],True); p-=sc
    for g in letters(7.,4.2,1.2,.9): p+=Pos(0,3.4,0)*ex(g,T-.4,T+.5)
    return p
def gusset(x,y,dy,h,t=1.): return yz([(y,B),(y,-h),(y+dy,B)],x-t/2,x+t/2)
def back(p,pr=False):
    """pr: same part for printing upright on its upper end, every face that looks up the cover (+x) slopes 45 degrees"""
    e=H_['rib'] if pr else 0.
    for x0,x1,y in RIBS: p+=rib(x0,x1,y,H_['rib'],s1=e)
    c=cross(21.5,13.1,21.6,H_['rib']); p+=c-(xz([(22.3,B),(22.3-4,B-4),(30,B-4),(30,B)],0,40) if pr else bx(50,51,0,1,0,1))
    h=H_['fence']; p+=cross(-36.3,-11.,10.6,h); p+=bx(-36.9,-28.3,-11.,-9.9,-1.2,B)+bx(-36.9,-28.3,9.4,10.6,-1.2,B); p+=cross(-31.6,-5.2,5.2,1.6)
    for c,(a,b) in zip(SX,((-3.8,3.8),(-3.9,3.9))):
        # front long side: rigid hooks, in through the two notches, then 3 to 4 mm down behind the edge
        h=yz([(-20.9,B),(-20.9,-HKZ),(-23.3,-HKZ),(-23.3,-HKZ+.8),(-23.1,-ZW_-.1),(-22.0,-ZW_-.1),(-22.0,B)],c+a,c+b)+gusset(c+.2,-21.,2.7,HKZ-.6)
        # rear long side: catches with a small round nose
        k=yz([(19.,B),(19.,-HKZ+.3),(19.5,-HKZ),(21.,-ZW_-.5),(20.1,-ZW_+.25),(20.1,B)],c+a-.6,c+b)+gusset(c,19.1,-2.2,HKZ-1.6)
        k-=xz([(c+a-1,B),(c+a,B),(c+a+1.5,-HKZ-1),(c+a-1,-HKZ-1)],0,40)
        for q in(h,k): p+=q-(xz([(c+b,B),(c+b-9,B-9),(c+b+9,B-9),(c+b+9,B)],-60,60) if pr else bx(50,51,0,1,0,1))
    # strap eye in the gap of the rear rib: two cheeks and a bar
    p+=bx(-14.2,-12.9,11.2,16.2,-3.4,B)+bx(-6.6,-5.3,11.2,16.2,-3.4,B)+Solid.make_cylinder(.9,8.6,Plane(origin=(-14.1,13.7,-2.4),z_dir=(1,0,0)))
    return p
ROT2=Location((0,0,0),(0,1,0),180)
def marks(p):        # raised 0.25 mm: two clocks, sharp-nosed maker's sign, >ABS+PC< and the number; the digit before 78 is the best reading
    def ring(x,y,r,t=.35): return Pos(x,y,-.02)*(Cylinder(r,.5)-Cylinder(r-t,.6))
    for x,y,r in((-3.4,3.6,4.1),(6.,8.,4.1)): p+=ring(x,y,r)
    p+=ring(6.,8.,1.9)
    for i in range(12): a=i*math.pi/6; p+=Location((-3.4+3.1*math.cos(a),3.6+3.1*math.sin(a),-.0),(0,0,1),math.degrees(a))*Box(.9,.3,.5)
    p+=Location((-3.4,3.6,-.0),(0,0,1),-50)*Box(3.,.4,.5)
    for (ax,ay),(bx_,by) in(((12.6,9.),(16.6,11.8)),((16.6,11.8),(21.2,8.6))):
        d=math.hypot(bx_-ax,by-ay); p+=Location(((ax+bx_)/2,(ay+by)/2,-.0),(0,0,1),math.degrees(math.atan2(by-ay,bx_-ax)))*Box(d+.3,.5,.5)
    for s_,y in(('>ABS+PC<',-4.6),('2 497 578',-9.6)):
        t=Text(s_,4.5,font_style=FontStyle.BOLD,align=(Align.CENTER,Align.CENTER)); q=extrude(t,.5); p+=Pos(-.5,y,.25)*Location((0,0,0),(0,1,0),180)*q      # read from behind
    return p
def eject(p):        # round ejector marks, 0.15 deep
    for x,y in((-28.1,-24.0),(17.6,3.0),(-29.,22.6)): p-=Pos(x,y,.1)*Cylinder(2.,.3)
    return p
# ---- where it sits on the console's passenger side (console group frame), from the opening in photo bench-IMG_1014
OPX=(-39.3,27.5); OPY=(-22.4,20.6); NOTCH=((-20.2,-8.5),(14.4,27.5)); NDEP=2.6
def frame():
    from ccad import wx
    y,z=1106.1,521.4; d=1.; gy=float(wx(-1,y+d,z)-wx(-1,y-d,z))/2; gz=float(wx(-1,y,z+d)-wx(-1,y,z-d))/2; n=np.array([-1,gy,gz]); n/=np.linalg.norm(n)
    a=np.array([0,-.489,.872]); a-=n*(a@n); a/=np.linalg.norm(a); return Plane(origin=(float(wx(-1,y,z))+.02*n[0],y,z),x_dir=tuple(a),z_dir=tuple(n)).location
def opening():
    from shapely.geometry import box as SB
    q=SB(OPX[0],OPY[0],OPX[1],OPY[1]).buffer(-2).buffer(2,quad_segs=8)
    for a,b in NOTCH: q=q.union(SB(a,OPY[0]-NDEP,b,0).buffer(-.6).buffer(.6,quad_segs=4))
    return frame()*poly(list(q.simplify(.01).exterior.coords)[:-1],-10,10)
SEAT=(-42.6,42.,-30.6,31.,4.)      # flat seat molded into the curved side wall, as large as the cover plus 2 mm: its edges show on the photo of the open cover (IMG_0977 group)
def seat():      # wall 3 mm thick under the seat; what stands above it is cut away (up to 3.4 mm at two opposite corners, nothing at the other two)
    a,b,c,d,r=SEAT; q=Pos((a+b)/2,(c+d)/2,0)*RectangleRounded(b-a+5,d-c+5,r+2); t=Pos((a+b)/2,(c+d)/2,0)*RectangleRounded(b-a,d-c,r); F=frame()
    return F*(Pos(0,0,-3.)*extrude(q,2.55)),F*extrude(t,9)
if __name__=='__main__':
    P_=plate(); c=one(marks(eject(one(back(P_))))); q=one(back(P_,True)); print(c.is_valid,q.is_valid,len(c.solids()),round(c.volume),round(q.volume),c.bounding_box().size)
    for n,o in(('obd_cover',c),('obd_cover_upright',q)): export_stl(o,f'work/w/c13/obd/{n}.stl',tolerance=.01,angular_tolerance=.15); export_step(o,f'work/w/c13/obd/{n}.step')
