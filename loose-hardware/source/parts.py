"""The 14 kinds of loose hardware on the owner's sizing sheet, 30 Dec 2026. Each part: axis Z, head up (+Z), underside of head or washer at Z 0."""
import sys,math,os
from build123d import *
from bd_warehouse.thread import Thread
def cyl(r,z0,z1,r1=None):
    return Pos(0,0,z0)*(Cylinder(r,z1-z0,align=(Align.CENTER,Align.CENTER,Align.MIN)) if r1 is None else Cone(r,r1,z1-z0,align=(Align.CENTER,Align.CENTER,Align.MIN)))
def box(x0,x1,y0,y1,z0,z1): return Pos((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)*Box(x1-x0,y1-y0,z1-z0)
def rev(pts): return revolve(Plane.XZ*make_face(Polyline(*pts,close=True)),Axis.Z)
def dome(r,h,z):                      # rounded head, flat underside at z
    R=(r*r+h*h)/(2*h); return (Pos(0,0,z+h-R)*Sphere(R))&cyl(r+1,z,z+h+1)
def pan(r,h,z,f): return fillet(cyl(r,z,z+h).edges().group_by(Axis.Z)[-1],f)
def phillips(z,w,d,t):                # cross recess, tapered, top at z
    b=None
    for a in (0,90):
        s=Rot(0,0,a)*loft([Plane.XY.offset(z+.01)*Rectangle(w,t),Plane.XY.offset(z-d)*Rectangle(w*.45,t*.7)]); b=s if b is None else b+s
    return b+cyl(w*.2,z-d-.15,z)
def one(s):
    q=sorted(s.solids(),key=lambda a:-a.volume); return q[0]
def screw(maj,core,p,L,point,tip=.9,wid=.12,z0=0.0,plain=.4):
    """thread from z0 down to z0-L. point: length of the cone, 0 = blunt end"""
    body=cyl(core/2,z0-L,z0)
    th=Thread(apex_radius=maj/2,apex_width=wid,root_radius=core/2-.06,root_width=p*.62 if core/maj>.68 else p*.5,pitch=p,length=L-plain,end_finishes=('fade','fade'),hand='right')
    s=body+Pos(0,0,z0-L)*th
    if point:
        e=rev([(0,z0-L),(.25,z0-L),(maj/2+.05,z0-L+point),(maj/2+.05,z0+1),(0,z0+1)]); s=s&e
    else: s=s&rev([(0,z0-L),(core/2*tip+.1,z0-L),(maj/2+.05,z0-L+1.1),(maj/2+.05,z0+1),(0,z0+1)])
    return s
def washer(ro,ri,t,z,cone=0):
    if not cone: w=cyl(ro,z,z+t); w=fillet(w.edges(),t*.22)
    else: w=rev([(ri,z+cone),(ro,z),(ro,z+t),(ri,z+t+cone)]); return w
    return w-cyl(ri,z-1,z+t+1)
def hexa(af,z0,z1,ch=True):
    h=extrude(Plane.XY.offset(z0)*RegularPolygon(af/2,6,major_radius=False),z1-z0)
    if ch: k=(af/math.sqrt(3)-af/2)*.55; h=h&rev([(0,z0),(af/math.sqrt(3)+.1,z0),(af/math.sqrt(3)+.1,z1-k),(af/2-.12,z1),(0,z1)])
    return h
def knob():
    H=3.2; head=fillet(cyl(9.2,0,H).edges().group_by(Axis.Z)[-1],1.15); head=fillet(head.edges().group_by(Axis.Z)[0],.3)
    head-=box(-12,12,-.68,.68,H-1.0,H+1)                       # slot for a coin
    head-=rev([(0,-.1),(8.1,-.1),(7.7,.55),(0,.55)])            # dished underside
    w,d,n,pi,z1=3.2,2.6,8,1.72,-5.2                           # half width over teeth, half depth, teeth, pitch
    neck=box(-3.4,3.4,-d,d,z1,.8)
    pts=[(2.35,z1+.1)]
    for i in range(n):
        z=z1-i*pi; pts+=[(2.35,z-.15),(w,z-pi*.82),(2.35,z-pi)]   # flat side faces the head, so it holds
    ze=z1-n*pi; pts+=[(2.75,ze),(1.55,ze-2.0),(0,ze-2.0),(0,z1+.1)]
    half=extrude(Plane.XZ*make_face(Polyline(*pts,close=True)),d,both=True)
    sh=half+mirror(half,Plane.YZ)
    tip=loft([Plane.XY.offset(ze)*Rectangle(20,2*d),Plane.XY.offset(ze-2.0)*Rectangle(20,2*d-1.9)]); sh=(sh&box(-9,9,-9,9,ze,5))+(sh&tip)
    for s in(-1,1):
        sh-=box(-1.15,1.15,s*d-1.4*(s>0),s*d+1.4*(s<0),ze-.3,z1-.3)   # long recess in both flat sides
        sh-=box(s*2.3-(2 if s<0 else 0),s*2.3+(2 if s>0 else 0),-.22,.22,ze-.4,z1-.2)  # split through the rows of teeth
    return one(head+neck+sh)
def rivet():
    fl=rev([(0,0),(5.85,0),(5.85,.45),(5.3,.85),(3.0,1.5),(0,1.5)]); L=10.9; R=3.8
    leg=rev([(0,.1),(R,.1),(R,-8.0),(R-.15,-8.2),(1.5,-L),(0,-L)])
    gap=extrude(Plane.XZ*make_face(Polyline((-.5,-.9),(.5,-.9),(1.3,-L-.1),(-1.3,-L-.1),close=True)),9,both=True)
    b=fl+(leg-gap)
    b-=cyl(1.95,-1.0,2)+box(-1.45,1.45,-1.45,1.45,-7.2,0)+loft([Plane.XY.offset(-7.15)*Rectangle(2.9,2.9),Plane.XY.offset(-9.6)*Rectangle(1.0,1.0)])
    for a in (35,65,115,145,215,245,295,325): b-=Rot(0,0,a)*(Pos(R+.12,0,-4)*Cylinder(.32,6.4))
    return b
def rivet_screw():
    s=screw(3.75,2.85,1.7,12.6,0,tip=.95,wid=.3)
    for a in range(0,360,90): s-=Rot(0,0,a)*(Pos(2.2,0,-6.8)*Cylinder(.55,11.2))      # four grooves, star-shaped end
    return one(s+dome(4.1,2.6,0)-phillips(2.6,3.6,1.5,.9)+cyl(1.37,-1,.3))
def cap():
    b=rev([(0,0),(12.6,0),(13.1,.5),(13.15,2.3),(12.9,2.7),(9.0,2.7),(8.85,1.9),(0,1.9)])
    for s in(-1,1): b-=Rot(0,0,8)*box(-1.9,1.9,s*11.9-.5,s*11.9+.5,1.9,3)      # stubs of the two broken tabs
    for s in(-1,1): b+=Rot(0,0,8)*box(-1.5,1.3,s*11.9-.3,s*11.9+.3,1.8,2.45)
    for a in(25,70,155,200,335): b+=Rot(0,0,a)*(Pos(7.6,0,0)*(cyl(.62,1.8,2.02)-cyl(.3,1.85,3)))
    for t,mid in(('8401812',90),('ABS+PC',270)):
        st=7.9
        for i,c in enumerate(t):
            a=mid-(i-(len(t)-1)/2)*11.5
            b+=extrude(Plane.XY.offset(1.85)*(Rot(0,0,a-90)*(Pos(0,6.9)*Text(c,1.9,font='DejaVu Sans'))),.2)
    return one(b)
def clip():
    w,t=9.9,.55; P=[(-.9,.9),(-1.6,-2.4),(-1.6,-4.6),(-.5,-6.9),(-.8,-8.5),(-5.3,-8.8),(-5.9,-9.7),(-2.1,-13.2),(-1.5,-13.1),(4.6,-4.1),(6.0,-3.6),(7.2,-4.5),(6.6,-7.5),(5.3,-8.2)]
    ln=Polyline(*P); ln=fillet(ln.vertices().sort_by(Axis.X)[2:-1] if 0 else [v for v in ln.vertices() if (v.X,v.Y)not in(P[0],P[-1])],.28)
    f=make_face(offset(ln,t/2)) if 0 else trace(ln,t)
    s=extrude(Plane.XZ*f,w/2,both=True)
    s-=box(-2.9,.5,-2.2,2.2,-6.6,-2.6)                                   # square hole in the pointed leaf
    s-=box(-5.5,-1.1,-3.2,3.2,-9.9,-8.0)                                # window in the shelf
    for k in(-1,1): s-=extrude(Plane.YZ*make_face(Polyline((k*.9,2),(k*6,2),(k*6,-3.2),(k*4.95,-3.2),(k*.9,.7),close=True)),3,both=True)
    return one(s)
def plate_nut():
    pl=rev([(4.05,0),(8.85,-.25),(8.85,.95),(4.05,1.2)])
    b=hexa(10,1.35,5.4)+cyl(3.9,0,1.4); b-=cyl(3.0,-1,7)-Pos(0,0,-.05)*Thread(apex_radius=2.5,apex_width=.14,root_radius=3.08,root_width=.86,pitch=1,length=5.5,end_finishes=('fade','fade'),hand='right')
    b-=cyl(3.5,-.1,.5,2.9); return Compound(children=[one(pl),one(b)])
def head_screw(maj,core,p,L,pt,hr,hh,wr,wt,rec,cone=0,hx=0,dep=1.9,lip=0,rf=.42):
    s=screw(maj,core,p,L+wt+cone,pt,z0=wt+cone); hz=wt+cone
    if hx: h=hexa(hx,hz,hz+hh)+cyl(hr,hz,hz+.8)
    else: h=pan(hr,hh,hz,hh*rf)-phillips(hz+hh,rec,dep,rec*.22)
    if lip: h=dome(hr*.82,hh,hz)+cyl(hr,hz,hz+lip)-phillips(hz+hh,rec,dep,rec*.24)
    b=one(h+s+cyl(core/2,hz-.6,hz+.3))
    return Compound(children=[b,one(washer(wr,maj/2+.15,wt,0,cone))]) if wr else b
def sheet_nut():
    w,t=10.9,.6; ln=fillet((l:=Polyline((16.2,4.85),(14.4,4.45),(1.6,4.45),(0,3.1),(0,1.65),(1.6,.3),(16.0,.3))).vertices()[1:6],1.4)
    s=extrude(Plane.XZ*trace(ln,t),w/2,both=True)
    s-=box(-1,3.2,-2.4,2.4,-1,7)                                        # window in the bend leaves two side straps
    s+=Pos(9.0,0,4.45)*rev([(1.75,1.1),(2.2,1.1),(3.4,.25),(3.4,-.25),(2.9,-.25),(1.75,.55)])
    s-=Pos(9.0,0,0)*cyl(1.95,3,9); s-=Pos(9.0,0,0)*cyl(2.9,-1,1.6)
    s-=Pos(9.0,0,0)*box(0,3.6,-.25,.25,4.0,7)                            # split that makes the one-turn thread
    return one(s)
def grain_cap():
    b=fillet((Pos(0,0,0)*cyl(5.85,0,5.5,5.4)).edges().group_by(Axis.Z)[-1],1.5); b-=fillet(cyl(4.75,-1,4.3,4.5).edges().group_by(Axis.Z)[-1],.6); return b
def locknut():
    b=hexa(10,0,6.3,False)&rev([(0,0),(4.9,0),(5.9,.55),(5.9,5.7),(4.95,6.3),(0,6.3)])
    b+=rev([(0,6.2),(4.9,6.2),(4.9,7.4),(4.3,8.3),(0,8.3)]); b-=cyl(3.0,-1,10)
    b-=cyl(3.95,6.5,7.9); b-=cyl(3.7,7,9)
    b+=Thread(apex_radius=2.5,apex_width=.14,root_radius=3.08,root_width=.86,pitch=1,length=6.3,end_finishes=('fade','fade'),hand='right')
    b-=cyl(3.4,-.1,.5,2.9); ring=cyl(3.93,6.52,7.78)-cyl(2.8,6,9); return Compound(children=[one(b),one(ring)])
def bolt():
    s=screw(5,4.13,.8,10.5+1.1,0,tip=.95,wid=.1,z0=1.1); h=hexa(8,1.1,5.0); 
    return Compound(children=[one(h+s+cyl(2.06,.5,1.5)),one(washer(5.65,2.7,1.1,0))])
def trace(ln,t):
    out=offset(ln,t/2,kind=Kind.INTERSECTION,side=Side.BOTH); return make_face(out.edges())
P={'loose_slotted_knob':knob,'loose_push_rivet_sleeve':rivet,'loose_push_rivet_screw':rivet_screw,'loose_storage_box_cap':cap,'loose_roller_cover_clip':clip,'loose_plate_nut_m6':plate_nut,
'loose_gold_trim_screw':lambda:head_screw(4.65,3.45,1.6,18.3,4.6,4.85,3.0,5.95,1.0,5.0),
'loose_sheet_metal_nut':sheet_nut,'loose_grained_screw_cap':grain_cap,
'loose_black_pan_screw':lambda:head_screw(4.65,3.45,1.6,18.9,4.6,4.5,3.5,4.65,.8,4.6),
'loose_black_washer_screw':lambda:head_screw(4.65,3.45,1.6,19.8,4.6,4.9,4.0,7.2,1.0,0,cone=.5,hx=8),
'loose_locknut_m6':locknut,'loose_short_bolt_m5':bolt,
'loose_blunt_gold_screw':lambda:head_screw(3.2,2.35,1.4,11.3,0,3.55,2.7,4.25,1.0,3.6,dep=1.4,rf=.62),
'loose_tiny_screw':lambda:head_screw(2.6,1.85,1.42,7.9,0,2.75,2.4,0,0,2.8,dep=1.2,lip=.5)}
if __name__=='__main__':
    n=sys.argv[1]; s=P[n](); D=sys.argv[2]
    export_step(s,f'{D}/step/{n}.step'); export_stl(s,f'{D}/stl/{n}.stl',tolerance=.015,angular_tolerance=.18)
    import trimesh; m=trimesh.load(f'{D}/stl/{n}.stl'); print(n,'valid',s.is_valid,'solids',len(s.solids()),'closed',m.is_watertight,m.extents.round(2),len(m.faces),round(s.volume,1))
