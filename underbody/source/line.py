"""Puts gearbox, clutch and driveshaft on the engine set's crankshaft line. The parts are drawn level on X -3, Z 322 in drive2.py and trans.py.
Line of engine bay 4.6, measured on its crankshaft, flywheel and seals: X -6, Z = 335.5 - 0.0501 (Y - 75), 2.9 deg down to the rear."""
from lib import *
A0=math.atan(.0501); X0,Z0=-6.,335.5-.0501*(24-75)
DS=7.48   # along the line, from the friction plate of engine bay 4.6
def L(p):
    x,y,z=p; c,s=math.cos(A0),math.sin(A0); y+=DS-24; z-=322; return (x+X0+3,24+y*c+z*s,Z0-y*s+z*c)
def lay(s): return s.translate(V(X0+3,DS,Z0-322)).rotate(V(0,24,Z0),V(1,24,Z0),-math.degrees(A0))
def wrap(n,f):
    g=PARTS[n]['fn']; PARTS[n]['fn']=lambda:(lambda s:f(s.val() if isinstance(s,W) else s))(g())
C0=np.array(L((-3,874,322))); J1=np.array((-4.5,1566.,277.)); J2=np.array((-3.,2094.,295.))   # flex disc, middle joint, joint at the differential
def seg(a,b,ya):
    """moves something drawn on the level line so that its point at ya lands on a and it points at b"""
    d=(b-a)/np.linalg.norm(b-a); rz=-math.degrees(math.atan2(d[0],d[1])); rx=math.degrees(math.asin(d[2]))
    return lambda s:s.translate(V(3,-ya,-322)).rotate(V(0,0,0),V(1,0,0),rx).rotate(V(0,0,0),V(0,0,1),rz).translate(V(*map(float,a)))
S1=seg(C0,J1,874); S1b=(lambda d:seg(J1-d*692,J1+d,874))((J1-C0)/np.linalg.norm(J1-C0)); S2=seg(J1,J2,1566)
def install():
    if 'laid' in PARTS['gearbox']: return
    PARTS['gearbox']['laid']=1
    for n in('gearbox gearbox_bolts gearbox_plugs gearbox_shift_rod gearbox_output_flange flex_disc flex_disc_bolts clutch_disc clutch_pressure_plate clutch_bolts clutch_release_bearing clutch_fork clutch_ball_pin '
             'clutch_fork_clip gearbox_input_shaft clutch_slave_cylinder clutch_slave_bolts shift_arm_front_bush shift_arm_pin shift_rod_joint').split(): wrap(n,lay)
    wrap('gearbox_mount',lambda s:lay(s.translate(V(-X0-3,0,0))))
    for n in('driveshaft_front','driveshaft_slide_nut'): wrap(n,S1)
    wrap('driveshaft_spline',S1b); wrap('driveshaft_rear',S2)
    for n in('driveshaft_rear_flange','driveshaft_flange_bolts','differential_input_flange'): wrap(n,lambda s:s.translate(V(0,0,J2[2]-322)))
    # scallop in the edge of the bell beside the rear exhaust flange and its nut
    wrap('gearbox',lambda s:s.cut(cyl((-193.1,403.3+.454*-10,329.4+8.9),(-193.1,403.3+.454*32,329.4-28.5),15.5)))
    from drive2 import cross
    PARTS['driveshaft_joint_crosses']['fn']=lambda:group(cross(*map(float,J1)),cross(*map(float,J2)))
    PARTS['gearbox']['source']+='; line follows engine bay 4.6 (photos and scan of the open hood)'
install()
