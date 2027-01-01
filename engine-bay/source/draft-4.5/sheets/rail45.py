"""front frame rail with the round mounting flange seen on two other Z3s with the nose off, and the small tray welded to its inner side"""
import sys,inspect;sys.path[:0]=['project/w/cad3','project/w/cad3/sheets','project/w/s2']
import re,trimesh,p3_ze
from p3_ze import *
s=open('project/w/cad3/p3_ze.py').read();i=s.index("@part('left-frame-rail'");i=s.index('def _():',i);j=s.index('\n# ------',i);s=s[i:j].replace('def _():','def rail():',1)
a=s.index('fl=cq.Workplane(P)');b=s.index('\n    add.append(fl)')
new='''fl=cq.Workplane(P).circle(63).extrude(4);fl=fuse(fl,cut(cq.Workplane(P).workplane(offset=3.5).circle(47).extrude(2.1),cq.Workplane(P).workplane(offset=-1).circle(39).extrude(9)));fl=cut(fl,cq.Workplane(P).workplane(offset=-1).circle(39).extrude(9))
    for a in(-1,1):
        for b in(-1,1):fl=cut(fl,cyl((x+a*44,-540,z+b*32),(0,-1,0),14,5.4))
    # the rail's front end widens to the flange: short round collar behind it
    col=cq.Workplane(cq.Plane(origin=(x,-518,z),xDir=(1,0,0),normal=(0,-1,0))).rect(67,113).workplane(offset=29).circle(56).loft();col=cut(col,cq.Workplane(cq.Plane(origin=(x,-517,z),xDir=(1,0,0),normal=(0,-1,0))).rect(62.4,108.4).workplane(offset=31).circle(53.4).loft());fl=fuse(fl,col)
    # tray on the inner side of the rail, beside the condenser
    tz=(396,438);bx=lambda x0,x1,y0,y1,z0,z1:cq.Workplane('XY',origin=((x0+x1)/2,(y0+y1)/2,z0)).rect(x1-x0,y1-y0).extrude(z1-z0)
    t=bx(302,345.2,-471,-417,*tz).edges('|Z').fillet(3);t=cut(t,bx(304.2,341,-468.8,-453,414,450).edges('|Z').fillet(2),bx(304.2,341,-452,-419.2,398.2,450).edges('|Z').fillet(4),cyl((322,-461,420),(0,0,-1),40,7));add.append(t)
    for yy in(-392,-352):add.append(cq.Workplane(cq.Plane(origin=(xm(yy)-33.5,yy,rails(yy)[3]-7),xDir=(0,1,0),normal=(-1,0,0))).slot2D(24,7).extrude(2.6))'''
s=s[:a]+new+s[b:]
g=vars(p3_ze).copy();g['cut']=g.get('cut') or cut;exec(s,g)
if __name__=='__main__':
    w=g['rail']();import cadquery as cq
    o='work/n45/';v=w.val();print(type(v),v.isValid(),round(v.Volume()/1e3,1),len(w.solids().vals()))
    cq.exporters.export(w,o+'step/left-frame-rail.step');cq.exporters.export(w,'work/lfr.stl',tolerance=.06,angularTolerance=.12)
    from sdfkit import save
    m=trimesh.load('work/lfr.stl');print(m.is_watertight,len(m.faces),m.bounds.round(0).tolist(),m.body_count);save(m,'left-frame-rail',18500,fine=26000)
