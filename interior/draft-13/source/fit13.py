"""draft 13: neighbours of the console fitted to it. python3 fit13.py carpets|net|wire|box|knee|radio"""
import sys; W=sys.argv[1]; sys.argv=['x']
from build123d import *
import numpy as np
from surfmesh import fmesh
O='work/w/out/'; A='work/w/c13/all/'; OUT='work/w/c13/out/'
def rd(n,b=A): return import_step(b+n+'.step').solids()
def one(s): return max(s.solids(),key=lambda q:q.volume)
def ok(q): return q.is_valid if isinstance(q.is_valid,bool) else q.is_valid()
def save(n,ss,t=.06,a=.3):
    c=Compound(children=list(ss)) if len(ss)>1 else ss[0]; export_step(c,OUT+n+'.step'); m=fmesh(c,t,a); m.export(OUT+n+'.stl'); b=c.bounding_box(); print(f'{n:26s} n={len(ss)} valid={all(ok(q) for q in ss)} closed={m.is_watertight} vol={sum(q.volume for q in ss)/1e3:.2f} X{b.min.X:.0f}..{b.max.X:.0f} Y{b.min.Y:.0f}..{b.max.Y:.0f} Z{b.min.Z:.0f}..{b.max.Z:.0f}',flush=True)
def big(s,v=300): return [q for q in s.solids() if q.volume>v]
if W=='carpets':
    import trimesh; from ccad import wx
    M_=trimesh.load(OUT+'console_shell.stl'); M_.merge_vertices()
    tc=one(Compound(children=import_step('interior/draft13/step/tunnel_carpet.step').solids()))
    box=lambda x0,x1,y0,y1,z0,z1:Pos((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)*Box(x1-x0,y1-y0,z1-z0)
    CUT=[box(-49.5,-35.5,1524,1560,385,405),box(-53.5,-10.5,1838.5,1843.5,417,424),box(-48.5,-37.5,1829.5,1834.5,411,417),box(80.,103.8,1042,1066,452,467),box(42,55,1810,1829,385,409)]      # the tray's screw seat and two ribs stand on it
    def low(s,y):      # lower edge of the wall: first hit from below, in the middle of its thickness
        z=420.
        for _ in range(3):
            x=abs(float(wx(s,y,z)))-1.5; h=M_.ray.intersects_location([[s*x,y,300.]],[[0,0,1]])[0]; z=float(h[:,2].min()) if len(h) else z
        return z
    for s,y0,y1,n in((1,939.,1300.,25),(-1,1773.,1882.,9)):
        Q=[]
        for y in np.linspace(y0,y1,n):
            z0=low(s,y); Q.append((y,z0))
        print(s,[(round(a),round(b,1)) for a,b in Q])
        S_=[]
        for y,z0 in Q:
            zz=(z0-.4,z0+50.); xo=[abs(float(wx(s,y,z))) for z in zz]; S_.append(Wire.make_polygon([Vector(s*(xo[0]-3.3),y,zz[0]),Vector(s*(xo[0]+.3),y,zz[0]),Vector(s*(xo[1]+.3),y,zz[1]),Vector(s*(xo[1]-3.3),y,zz[1])],close=True))
        CUT.append(Solid.make_loft(S_,True))
    t=tc
    for f in CUT: t=t-f
    t=big(t,300); print([round(q.volume) for q in t],flush=True); save('tunnel_carpet',t,.12,.45)
    sh=Compound(children=[CUT[-1]])
    # bulkhead carpet: starts at the rear end of the tunnel carpet, at its height
    Y0,Z0=1883.,431.; WY=lambda z:1958.+(z-423.)*(2089.3-1958.)/(621.-423.)
    w=Polyline((Y0,Z0),(WY(Z0),Z0),(WY(621.),621.)); w=FilletPolyline((Y0,Z0),(WY(Z0),Z0),(WY(621.),621.),radius=18)
    o=offset(w,4.,side=Side.LEFT); f=make_face(o) if not isinstance(o,Face) else o
    b=Plane(origin=(-109.5,0,0),x_dir=(0,1,0),z_dir=(1,0,0)).location*extrude(f,219.)
    b=one(one(b)-box(-200,-78.5,1870,1974,300,470)-box(88,200,1870,1974,300,470)); save('bulkhead_carpet_center',[b])      # between the console's side walls, then the full width up the bulkhead
if W=='floor':
    tc=rd('tunnel_carpet'); P=[Pos(0,21,0)*q for q in rd('trim_storage_box',O)]
    for n in('floor_carpet','floor_carpet_right'):
        s=rd(n,O)[0]
        for q in P: s=one(s-q)
        for q in tc: s=one(s-Pos(.03,.02,-.02)*q)      # a hair aside: exactly on the face the cut failed
        save(n,[one(s)],.1,.4)
if W=='net':
    for n in('footwell_net_frame','footwell_net'):
        import trimesh,shutil; save(n,[Pos(-9,0,0)*q for q in rd(n,O)])
if W=='wire':
    p=[(-20,985,668),(-50,974,620),(-69,982,520),(-74,1080,478),(-79.5,1220,440),(-80,1300,428.5),(-80,1400,425.5),(-81.6,1500,424.9),(-82.2,1640,425.1),(-79.5,1770,424.7)]
    s=Spline(*p); save('audio_wiring',[one(sweep(Plane(origin=s@0,z_dir=s%0)*Circle(3.5),path=s))])
if W=='box':
    for n in 'trim_storage_box trim_storage_box_cover trim_storage_box_nuts trim_storage_box_rear trim_storage_box_mat trim_floor_mat_lock_button trim_partition_side_front trim_partition_side_rear trim_partition_center_rear trim_storage_box_caps trim_storage_screw_caps'.split(): save(n,[Pos(0,21,0)*q for q in rd(n,O)],.05,.2)
if W=='lid':      # the owner's printed storage lid turned 1.27 degrees up about its hinge rod, so that its front wall rests on the rubber bumpers instead of 1.6 mm inside the insert's rim
    import shutil,os,trimesh,math
    b='work/w/c13/out130/console_lid'
    if not os.path.exists(b+'.stl'): shutil.copy2(OUT+'console_lid.stl',b+'.stl'); shutil.copy2(os.path.realpath(A+'console_lid.step'),b+'.step')
    o,d=(-78.4,1590.8,509.7),(.0045,.9992,.0393); k=-1.3; m=trimesh.load(b+'.stl'); m.apply_transform(trimesh.transformations.rotation_matrix(math.radians(k),d,o)); m.export(OUT+'console_lid.stl')
    s=import_step(b+'.step'); ax=Axis(o,d); export_step(s.rotate(ax,k),OUT+'console_lid.step')
    if not os.path.islink(A+'console_lid.step'): os.remove(A+'console_lid.step'); os.symlink(OUT+'console_lid.step',A+'console_lid.step')
if W=='knee':
    k=rd('knee_panel',O)[0]; sh=rd('console_shell')[0]; br=rd('bracket_driver')
    for c in[sh]+br:
        for d in(0,1.): k=one(k-Pos(d,0,0)*c)
    save('knee_panel',[k])
if W=='radio':
    from gauge13 import G,FH,RAD
    from math import *
    UPM=(Align.CENTER,Align.CENTER,Align.MIN); F=G*FH.location*Pos(0,62.15,0)
    def fil(s,e,r):
        try: return fillet(e,r)
        except Exception: return s
    q=.6; lim=extrude(make_face(Polyline((-96.5+q,31.8-62.15+q),(96.5-q,31.8-62.15+q),(92-q,92.5-62.15-q),(-92+q,92.5-62.15-q),close=True)),60,both=True)
    rf=extrude(RectangleRounded(188,59,3),-30)-Pos(0,0,.5)*extrude(RectangleRounded(181,52,2.5),-9.5); rf=one(rf&lim)
    fc=Pos(0,1.6,-9)*extrude(RectangleRounded(169,42,3),8.6); fc=fil(fc,fc.faces().sort_by(Axis.Z)[-1].edges(),1.2); fc-=Pos(-6,6.5,-.9)*extrude(RectangleRounded(78,18,1.5),3)
    for i in range(7): fc-=Pos(-40+i*14.4,-13.6,-.4)*(extrude(RectangleRounded(13.4,5.4,1)-RectangleRounded(12.4,4.4,.8),3))
    fc-=Pos(57,0,-4)*Cylinder(1.8,12); fc-=Pos(74,-.5,-.4)*extrude(RectangleRounded(16,19,1.4)-RectangleRounded(15,18,1.2),3); fc-=Pos(67,-14.4,-.4)*extrude(SlotOverall(29,6.6)-SlotOverall(28,5.6),3)
    rdo=one(one(rf+fc)-[Pos(a+b-.8+.8,31.8-62.15+4.5,-21.5)*Box(3.4,12,13) for a in(-32.5,32.5) for b in(-13.4,13.4)]); save('radio',[F*rdo])
    vk=Pos(-59,1,-.4)*Cylinder(13.4,13,align=UPM); vk=fil(vk,vk.faces().sort_by(Axis.Z)[-1].edges(),1.8); vk-=Pos(-59,1,11.6)*Cylinder(11,2)
    save('radio_display',[F*one(Pos(-6,6.5,-.88)*extrude(RectangleRounded(77.6,17.6,1.4),.6)),F*one(Pos(67,-14.4,-.38)*extrude(SlotOverall(27.8,5.4),.9))]); save('radio_knob',[F*one(vk-rdo)])
