"""Trim parts of the 1999 BMW M Coupe, modeled from floor-tile-corrected photos. Units mm. All sizes are estimates, about 10%.
Each part is in its own frame: XY is the photo plane (X right, Y up), +Z toward the camera."""
import cadquery as cq, math
from cadquery import Vector as V
def poly(pts,h,z=0): return cq.Workplane('XY',origin=(0,0,z)).polyline(pts).close().extrude(h)
def box(x0,y0,z0,x1,y1,z1): return cq.Workplane('XY').box(x1-x0,y1-y0,z1-z0,centered=False).translate((x0,y0,z0))
def cyl(x,y,z,d,h): return cq.Workplane('XY',origin=(x,y,z)).circle(d/2).extrude(h)
def off(pts,d):
    w=cq.Workplane('XY').polyline(pts).close().offset2D(d); return w
def offx(pts,d,h,z=0): return cq.Workplane('XY',origin=(0,0,z)).polyline(pts).close().offset2D(d).extrude(h)

# ------------------------------------------------------------------ cabin air outlet
def vent():
    s=.975                                       # lifted off the floor, so it looked 2.5% large
    T=3; D=24                                    # flange thickness, housing depth (depth is a guess)
    fl=(cq.Workplane('XY').moveTo(-5,-3).lineTo(-5,94).threePointArc((0.5,109),(15,114.5)).lineTo(100,114.5)
        .threePointArc((114,108),(120,94)).threePointArc((123.5,55),(116.5,-7)).lineTo(2,-7).close().extrude(T))
    win=(cq.Workplane('XY').moveTo(4,9).lineTo(4,90).threePointArc((8,101),(18,106)).lineTo(98,106)
        .threePointArc((108,102),(112.5,93)).threePointArc((116.5,55),(113,9)).close())
    house=win.offset2D(1.8).extrude(-D)
    win2=(cq.Workplane('XY').moveTo(4,9).lineTo(4,90).threePointArc((8,101),(18,106)).lineTo(98,106)
        .threePointArc((108,102),(112.5,93)).threePointArc((116.5,55),(113,9)).close().extrude(80,both=True))
    b=fl.union(house).cut(win2)
    core=win2.intersect(box(-20,-20,-D,140,130,T))
    bars=box(0,49,-D,120,58.5,T)                                     # middle bar
    for x in (25,42.5,60,77.5,95): bars=bars.union(box(x-.8,0,-D,x+.8,110,-1))   # fins
    for y in (96,45): bars=bars.union(box(0,y-1.2,-8,120,y+1.2,-1))              # upper hinge rail
    for y in (84,34): bars=bars.union(box(0,y-.9,-D,120,y+.9,-D+3))              # flap stop rail
    # fins are cut away on a quarter curve where the flaps swing
    for y0 in (59.5,9): bars=bars.cut(cq.Workplane('YZ',origin=(-5,0,0)).moveTo(y0,-D-1).lineTo(y0+24,-D-1).threePointArc((y0+15,-D+9),(y0,-D+13)).close().extrude(130))
    b=b.union(bars.intersect(core))
    for x in (24,88.5):                                                          # clip tabs with slots
        for y in (53.5,2.5): b=b.union(box(x-5,y-3,T,x+5,y+2.8,T+2.2)).cut(box(x-3.2,y-1.6,-1 if y<10 else T-1,x+3.2,y+1,T+5))
    for x,y in ((-1,0),(108.5,0)): b=b.union(cyl(x,y,0,13,14)).cut(cyl(x,y,2,9,20))   # screw posts
    return b.val().scale(s) if False else cq.Workplane(b.val().scale(s))
def vent_flap():
    return cq.Workplane(box(0,0,0,107,36,.6).union(box(0,34,0,107,36,1.6)).edges('|Z and <Y').fillet(3).val())
