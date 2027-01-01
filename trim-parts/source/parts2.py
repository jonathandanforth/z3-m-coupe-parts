"""Tool tray and lower steering column cover, same conventions as parts.py. Depths are guesses unless a photo shadow shows them."""
import cadquery as cq
from parts import poly,box,cyl
def stroke(pts,w,r):
    """rounded channel outline along a path"""
    from shapely.geometry import LineString
    g=LineString(pts).buffer(r,join_style=1,resolution=8).buffer(w/2-r if w/2>r else 0) if False else LineString(pts)
    return g
def arcpath(pts,r,n=8):
    import math
    out=[pts[0]]
    for a,b,c in zip(pts[:-2],pts[1:-1],pts[2:]):
        u=(a[0]-b[0],a[1]-b[1]);v=(c[0]-b[0],c[1]-b[1]);lu=math.hypot(*u);lv=math.hypot(*v)
        p=(b[0]+u[0]/lu*r,b[1]+u[1]/lu*r);q=(b[0]+v[0]/lv*r,b[1]+v[1]/lv*r)
        for i in range(n+1):
            t=i/n;out.append(((1-t)**2*p[0]+2*t*(1-t)*b[0]+t*t*q[0],(1-t)**2*p[1]+2*t*(1-t)*b[1]+t*t*q[1]))
    return out+[pts[-1]]
def shp(g): return [tuple(round(c,2) for c in p) for p in list(g.exterior.coords)[:-1]]
def rrect(x0,y0,x1,y1,r=4):
    from shapely.geometry import box as B
    return B(x0+r,y0+r,x1-r,y1-r).buffer(r,quad_segs=4)
def pockets():
    from shapely.geometry import LineString,Polygon,Point
    from shapely.ops import unary_union as U
    P=[]
    lug=LineString(arcpath([(35,590),(135,590),(135,341),(225,341)],26)).buffer(11,cap_style=2,quad_segs=4)
    P.append(('lug wrench',lug,26)); P.append(('lug wrench socket',U([rrect(220,322,258,364,3)]),36))
    P.append(('pliers wrench',rrect(22,344,61,476,5),12)); P.append(('pliers wrench end',rrect(26,420,60,474,4),32))
    P.append(('screwdriver blade',rrect(87,440,101,537,4),24)); P.append(('screwdriver handle',rrect(78,404,106,472,8),32))
    P.append(('finger trough',rrect(27,398,322,437,5),34))
    P.append(('bit holder',rrect(76,368,105,402,4),16))
    P.append(('alignment pin',U([rrect(163,480,181,566,4),rrect(166,361,180,500,3)]),20))
    P.append(('tow eye',U([Polygon(list(Point(226,506).buffer(33,quad_segs=8).exterior.coords)+[(214,440),(241,440)]).convex_hull,rrect(214,387,241,470,5)]),30))
    P.append(('extension bore',Point(285,558).buffer(23,quad_segs=8),58))
    P.append(('tube wrench',Polygon([(268,521),(300,521),(313,245),(280,245)]).buffer(-3).buffer(3,quad_segs=3),32))
    import numpy as np
    L=[(105,318),(102,304),(106,292),(118,280),(132,262),(142,240),(146,214)];Rr=[(171,214),(170,238),(178,258),(192,280),(206,294),(209,306),(204,318)]
    from scipy.interpolate import splprep,splev
    def sm(p):
        t,_=splprep(np.array(p).T,s=0);return list(zip(*splev(np.linspace(0,1,16),t)))
    P.append(('pump pliers',Polygon(sm(L)+sm(Rr)),22)); P.append(('pump pliers well',rrect(134,281,183,317,4),38))
    P.append(('fuse and nut tray',rrect(17,223,66,320,6),18))
    P.append(('hex bore',Point(50,291).buffer(9,quad_segs=2),40))
    return P
