"""Shared helpers. Car axes: mm, +X car's left (driver), +Y rear, +Z up, zero on the ground under the front axle.
Console frame C: x rear, y passenger, z up, as measured in the phone scan. TC moves it into the car."""
from build123d import *
import numpy as np, math
TC=Location((-46,1565,482),(0,0,90))
LIDC=Location((0,0,22),(0,-2.1,0))      # the console lid's own axes, tipped 2.1 deg in the scan
REG=[]
MOVED={k:'doors' for k in('door_coin_box','door_molding')}|{k:'frames' for k in('seat_side_cover_inner','seat_front_skirt','seat_frame','belt_buckle_stalk')}|{k:'footwell' for k in('kick_panel','kick_panel_buttons','hood_release_lever')}|{k:'pedals' for k in('foot_rest','gas_pedal','clutch_pedal_pad','brake_pedal_pad','floor_mat','floor_mat_binding')}|{k:'trims2' for k in('sill_carpet','door_sill_tread','side_carpet_rear','floor_carpet','floor_carpet_right','bulkhead_carpet_center','tunnel_carpet','belt_height_rail')}|{k:'column' for k in('steering_column_tube','column_cover_upper','clutch_pedal_arm','brake_pedal_arm','steering_shaft')}     # name: module that makes it now; the old line in the older module is passed over
MOVED|={k:'carpets' for k in('floor_carpet','floor_carpet_right','bulkhead_carpet_center','tunnel_carpet','floor_mat','floor_mat_right','floor_mat_binding','floor_mat_binding_right','floor_mat_heel_pad')}|{f'floor_mat_m_{c}{s}':'carpets' for c in('light_blue','dark_blue','red','silver') for s in('','_right')}|{'floor_mat_locks':'carpets','belt_lap_webbing':'gone','door_handle_foot':'gone'}
MOVED|={k:'controls' for k in('turn_signal_stalk','wiper_stalk','cruise_control_stalk','stalk_markings','ignition_lock','ignition_lock_cylinder')}|{'quarter_trim':'cargorail'}|{k:'fuelpump' for k in('fuel_pump_cover','fuel_pump_ring','fuel_pump_lead')}
def add(name,title,area,sol,color,material,level,source,side='one',option='',mesh=None):
    import sys
    if name in MOVED and MOVED[name] not in sys.argv[1:] and MOVED[name]+'.py' not in sys.argv[0]: return
    if isinstance(sol,(list,ShapeList)): sol=Compound(children=list(sol)) if len(sol)>1 else sol[0]
    ss=sol.solids(); s=ss[0] if len(ss)==1 else Compound(ss)
    REG.append(dict(name=name,title=title,area=area,sol=s,color=color,material=material,level=level,source=source,side=side,option=option,n=len(ss),mesh=mesh))
    v=s.is_valid if isinstance(s.is_valid,bool) else s.is_valid()
    b=s.bounding_box(); print(f'{name:28s} n={len(ss)} valid={v} vol={sum(q.volume for q in ss)/1e3:9.1f} X{b.min.X:.0f}..{b.max.X:.0f} Y{b.min.Y:.0f}..{b.max.Y:.0f} Z{b.min.Z:.0f}..{b.max.Z:.0f}',flush=True)
def one(s):
    q=sorted(s.solids(),key=lambda t:-t.volume); return q[0]
def bx(x0,x1,y0,y1,z0,z1): return Pos((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)*Box(abs(x1-x0),abs(y1-y0),abs(z1-z0))
def fil(s,edges,r):
    for k in (1,.7,.45,.2):
        try:
            t=fillet(edges,r*k)
            if t.solids() and all(q.volume>0 for q in t.solids()): return t
        except Exception: pass
    print('  fillet skipped'); return s
def rbox(x0,x1,y0,y1,z0,z1,r=3,top=0,bot=0):
    s=bx(x0,x1,y0,y1,z0,z1)
    if r: s=fil(s,s.edges().filter_by(Axis.Z),r)
    if top: s=fil(s,s.faces().sort_by(Axis.Z)[-1].edges(),top)
    if bot: s=fil(s,s.faces().sort_by(Axis.Z)[0].edges(),bot)
    return s
def cyl(p,d,r,h):
    d=Vector(*d).normalized(); return Plane(origin=p,z_dir=d)*Cylinder(r,h,align=(Align.CENTER,Align.CENTER,Align.MIN))
def tube(path,r):
    w=Spline(*path) if len(path)>2 else Line(*path); return sweep(Plane(origin=w@0,z_dir=w%0)*Circle(r),path=w)
def oval(path,a,b,xd=(1,0,0)):
    w=Spline(*path); return sweep(Plane(origin=w@0,z_dir=w%0,x_dir=xd)*Ellipse(a,b),path=w)
def loops(secs,ruled=False):
    """Solid through closed smooth section curves."""
    return Solid.make_loft([Wire([Edge.make_spline([Vector(*p) for p in s],periodic=True)]) for s in secs],ruled)
def polyloft(secs,ruled=True):
    return Solid.make_loft([Wire.make_polygon([Vector(*p) for p in s],close=True) for s in secs],ruled)
def face_yz(pts,x,spl=False):
    e=Wire([Edge.make_spline([Vector(x,*p) for p in pts],periodic=True)]) if spl else Wire.make_polygon([Vector(x,*p) for p in pts],close=True)
    return Face(e)
def prx(pts,x0,x1,spl=False): return Solid.extrude(face_yz(pts,x0,spl),Vector(x1-x0,0,0))
def mx(s): return s.mirror(Plane.YZ)