# ------------------------------------------------------------------ door speaker cover
S=.985
SPK=[(-6.5,-14),(7,2.5),(150,18.5),(166,19.6),(181,17),(192,10),(199,2),(200.5,-3),(198,-11),(190,-18),(178,-25),(12,-71),(-3,-65)]
def spk_wire(d=0,z=0):
    from shapely.geometry import Polygon
    import numpy as np
    from scipy.interpolate import splprep,splev
    n=np.array([(150,18.5),(168,19.2),(185,14.5),(197,4),(200,-6),(192,-17),(176,-25.5)]).T
    t,_=splprep(n,s=0); nose=list(zip(*splev(np.linspace(0,1,15),t)))
    g=Polygon([(-6.5,-14),(7,2.5)]+nose+[(12,-71),(-3,-65)]).buffer(-2).buffer(2,quad_segs=4)
    if d: g=g.buffer(d,join_style=2)
    return cq.Workplane('XY',origin=(0,0,z)).polyline([(round(x,3),round(y,3)) for x,y in list(g.exterior.coords)[:-1]]).close()
SPKH=((62,-31,45),(131,-16,37))
def speaker(mesh=False):
    H=12; f=1.2; back=1.6; t=2.0
    b=spk_wire(-1.2,-0).extrude(-2).union(spk_wire(0,-1.2).extrude(-(H-1.2)))
    b=b.cut(spk_wire(-t,-f-back).extrude(-H))
    for x,y,d in SPKH: b=b.union(cyl(x,y,-f-back-4,d+5,4.6)).cut(cyl(x,y,-20,d,20-f))       # collars that seat the speaker
    for x,y,a in ((22,-3,6),(22,-61,-16),(100,7,6),(100,-38.5,-16),(180,-3,90)):           # clip towers
        b=b.union(cq.Workplane('XY').box(9,3,H+4-f-back,centered=(True,True,False)).rotate((0,0,0),(0,0,1),a).translate((x,y,-H-4)))
        b=b.union(cq.Workplane('XY').box(9,4.6,2,centered=(True,True,False)).rotate((0,0,0),(0,0,1),a).translate((x,y,-H-4)))
    if not mesh: b=b.cut(spk_wire(-4,.01).extrude(-.41))
    return cq.Workplane(b.val().scale(S))
# ------------------------------------------------------------------ front bumper side support
SUP=[(-4,-2),(110,3),(113,-86),(62,-87),(28,-47),(-2,-48)]
def support():
    D=16; t=2.6
    b=cq.Workplane('XY').polyline(SUP).close().extrude(D).edges('|Z').fillet(3)
    inn=cq.Workplane('XY').polyline(SUP).close().offset2D(-t).extrude(D,both=True).translate((0,0,D+t))
    b=b.cut(inn)
    lat=None
    for a,c0 in ((43,0),(-47,0)):
        for i in range(-9,10):
            r=cq.Workplane('XY').box(260,1.8,D-t-2,centered=(True,True,False)).translate((0,i*17.2,t)).rotate((0,0,0),(0,0,1),a).translate((56,-38,0)); lat=r if lat is None else lat.union(r)
    b=b.union(lat.intersect(cq.Workplane('XY').polyline(SUP).close().offset2D(-1).extrude(D)))
    for x,y in ((16.5,-25),(94,-22),(70,-60)): b=b.union(cyl(x,y,0,24,D-1))
    for x,y in ((16.5,-25),(94,-22),(70,-60)): b=b.cut(cyl(x,y,D-4,18.5,9)).cut(cq.Workplane('XY').box(13,13,60).edges('|Z').fillet(1.5).translate((x,y,0)))
    # foot flange below the plate, on five fins
    foot=(cq.Workplane('XY').moveTo(63,-103).lineTo(72,-100).lineTo(112,-101).lineTo(114,-104).threePointArc((92,-111.5),(66,-110)).close().extrude(D))
    b=b.union(foot)
    for x in (73,81,90,99,109): b=b.union(box(x-1.2,-103,0,x+1.2,-85,D))
    b=b.union(poly([(62,-86),(113,-85),(113,-103),(74,-103)],t))
    return cq.Workplane(b.val().scale(.985))
