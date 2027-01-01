"""Mesh cuts: openings in the shell for the parts that sit in them. Largest pieces kept."""
from clashlib import *
import numpy as np,os
from build123d import import_brep,export_stl
from manifold3d import Manifold as M,Mesh,OpType
def ld(n): return mf(trimesh.load(f'n6/{n}.stl'),n)
def cutter(c):
    P=[]
    for k in import_brep(f'v6/cut_{c}.brep').solids(): export_stl(k,'work/c.stl',tolerance=.05); P.append(mf(trimesh.load('work/c.stl')))
    return M.batch_boolean(P,OpType.Add)
def sv(n,m,keep=.002):
    P=m.decompose(); v=max(p.volume() for p in P); P=[p for p in P if p.volume()>keep*v]; T=[]
    for p in P: g=p.to_mesh(); t=trimesh.Trimesh(np.array(g.vert_properties)[:,:3],np.array(g.tri_verts)); T.append(t)
    q=trimesh.util.concatenate(T); q.export(f'n6/{n}.stl'); print(n,len(P),round(sum(p.volume() for p in P)/1e3,1),all(t.is_watertight for t in T))
def grow(m,d=.4):   # shifted copies: a cheap clearance
    return M.batch_boolean([m.translate((a*d,b*d,c*d)) for a,b,c in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))],OpType.Add)
COL=trimesh.load('interior/stl/steering_column_cover_upper.stl'); COL.apply_translation((12,-16,-30)); COLL=trimesh.load('interior/stl/steering_column_cover_lower.stl'); COLL.apply_translation((12,-16,-30))
hull=lambda t:mf(trimesh.util.concatenate([t]).convex_hull)
J=[('dash_body',[cutter('center'),grow(ld('vent_wheels'))]),('driver_cover',[cutter('left'),cutter('center'),grow(hull(COL),1.2),grow(hull(COLL),1.2),grow(ld('instrument_tunnel')),grow(ld('switch_pocket_1'),.3)]),('passenger_cover',[cutter('right'),cutter('center')]),('cover_flange',[cutter('left'),cutter('right'),cutter('center')]),('cluster_lens',[grow(ld('instrument_tunnel'),.2)]),('instrument_tunnel',[grow(ld('switch_pocket_1'),.3)]),('radio_blank_cover',[])]
for n,c in J:
    m=ld(n)
    for k in c: m=m-k
    if c: sv(n,m)
t=trimesh.load('n6/instrument_tunnel.stl').convex_hull; t.apply_translation((0,-3.5,0)); sv('driver_cover',ld('driver_cover')-mf(t))
