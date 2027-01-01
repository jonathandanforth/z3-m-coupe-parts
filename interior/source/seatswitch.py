# run inside seats.py. Local frame of the button: x along its length (toward the front of the car), y up across it, z out of the seat
SWS='shape from two photos of a loose Z3 seat switch, front and back; size and place from the seat photos (button 50 mm long). BMW 61318407547 and 61318413893 on the owner\'s car list; about 1 mm on the button, 2 to 3 mm on the housing'
_a=math.radians(-9.); LS=Plane(origin=tuple(np.array([597.,1432.,299.])+U),x_dir=(math.sin(_a),-math.cos(_a),0),z_dir=(math.cos(_a)*math.cos(.06),math.sin(_a)*math.cos(.06),math.sin(.06))).location
MB_=(Align.CENTER,Align.CENTER,Align.MIN); rrect=lambda l,w,r,h:extrude(RectangleRounded(l,w,r),h)
BL,BW_,BD=49.,28.4,16.
kb_=rrect(BL,BW_,7.5,BD); kb_=fil(kb_,kb_.faces().sort_by(Axis.Z)[-1].edges(),1.8)
g=shapely.box(-BL/2+7.5,-BW_/2+7.5,BL/2-7.5,BW_/2-7.5).buffer(7.5,quad_segs=10); Lg=g.exterior.length; nT=72; T=[]
for i in range(nT):
    p=np.array(g.exterior.interpolate(Lg*i/nT).coords[0]); p2=np.array(g.exterior.interpolate(Lg*((i+.05)%nT)/nT).coords[0]); d=p2-p; d/=np.linalg.norm(d); n=np.array([d[1],-d[0]]); w_=.62
    T.append(Solid.extrude(Face(Wire.make_polygon([Vector(*(p+d*w_-n*.5),1.),Vector(*(p+d*.3+n*.85),1.),Vector(*(p-d*.3+n*.85),1.),Vector(*(p-d*w_-n*.5),1.)],close=True)),Vector(0,0,BD-4.2)))
kb_=kb_.fuse(*T) if hasattr(kb_,'fuse') else kb_
kb_=kb_-Pos(0,0,-1)*rrect(BL-3.2,BW_-3.2,6,BD-.9)
rb_=[Pos(x,0,0)*Box(1.1,BW_-3,BD-4,align=MB_) for x in(-8.5,8.5)]+[Pos(16.5,y,3)*Box(16,1.,BD-5,align=MB_) for y in(-3.4,3.4)]+[Pos(-16.5,y,3)*Box(16,1.,BD-5,align=MB_) for y in(-3.4,3.4)]+[Pos(0,y,4)*Box(17,1.,BD-6,align=MB_) for y in(-8.4,8.4)]
kb_=kb_.fuse(*rb_); kb_=kb_+Pos(0,0,6.5)*Rot(90,0,0)*Cylinder(1.35,16.8)                                                        # ribs and the cross pin that the switch's stalk grips
def arrow(cx,cy,ang,s=1.):                        # hollow arrow, pointing along +x before turning
    o=shapely.Polygon([(0,-1.9),(2.6,-1.9),(2.6,-3.7),(6.2,0),(2.6,3.7),(2.6,1.9),(0,1.9)]); o=o.difference(o.buffer(-.55,join_style='mitre')); o=shapely.affinity.translate(shapely.affinity.rotate(shapely.affinity.scale(o,s,s,origin=(0,0)),ang,origin=(0,0)),cx,cy); f=Face(Wire.make_polygon([Vector(x,y,BD-.25) for x,y in np.array(o.exterior.coords)[:-1]],close=True),[Wire.make_polygon([Vector(x,y,BD-.25) for x,y in np.array(r.coords)[:-1]],close=True) for r in o.interiors]); return Solid.extrude(f,Vector(0,0,.33))
AR=[arrow(15,.7,90),arrow(15,-.7,-90),arrow(.7,0,0),arrow(-.7,0,180)]
for a_ in AR: kb_=kb_-a_
kb_=max(kb_.solids(),key=lambda q:q.volume); print('button',kb_.is_valid,round(kb_.volume/1e3,2))
add('seat_adjust_switch','Seat adjuster button, toothed edge',A,LS*kb_,'#17181a','ABS','detailed',SWS,side='left')
add('seat_switch_symbols','Arrows on the seat adjuster button (4)',A,[LS*q for q in AR],'#d9dbdd','paint','detailed',SWS+'. Up and down toward the front, forward and back in the middle',side='left')
HB_=20.; bd=Pos(1,0,-HB_-1.5)*rrect(40,32,2.2,HB_); bd=fil(bd,bd.faces().sort_by(Axis.Z)[-1].edges(),.8)
bd=bd+Pos(1,0,-HB_-1.5)*rrect(43,34.5,2.2,3.4)+Pos(17,-17.2,-HB_+3)*Box(6,2,8,align=MB_)                                          # foot flange and catch
bd=bd-Pos(-1,0,-6.5)*extrude(SlotOverall(15,9.),8); bd=bd+Pos(-1,0,-7)*Cylinder(3.1,12.5,align=MB_)-Pos(-1,0,2)*Cylinder(1.9,9,align=MB_)  # stalk with a hollow round end in an oval well
bd=bd+Pos(13.5,1.5,-2)*Box(7.5,2.2,5.6,align=MB_)+Pos(17,1.5,-2)*Cylinder(1.6,6.4,align=MB_)
for x,y in((-9,-5),(-9,0),(-9,5),(-12.5,-2.5),(-12.5,2.5)): bd=bd+Pos(x,y,-2)*Cylinder(1.25,4.6,align=MB_)
for x,y in((4.5,8.5),(-2,8.5)): bd=bd-Pos(x,y,-2.6)*Box(3.2,1.2,3,align=MB_)
bd=bd+Pos(-2,17.5,-11)*Rot(-90,0,0)*Cylinder(4.6,7,align=MB_); bd=one(bd); add('seat_switch_body','Seat adjuster switch housing',A,LS*bd,'#141517','PA6','detailed',SWS,side='left')
lv=Pos(20,12,-9)*(Cylinder(4.8,5,align=MB_)-Cylinder(2.,8,align=MB_)); lv=lv+Pos(13.5,16.6,-8.5)*Box(13,3.,3.6,align=MB_)+Pos(9,18.,-8.5)*Box(3,6.,3.6,align=MB_)+Pos(14,18.4,-8.5)*Box(2.4,5.,3.6,align=MB_)
lv=max((lv-bd.offset_3d([],.15) if 0 else lv-Pos(1,0,-HB_-2)*rrect(43.4,34.8,2.2,3.9)-Pos(1,0,-HB_-2)*rrect(40.4,32.4,2.2,HB_+2)).solids(),key=lambda q:q.volume); add('seat_switch_clip','Pale clip on the seat adjuster switch',A,LS*lv,'#e6d9a0','PA6','approximate',SWS+'. Only its outline shows in the photos',side='left')