# ------------------------------------------------------------------ front plate base
PW=556; SAG=28
def plate():
    # six flat panels following the bumper, from the five fold lines in the photo
    X=[0,86,182,280,378,474,PW]; c=PW/2
    f=lambda x: SAG*(1-((x-c)/c)**2); Z=[f(x) for x in X]
    t=3; D=14; HB=152; HM=160
    prof=[(x,z) for x,z in zip(X,Z)]
    def sheet(o0,o1,y0,y1): # prism following the facets between offsets o0..o1
        return cq.Workplane('XZ',origin=(0,y1,0)).polyline([(x,z+o0) for x,z in prof]+[(x,z+o1) for x,z in prof[::-1]]).close().extrude(y1-y0)
    out=(cq.Workplane('XY',origin=(0,0,-60)).moveTo(12,0).lineTo(PW-12,0).threePointArc((PW-3.5,3.5),(PW,12)).lineTo(PW,HB-12).threePointArc((PW-3.5,HB-3.5),(PW-12,HB))
        .threePointArc((c,HM),(12,HB)).threePointArc((3.5,HB-3.5),(0,HB-12)).lineTo(0,12).threePointArc((3.5,3.5),(12,0)).close())
    solid=lambda d,h=150:(out if not d else out.offset2D(d)).extrude(h)
    o=lambda d:(cq.Workplane('XY',origin=(0,0,-60)).moveTo(12,0).lineTo(PW-12,0).threePointArc((PW-3.5,3.5),(PW,12)).lineTo(PW,HB-12).threePointArc((PW-3.5,HB-3.5),(PW-12,HB))
        .threePointArc((c,HM),(12,HB)).threePointArc((3.5,HB-3.5),(0,HB-12)).lineTo(0,12).threePointArc((3.5,3.5),(12,0)).close())
    prism=lambda d:(o(d).offset2D(d).extrude(150) if d else o(0).extrude(150))
    full=sheet(-D,1.0,-5,200).intersect(prism(0))
    b=full.cut(sheet(0,20,-5,200).intersect(prism(-3)))                 # 1 mm rim standing proud of the face
    b=b.cut(sheet(-D-5,-t,-5,200).intersect(prism(-3)))                 # hollow back
    # 45 degree wedge under the top wall, so the piece prints standing up without support
    for x0,x1,z0,z1 in zip(X[:-1],X[1:],Z[:-1],Z[1:]):
        w=(cq.Workplane('YZ',origin=(x0,0,z0)).polyline([(200,-t+.2),(134,-t+.2),(146,-D),(200,-D)]).close().workplane(offset=x1-x0).center(0,z1-z0).polyline([(200,-t+.2),(134,-t+.2),(146,-D),(200,-D)]).close().loft(combine=True,ruled=True))
        b=b.union(w.intersect(prism(0)))
    for x in X[1:-1]:                                                    # fold grooves
        b=b.cut(cq.Workplane('XY').box(1.2,220,1.6).translate((x,75,f(x)))) .union(box(x-1.2,2,f(x)-8,x+1.2,150,f(x)-t+.6))
    def zf(x):
        for x0,x1,z0,z1 in zip(X[:-1],X[1:],Z[:-1],Z[1:]):
            if x0<=x<=x1: return z0+(z1-z0)*(x-x0)/(x1-x0)
    k=PW/565
    def rib(x,y,r,z,h):      # teardrop and rib under each boss, so the piece prints standing up
        a=r*.7071
        return poly([(x-a,y-a),(x,y-1.4142*r+0),(x+a,y-a),(x,y)],h,z-D).union(box(x-1.2,1,z-D,x+1.2,y-r*.9,z-D+h))
    for x,y in ((16,130),(25,20),(138,129),(141,32),(428,133),(425,35),(550,136),(541,27)):
        x*=k; z=zf(min(x,PW-1)); b=b.union(cyl(x,y*.98,z-D,8,D-1)).union(rib(x,y*.98,4,z,D-1)).union(cyl(x,y*.98,z-.5,8,1.5)).cut(cyl(x,y*.98,z-D-9,3.6,40))
    for x,y in ((105,143),(111,20),(462,147),(458,25)):
        x*=k; b=b.cut(cyl(x,y*.98,zf(x)-20,2.8,40))
    for x,y in ((139,71),(429,74)):                                       # bumper bolt recesses
        x*=k; y*=.98; z=zf(x); b=b.union(cyl(x,y,z-D,35,D-t+.5)).union(rib(x,y,17.5,z,D-t+.5)).cut(cyl(x,y,z-D+3,29,40)).union(cyl(x,y,z-D+2.5,17,2)).cut(cyl(x,y,z-40,7,80))
    return cq.Workplane(b.val())
