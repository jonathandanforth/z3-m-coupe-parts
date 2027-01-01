"""Shared helpers. Every shape is built straight in the car's axes (mm)."""
from OCP.BRepTools import BRepTools
import cadquery as cq, math, trimesh, os, sys
V=cq.Vector
OUT='project/w/n6/car/' if os.environ.get('CAR') else 'project/w/n6/out/'
def ss(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def xz(pts,y0,y1):  # polygon in x,z swept along y
    return cq.Workplane('XZ',origin=(0,y1,0)).polyline(pts).close().extrude(y1-y0)
def xy(pts,z0,z1): return cq.Workplane('XY',origin=(0,0,z0)).polyline(pts).close().extrude(z1-z0)
def yz(pts,x0,x1): return cq.Workplane('YZ',origin=(x0,0,0)).polyline(pts).close().extrude(x1-x0)
def box(x0,x1,y0,y1,z0,z1): return cq.Workplane('XY').box(x1-x0,y1-y0,z1-z0,centered=False).translate((x0,y0,z0))
def cyl(c,d,r,h,r2=None):
    return cq.Workplane(cq.Solid.makeCylinder(r,h,V(*c),V(*d)) if r2 is None else cq.Solid.makeCone(r,r2,h,V(*c),V(*d)))
def rbox(x0,x1,y0,y1,z0,z1,r,ax='|Y',e=0,face=None):
    b=box(x0,x1,y0,y1,z0,z1).edges(ax).fillet(r)
    return b.faces(face).edges().fillet(e) if e else b
def loc(o,n,xd=None):
    n=V(*n).normalized()
    if xd is None: xd=V(0,0,1) if abs(n.z)<.9 else V(1,0,0)
    else: xd=V(*xd)
    xd=(xd-n*xd.dot(n)).normalized()
    return cq.Location(cq.Plane(origin=o,xDir=xd.toTuple(),normal=n.toTuple()))
def at(w,o,n,xd=None): return cq.Workplane(cq.Compound.makeCompound([s.moved(loc(o,n,xd)) for s in w.solids().vals()]))
def many(l): return cq.Workplane(cq.Compound.makeCompound([s for w in l for s in w.solids().vals()]))
def mir(w): return cq.Workplane(cq.Compound.makeCompound([s.mirror('YZ') for s in w.solids().vals()]))
R=[]
def part(name,title,area,sides,color,material,detail,replaces,source,position,cat='',switch='',bmw=''):
    def deco(f): R.append(dict(name=name,title=title,area=area,side=sides,color=color,material=material,detail=detail,replaces=replaces,source=source,position=position,catalog_folder=cat,switch=switch,bmw_numbers=bmw,fn=f)); return f
    return deco
def export1(n,x):
    import numpy as np
    s=x.solids().vals(); c=cq.Workplane(s[0] if len(s)==1 else cq.Compound.makeCompound(s))
    cq.exporters.export(c,OUT+n+'.step')
    tol=.06; ang=.16
    while 1:
        BRepTools.Clean_s(c.val().wrapped); cq.exporters.export(c,OUT+n+'.stl',tolerance=tol,angularTolerance=ang); m=trimesh.load(OUT+n+'.stl')
        if not m.is_watertight: # drop stray zero-area triangles the mesher leaves at a tangent edge
            p=[q for q in m.split(only_watertight=False) if len(q.faces)>3]
            if p and all(q.is_watertight for q in p): m=trimesh.util.concatenate(p); m.export(OUT+n+'.stl')
        if len(m.faces)<(65000 if n.startswith(('side_flap','soundproofing')) else 20000) or tol>1: break
        tol*=1.4; ang*=1.35

    return s,m
def save(only=None):
    import sys,time
    for r in R:
        if only and r['name'] not in only: continue
        t=time.time()
        try: w=r['fn']()
        except Exception as e: print('FAIL',r['name'],type(e).__name__,str(e)[:160],flush=True); continue
        for sd in (['left','right'] if r['side']=='left with a mirrored right' else ['one']):
            x=w if sd!='right' else mir(w); n=r['name']+('' if sd=='one' else '_'+sd)
            s,m=export1(n,x)
            print(f'{n}: solids {len(s)} valid {all(i.isValid() for i in cq.importers.importStep(OUT+n+'.step').solids().vals())} tri {len(m.faces)} wt {m.is_watertight} vol {m.volume/1000:.1f} box {m.bounds.round(0).tolist()} {time.time()-t:.0f}s',flush=True)
