"""Loose parts from the owner's photo, redrawn 2026-12-29 after matching the camera to the floor tiles. Local frame: photo plane, z toward the camera."""
import numpy as np
from lib import *
def P0(pts,h,z=0): return cq.Workplane('XY',origin=(0,0,z)).polyline(pts).close().extrude(h)
SRC="the owner's photo, camera matched to the floor tiles (310 mm, from the measured door triangle)"
# ---------------------------------------------------------------- front bumper side support
SUP=[(0,0),(101.6,.3),(102.6,-81.8),(56.8,-79.5),(26,-42.2),(-.6,-41.4)]
def support():
    D=14.6; t=2.4; base=lambda:cq.Workplane('XY').polyline(SUP).close()
    b=base().extrude(D).edges('|Z').fillet(2.6); b=b.cut(base().offset2D(-t).extrude(D).translate((0,0,t)))
    lat=None; ang=math.degrees(math.atan2(12.45,10.05)); pitch=20.1*math.sin(math.radians(ang)); N=(41.8,-44.9)
    for a in(ang,-ang):
        for i in range(-7,8):
            r=cq.Workplane('XY').box(300,1.7,D-t-1.6,centered=(True,True,False)).rotate((0,0,0),(0,0,1),a).translate((N[0]+i*20.1,N[1],t)); lat=r if lat is None else lat.union(r)
    b=b.union(lat.intersect(base().offset2D(-1).extrude(D)))
    H=((16.4,-21.6),(84.4,-21.4),(64.5,-54))
    for x,y in H: b=b.cut(cyl((x,y,t),(0,0,1),9.8,D)).union(cyl((x,y,0),(0,0,1),9.8,D-.8))
    for x,y in H: b=b.cut(cyl((x,y,D-4.5),(0,0,1),8.2,9)).cut(box(x-6.2,x+6.2,y-6,y+6,-5,40).edges('|Z').fillet(1.5))
    foot=P0([(63.5,-90.5),(68,-91.8),(100,-93.3),(102.4,-95.6),(76,-105.2),(71.5,-105.6),(59.5,-102),(54.6,-94)],D)      # foot, pointed like in the photo
    b=b.union(foot)
    for x in(66.2,70.6,77.6,86.4,95.6,101.4): b=b.union(box(x-1.1,x+1.1,-95,-79,0,D))
    b=b.union(P0([(57.2,-79),(102.6,-81),(102,-94),(66,-93)],t))
    return cq.Workplane(max(b.solids().vals(),key=lambda q:q.Volume()))
# ---------------------------------------------------------------- front plate base
SAG=13.5; C=259.; Y0=0.; YC=139.; YE=132.
FX=[-261.,-180.,-93.,0.,93.,180.,261.]              # fold lines at half height; they fan out upward by 3%
BEND=0. # how far the ends swing back when the plate is screwed to the bumper
def zz(x):
    b=np.interp(x,FX,[-BEND*(q/250.)**2 for q in FX]) if BEND else 0.
    return float(np_interp(x)+b)
def np_interp(x):
    import numpy as np; return np.interp(x,FX,[SAG*(1-(a/C)**2) for a in FX])
def fan(x,y): return x*(1+.032*(y-66)/132)
def plate():
    t=3; D=14
    # a slab built from six flat panels, each a prism between slanted folds
    def slab(o0,o1,grow=0):
        w=[]
        for y in(-8.,YC+12):
            p=[(fan(x,y),zz(x)) for x in FX]; w.append(cq.Wire.makePolygon([V(x,y,z+o0) for x,z in p]+[V(x,y,z+o1) for x,z in p[::-1]],close=True))
        return cq.Workplane(cq.Solid.makeLoft(w,True))
    def outw(d): 
        a,b,e=fan(259,0),fan(259,YE),11
        return (cq.Workplane('XY',origin=(0,0,-60)).moveTo(-a+e,0).lineTo(a-e,0).threePointArc((a-3,3),(a+.3,e)).lineTo(b-.2,YE-e).threePointArc((b-3.4,YE-3.2),(b-e,YE))
            .threePointArc((0,YC),(-b+e,YE)).threePointArc((-b+3.4,YE-3.2),(-b+.2,YE-e)).lineTo(-a-.3,e).threePointArc((-a+3,3),(-a+e,0)).close())
    pr=lambda d:(outw(0).offset2D(d) if d else outw(0)).extrude(150)
    b=slab(-D,1.).intersect(pr(0)).cut(slab(0,20).intersect(pr(-2.6))).cut(slab(-D-6,-t).intersect(pr(-3)))
    for x in FX[1:-1]:
        g=cq.Workplane(cq.Solid.makeLoft([cq.Wire.makePolygon([V(fan(x,y)+dx,y,zz(x)+dz) for dx,dz in((-.6,-.9),(.6,-.9),(.6,1.2),(-.6,1.2))],close=True) for y in(3,YC-3)],True)).intersect(pr(-2.7)); b=b.cut(g)
        r=cq.Workplane(cq.Solid.makeLoft([cq.Wire.makePolygon([V(fan(x,y)+dx,y,zz(x)+dz) for dx,dz in((-1.1,-7),(1.1,-7),(1.1,-t+.5),(-1.1,-t+.5))],close=True) for y in(1,YC-1)],True)).intersect(pr(-1)); b=b.union(r)
    O=63.5
    def boss(x,y,d,h,dp):
        z=zz(x/(1+.032*(y-66)/132)); return cyl((x,y,z-D),(0,0,1),d/2,D-1),cyl((x,y,z-h),(0,0,1),d/2-1.6,20),cyl((x,y,z-60),(0,0,1),dp/2,90)
    for s in(1,-1):
        for x,y in((242.7,52.1+O),(234.4,-46.9+O),(131.7,46.4+O),(127.6,-41.5+O)): u,k,h=boss(s*x,y,8,1.6,3.4); b=b.union(u).cut(k).cut(h)
        for x,y in((161.2,59.5+O),(156.4,-50.4+O)): _,_,h=boss(s*x,y,8,1,2.6); b=b.cut(h)
        x,y=s*131.5,-6.6+O; z=zz(x); b=b.union(cyl((x,y,z-D),(0,0,1),16,D-t+.5)).cut(cyl((x,y,z-D+3),(0,0,1),13.2,40)).union(cyl((x,y,z-D+2.5),(0,0,1),7.8,2)).cut(cyl((x,y,z-40),(0,0,1),3.2,80))
    return cq.Workplane(max(b.solids().vals(),key=lambda q:q.Volume()))
# ---------------------------------------------------------------- inner sill strip: old section, straight ends
def strip():
    import sys,inspect; sys.path.insert(0,'project/w'); import parts as p
    s=inspect.getsource(p).split('def strip():')[1].split('# ---')[0]
    L=[l for l in s.split('\n') if not l.strip().startswith("b=b.cut(cq.Workplane('XY',origin=(0,0,-20)).moveTo(-60,L+5)")]
    ns=dict(vars(p)); exec('def strip():'+'\n'.join(L),ns); w=ns['strip'](); k=310/337
    w=cq.Workplane(w.val().scale(k)); 
    return w.cut(P0([(-80,628.6),(-29,628.6),(40,631.4),(40,660),(-80,660)],80,-30))
if __name__=='__main__':
    for n,f in(('support',support),('plate',plate),('strip',strip)):
        w=f(); cq.exporters.export(w,f'loc_{n}.stl',tolerance=.08,angularTolerance=.2); m=trimesh.load(f'loc_{n}.stl'); print(n,len(w.solids().vals()),w.val().isValid(),m.is_watertight,len(m.faces),m.bounds.round(1).tolist())