DECK=[(4,218.5),(20,608),(313,614),(322,437),(334,300),(337.5,222),(336.5,218.5)]
WING=[(318.5,620),(492,598),(563,0),(437.5,-4),(432.6,55.3),(345.6,122.3),(334.6,300)]
BASIN=[(0,0),(4,218),(338,218),(345,122),(432,55),(436.3,0)]
WT=2.4
def deck():
    b=poly(DECK,-WT).union(poly(DECK,-88).cut(cq.Workplane('XY').polyline(DECK).close().offset2D(-WT).extrude(-200)))
    P=pockets()
    for n,g,d in P:
        o=g.buffer(WT,quad_segs=3).intersection(__import__('shapely').Polygon(DECK)); b=b.union(poly(shp(o),-(d+WT)))
    for n,g,d in P: b=b.cut(poly(shp(g),-(d+10) ,0).intersect(box(-50,-50,-d,700,700,5)))
    # standing details inside pockets
    from shapely.geometry import Polygon,Point
    isl=Polygon(list(Point(226,506).buffer(13.5,quad_segs=6).exterior.coords)+[(221,474),(233,474)]).convex_hull
    b=b.union(poly(shp(isl),26,-30.5).edges('>Z').chamfer(1.5))
    b=b.union(cyl(43,252,-18.5,34,9)).cut(cyl(43,252,-15,15,20)).cut(box(24,250,-13,62,254,0))   # ring boss with slot
    b=b.union(poly([(37,452),(50,455),(48,466),(42,468),(36,464)],18,-32.5))
    try: b=b.edges(cq.selectors.BoxSelector((-10,200,-.5),(400,640,.5))).chamfer(.8)
    except Exception as e: print('deck chamfer skipped',e)
    return b
def wing():
    zt=10
    b=poly(WING,-WT,zt).union(poly(WING,-(88+zt),zt).cut(cq.Workplane('XY',origin=(0,0,zt)).polyline(WING).close().offset2D(-WT).extrude(-200)))
    for q in ([(359,598),(466,585),(467,563),(360,576)],[(375,387),(490,380),(492,356),(377,362)],[(392,143),(515,143),(518,113),(396,113)]):
        b=b.union(poly(q,-WT-2,zt)).cut(poly(q,-1.6,zt))
    for i in range(3): # stiffening ribs under the panel
        y=60+i*190; b=b.union(poly([(300,y),(600,y),(600,y+2),(300,y+2)],-14,zt-1).intersect(poly(WING,-60,zt)))
    try: b=b.faces('>Z').edges().chamfer(1.2)
    except Exception as e: print('wing chamfer skipped')
    return b
def basin():
    fl=-86; rim=-34
    out=lambda:cq.Workplane('XY',origin=(0,0,fl)).polyline(BASIN).close()
    b=out().extrude(WT).union(out().extrude(rim-fl).cut(out().offset2D(-WT).extrude(200)))
    # tall walls against the deck and wing
    b=b.union(poly([(4,218),(338,218),(345,122),(432,55),(436.3,0),(433.9,0),(429.6,54),(342.7,120.8),(335.8,215.6),(4,215.6)],-fl-3,fl))
    # sill ledge along the front and left edge
    led=[(0,0),(4,218),(20,218),(20,56),(150,56),(150,44),(395,44),(434.6,20),(436.3,0)]
    b=b.union(poly(led,WT,rim-WT)); inn=[(20,218),(20,56),(150,56),(150,44),(395,44),(434.6,20)]
    for p,q in zip(inn[:-1],inn[1:]):
        from shapely.geometry import LineString
        g=LineString([p,q]).buffer(WT/2,cap_style=3); b=b.union(poly(shp(g),rim-fl,fl).intersect(out().extrude(200)))
    # slot, buckle and sump in the ledge
    b=b.union(poly(shp(rrect(22,28,152,56,4)),12,rim-12)).cut(poly(shp(rrect(25,38,149,53,3)),30,rim-10))
    b=b.union(poly(shp(rrect(240,14,288,40,3)),6,rim-1)).cut(poly(shp(rrect(245,19,283,35,2)),20,rim-1.2))
    sump=[(291,37),(293,8),(302,4),(335,5),(394,24),(384,37)]
    from shapely.geometry import Polygon
    b=b.union(poly(shp(Polygon(sump).buffer(WT)),-(22+WT),rim)).cut(poly(sump,30,rim-22))
    # round-cornered bay with the threaded knob, and its open window
    bay=rrect(20,78,158,200,16)
    b=b.union(poly(shp(bay),22,fl)).cut(poly(shp(bay.buffer(-WT)),40,fl+WT)).cut(poly(shp(rrect(35,104,60,170,2)),20,fl-5))
    b=b.union(cyl(92,138,fl,20,12)).cut(cyl(92,138,fl+4,9,30))
    b=b.union(poly(shp(rrect(161,81,312,190,2)),4,fl).cut(poly(shp(rrect(163.4,83.4,309.6,187.6,1)),9,fl+WT)))  # shallow square recess
    # jack bracket walls: the V and its cross bar
    from shapely.geometry import LineString
    for path in ([(60,201),(145,202),(158,196),(246,112),(258,107),(268,115),(291,201)],[(158,197),(181,184),(284,187),(290,196)]):
        g=LineString(arcpath(path,5)if False else path).buffer(1.5,cap_style=2,join_style=1,quad_segs=3); b=b.union(poly(shp(g),44,fl))
    # sloped gusset at the lower right
    b=b.union(poly([(302,118),(345,122),(432,55),(418,30),(330,70)],1.2,fl+WT-.2).cut(box(-1,-1,-200,0,0,0)))
    b=b.union(cyl(200,60,fl,6,8))
    for x,y in ((222,33),(175,30)): b=b.union(cyl(x,y,rim-.5,6,3))
    # the ledge is hollow and open underneath, like the molded part
    g=Polygon(led).buffer(-WT,join_style=2); b=b.cut(poly(shp(g),WT+2,fl-1))
    return b