# ------------------------------------------------------------------ inner sill strip
def strip():
    L=688
    # section, X across, Z up. Read left to right in the photo: outer lip, step, two beads, wide face
    top=[(-42,3),(-40.2,4),(-29.5,4),(-28.6,6.6),(-26.4,7.4),(-24.6,6.2),(-23.6,5),(-20,5),(-19,8),(-17,9.2),(-15,9.2),(-14,8.6)]
    w=(cq.Workplane('XZ').moveTo(-42,0).lineTo(-42,3).lineTo(-40.8,4).lineTo(-29.5,4).lineTo(-28.6,6.6).threePointArc((-26.4,7.6),(-24.4,6.2)).lineTo(-23.6,5).lineTo(-20,5).lineTo(-19,8.2).threePointArc((-16.8,9.4),(-14.2,8.8))
       .threePointArc((10,8.6),(27,5)).threePointArc((29.4,3.6),(30,1)).lineTo(30,-3).lineTo(27.8,-3).lineTo(27.6,1.6)
       .threePointArc((10,6),(-13,6.4)).lineTo(-17,6.4).lineTo(-18.6,2.4).lineTo(-25,2.4).lineTo(-26.4,4.4).lineTo(-27.6,1.6).lineTo(-39.6,1.6).lineTo(-39.6,0).close())
    b=w.extrude(-L)
    b=b.cut(box(-60,610,-20,-28.9,L+1,30)).cut(poly([(-60,592),(-41.9,592),(-28.9,610),(-28.9,640),(-60,640)],50,-20))
    b=b.cut(cq.Workplane('XY',origin=(0,0,-20)).moveTo(-60,L+5).lineTo(-60,L-8).lineTo(-28,L-5).threePointArc((5,L),(31,L-3)).lineTo(50,L+5).close().extrude(60))
    for i in range(6):                                                   # clip rails, six clips per BMW's list
        y=40+i*121.5; b=b.union(box(-10,y-9,-1,-8,y+9,7).union(box(8,y-9,-1,10,y+9,6.8)).union(box(-10,y-9,-1,-5.5,y+9,.8)).union(box(5.5,y-9,-1,10,y+9,.8)))
    return b

# ------------------------------------------------------------------ draft 2: true size
# Everything above was traced with floor tiles taken as 337 mm. The door triangle (150.7 mm, measured on the sizing sheet)
# lies on the same floor and makes them 310; see calib.py. The speaker cover follows the size used in the door (307).
TILE=310/337; TILE_SPK=307/337
def _size(f,k): return lambda *a,**q: cq.Workplane(f(*a,**q).val().scale(k))
vent,vent_flap,support,plate,strip=[_size(f,TILE) for f in(vent,vent_flap,support,plate,strip)]
speaker=_size(speaker,TILE_SPK)
