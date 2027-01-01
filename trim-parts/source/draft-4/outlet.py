"""Cabin air outlet, redrawn 2026-12-29 from two pictures of the same part lying at two places on the floor (heights come from the shift between them)."""
from lib import *
# local frame: x across, y up, z out of the flange toward the screw posts; (0,0) = post beside the straight edge
LOC=None
def pl(pts,z0,z1): return cq.Workplane('XY',origin=(0,0,z0)).polyline(pts).close().extrude(z1-z0)
def outline(d=0):
    return (cq.Workplane('XY').moveTo(-3.5,-6.7).lineTo(-7,84).threePointArc((-2.4,96.6),(9,102.2)).lineTo(88,102.2)
        .threePointArc((99.5,97),(105,84)).threePointArc((109.3,45),(103,-6.7)).close())
def winpts():
    return (cq.Workplane('XY').moveTo(2.4,6.6).lineTo(.2,80).threePointArc((3.5,89.5),(12.5,93.8)).lineTo(83,93.8)
        .threePointArc((92.6,90),(97,81)).threePointArc((101,45),(97.6,6.6)).close())
T=2.6; D=27.
def build():
    fl=outline().extrude(-T)
    house=winpts().offset2D(1.8).extrude(-D)
    b=fl.union(house).cut(winpts().extrude(-D-1)).cut(winpts().extrude(5))
    core=winpts().extrude(-D).union(winpts().extrude(30))
    add=box(-9,120,44.4,51.9,-T-.4,0)                                                # middle bar
    X=[6.0,20.4,35.9,51.4,67.3,82.6,94.4]
    for y0,yt,yh in((51.9,75.8,84.2),(6.6,31.3,39.5)):                               # two windows: bar edge, lower rail, hinge rail
        for x in X:
            f=yz([(y0-.5,0),(yt,-7),(yh,8.6),(yh+1.6,8.6),(yh+1.6,4),(yt+3.2,-9.5),(y0+13,-19.5),(y0-.5,-24.5)],x-.8,x+.8); add=add.union(f)
        add=add.union(box(4.2,96.2,yh-.6,yh+2.2,7.2,9.2)).union(box(4.2,97.2,yt-.8,yt+.8,-8,-6.2))      # hinge rail stands proud of the flange, thin rail below it
        for x in(.0,97.0): pass
        add=add.union(box(-2,6,yt-1.4,yt+1.4,-8.4,-5.6)).union(box(94,104,yt-1.4,yt+1.4,-8.4,-5.6))     # rail ends in the housing walls
    b=b.union(add.intersect(core.union(box(4,97,0,95,-1,12))))
    for x in(18,75.5):                                                              # clip tabs with slots
        for y,h in((-1.4,5.2),(47.6,6)):
            b=b.union(box(x-7.5,x+7.5,y-h/2,y+h/2,-.2,1.6)).cut(box(x-4.8,x+4.8,y-1.5,y+1.5,-T-1,2))
    for x in(0,96): b=b.union(cyl((x,0,-T),(0,0,1),7,T+14.8)).cut(cyl((x,0,0),(0,0,1),5.2,20)).cut(cyl((x,0,-9),(0,0,1),2.6,20))
    return cq.Workplane(max(b.solids().vals(),key=lambda q:q.Volume()))
def flap(y0,yh): # soft flap: hangs behind the fins from the hinge rail, closed against their curved rear edges
    from shapely.geometry import LineString
    g=LineString([(yh+2,3.2),(yh-5,-10.8),(y0+14,-21),(y0+1.5,-26)]).buffer(.6,cap_style=2,join_style=2)
    w=yz(list(g.exterior.coords)[:-1],7.2,93.6)
    return cq.Workplane(w.val())
PL=cq.Location(cq.Plane(origin=(626.7,3046,351.7),xDir=(-1,0,0),normal=(0,1,0)))
mv=lambda w:cq.Workplane(w.val().moved(PL))
SRC="the owner's photo of two loose outlets, camera matched to the floor tiles; the two copies seen from two sides give the depths (both agree within 1 mm)"
@part('trim_cabin_air_outlet','Cabin air outlet','Rear body','left with a mirrored right','#2a2b2d','ABS','detailed','trim_cabin_air_outlet','64228390234: '+SRC,'master position','cabin-air-outlet','','64228390234')
def _o(): return mv(build())
@part('trim_cabin_air_outlet_flap_upper','Cabin air outlet flap, upper','Rear body','left with a mirrored right','#1c1c1d','rubber','detailed','trim_cabin_air_outlet_flap_upper','seen through the outlet in the same photo','with the outlet','cabin-air-outlet')
def _fu(): return mv(flap(51.9,84.2))
@part('trim_cabin_air_outlet_flap_lower','Cabin air outlet flap, lower','Rear body','left with a mirrored right','#1c1c1d','rubber','detailed','trim_cabin_air_outlet_flap_lower','seen through the outlet in the same photo','with the outlet','cabin-air-outlet')
def _fl(): return mv(flap(6.6,39.5))
if __name__=='__main__':
    cq.exporters.export(build(),'outlet_loc.stl',tolerance=.06,angularTolerance=.16); save()