K=.93
def tray_deck(): return cq.Workplane(deck().val().scale(K))
def tray_wing(): return cq.Workplane(wing().val().scale(K))
def tray_basin(): return cq.Workplane(basin().val().scale(K))
# ------------------------------------------------------------------ steering column cover, lower
def column():
    """X across the column, Y along it (0 at the rim; the lock sits on the driver's right only if +Y points at the steering wheel), Z down in the car, so the visible belly is +Z."""
    W=172; L=125; H0=78; H1=62; t=2.4
    def sec(d,h,y):
        w=W/2-d; hh=h-d; r=12-d*.5; q=128-d; R=54-d     # left flank tight, right flank swells out around the ignition lock
        return (cq.Workplane('XZ',origin=(0,y,0)).moveTo(-w,-.01).lineTo(-w,hh-r).threePointArc((-w+r*.293,hh-r*.293),(-w+r,hh)).lineTo(q-R,hh).threePointArc((q-R*.293,hh-R*.293),(q,hh-R)).lineTo(q,-.01).close())
    def loft(d,y0,y1,h0,h1):
        a=sec(d,h0,y0).wires().val(); b=sec(d,h1,y1).wires().val()
        return cq.Workplane(cq.Solid.makeLoft([a,b],True))
    b=loft(0,0,L,H0,H1)
    scoop=lambda e:(cq.Workplane('YZ',origin=(-90,0,0)).moveTo(26-e,H0+30).lineTo(26-e,H0-1+e*0).threePointArc((66,H0-23-e),(L+12,H1-14-e)).lineTo(L+12,H0+30).close().extrude(180)
        .intersect(cq.Workplane('XY',origin=(0,0,-5)).moveTo(-100,L+20).lineTo(-100,46-e).lineTo(-86,46-e).threePointArc((-10,20-e),(72+e,76)).lineTo(75+e,L+20).close().extrude(200)))
    b=b.cut(scoop(0))
    inner=loft(t,-1,L+1,H0,H1).cut(scoop(t))
    b=b.cut(inner)
    # stepped rim along the closed-in edge
    # both ends are left open: neither end face can be seen in the photo
    b=b.union(sec(-1.2,H0,0).extrude(-7).cut(sec(t,H0,0).extrude(-20)))
    b=b.cut(cq.Workplane('XY').box(30,17,90).edges('|Z').fillet(2).translate((-32,42,H0)))                          # tilt lever slot
    b=b.cut(cq.Workplane('YZ',origin=(108,0,0)).center(66,12.5).circle(17).extrude(40))                             # ignition lock
    b=b.union(cq.Workplane('YZ',origin=(119,0,0)).center(66,12.5).circle(20).circle(17).extrude(9).intersect(box(0,0,0,200,200,100)))
    b=b.union(cq.Workplane('YZ',origin=(125,0,0)).center(26,12).rect(19,17).extrude(4).edges('>X').fillet(1))     # switch pad
    ribs=None
    for x in (-60,-45,-30,40): b=b.union(box(x-.9,L-48,H1-36,x+.9,L-2,H1).intersect(loft(.5,0,L,H0,H1).cut(scoop(.6))).intersect(scoop(9)))   # ribs seen inside
    for x in (-W/2+9,119):
        for y in (24,L-22): b=b.union(cyl(x,y,0,9,H1-24).union(box(x-9 if x<0 else x,y-1,0,x if x<0 else x+9,y+1,30)).intersect(loft(.3,0,L,H0,H1))).cut(cyl(x,y,-1,3.6,22))
    return b

from parts import TILE,_size
tray_deck,tray_wing,tray_basin,column=[_size(f,TILE) for f in(tray_deck,tray_wing,tray_basin,column)]
