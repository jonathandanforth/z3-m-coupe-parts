"""Door triangle behind the tweeter (51418407767 left, 51418407768 right). Outline, rib and tabs measured from the owner's photos on the
sizing sheet, 27 Dec 2026; the three spring clips follow product photos of an unbroken part. u rearward from the front tip, v up, w toward the window."""
from base import *
from shapely.geometry import Polygon as SP
FB_='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
OUT=[(3.5,0),(145.2,0),(149.9,19.2),(149.6,20.6),(145.7,21.9),(115.8,26.7),(80,33.5),(46.6,40.8),(42.7,41.3),(39.7,40.8),(36.5,39.1),(29.5,33.5),(22.8,27.6),(18.8,23.8),(9,13.4),(1.7,4.7),(.2,2.2),(.4,.8),(1.4,.1)]
RIB=[(24,5.7),(140.6,5.7),(141.3,11.1),(108.9,16.7),(78.9,22.6),(60.5,26.1),(50.2,28),(46.4,27.9),(43,26.9),(37,22.5),(23.4,9.6),(22.8,7.7)]
def fc(p): 
    q=np.array(p.exterior.simplify(.02).coords)[:-1]; return make_face(Polyline(*[tuple(a) for a in q],close=True))
def part(marks=False,g=0.):
    """g: extra room all round, for the cut in the door panel"""
    o=SP(OUT); t=extrude(fc(o.buffer(g,quad_segs=6) if g else o),-1.7-g)
    if g: t+=extrude(fc(o.buffer(g,quad_segs=6)),6)
    else: t=chamfer(t.faces().sort_by(Axis.Z)[-1].edges(),.45)
    r=SP(RIB).buffer(-1.5,join_style=2).buffer(1.5,quad_segs=6).buffer(g,quad_segs=6); w=extrude(fc(r),-5.9-g)
    if not g: w-=extrude(fc(r.buffer(-1.4,quad_segs=6)),-9)
    t+=w-(Pos(75,20,5)*Box(400,200,10) if not g else Pos(0,0,500)*Box(1,1,1))
    for u in(36,82.1,127.9): t+=Pos(u,.5,-3.05)*Box(6.2+2*g,4.2+2*g,2.8+2*g) if g else fil(Pos(u,.5,-3)*Box(6.2,4.2,2.8),(Pos(u,.5,-3)*Box(6.2,4.2,2.8)).edges().filter_by(Axis.X),.6)
    for u,v,a in((27.2,24.4,133.5),(74.8,30.4,79.5),(120.4,20.7,80.5)):
        L=Pos(u,v,0)*Rot(0,0,a)               # x outward, y along the edge
        if g: t+=L*Pos(.8,0,-7)*Box(4.4+2*g,6.6+2*g,12.5+2*g); continue
        p=[(-.9,-1.5),(.9,-1.5),(.8,-8.6),(2.5,-9.9),(2.2,-10.7),(.6,-12.8),(-.5,-12.8),(-.9,-12)]
        t+=L*extrude(make_face(Plane.XZ*Polyline(*[(x,z) for x,z in p],close=True)),3.3,both=True)
    if not g:
        for u,v,r_ in((36.1,29.8,3.2),(83.8,26.9,3.1),(130.3,18.4,3.1),(134.7,3,1.7),(29.4,2.6,1.4)): t-=Pos(u,v,-1.7)*Cylinder(r_,.3)
        if marks:      # the measured right-hand part's markings; mirrored here, because the whole part is mirrored to the right side afterwards
          for s,z,x,y in(('R-107-B-004',3,72,15.8),('>ABS+PC<',2.8,72,11.6)):
            t+=Pos(x,y,-1.95)*extrude(Text(s,font_size=z,font_path=FB_,align=(Align.CENTER,Align.CENTER)),.35)
    return t
th=math.radians(2); ph=math.radians(21); ud=Vector(0,math.cos(th),math.sin(th)); vd=Vector(-math.sin(ph),0,math.cos(ph)); vd=(vd-ud*vd.dot(ud)).normalized()
TL=Plane(origin=(687.6,1002,796),x_dir=ud,z_dir=ud.cross(vd)).location     # the carrier's two arcs (centres 111 and 172 mm behind the tip) sit round the loudspeakers, whose place follows from the cover in the scan and the photo; top edge follows the door panel
