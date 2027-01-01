import trimesh; I_='interior/stl/'; KN=trimesh.load(I_+'knee_panel.stl')
def near(m,p):
    q,_,i=trimesh.proximity.closest_point(m,[p]); return q[0],m.face_normals[i[0]]
def fr(o,x,z): z=U_(z); x=np.array(x,float); x=U_(x-z*(x@z)); return tf(o,x,z)
# lower trim, passenger footwell: shallow tray with a grille for the footwell air, bosses and two tongues
def lower_right():
    t=fr((-449,902,544.5),(1,0,0),(0,-46,180)); P=rr(-104,-92,104,92,14); s=ext(P,0,2.4)[0]
    s=fuse(s,ext(P.difference(P.buffer(-2.2)),-7,.5)+[cyl((x,y,0),(0,0,1),5.5,9) for x,y in((-88,78),(88,78),(0,78))]+ext(unary_union([sb(-1,-88,1,60),sb(-100,20,100,22)]),2.2,5)+[box(x-11,-101,1,x+11,-88,3.2) for x in(-60,60)])
    s=cut(s,[cyl((x,y,-3),(0,0,1),2.2,20) for x,y in((-88,78),(88,78),(0,78))]+[y for k in range(9) for y in ext(LineString([(-70,-70+k*9),(-18,-70+k*9)]).buffer(2.3).union(LineString([(18,-70+k*9),(70,-70+k*9)]).buffer(2.3)),-9,9)]); return mv(max(main(s),key=vol),t)
put('dash_lower_trim_right','Dash lower trim, passenger side (51458397454)',lower_right(),num='51458397454')
def foot():
    t=fr((380,828.5,621),(1,0,0),(0,-24,187)); P=rd(Polygon([(-230,-72),(-200,-92),(205,-92),(230,-70),(230,60),(212,92),(-214,92),(-230,76)]),10); st=rr(-118,-130,-40,74,18)   # window for the steering column
    slot=[rr(x-385,-110,x-355,12,8) for x in(370,454)]; P=P.difference(unary_union(slot)); s=ext(P.difference(st),0,2.4)[0]; add=ext(P.difference(P.buffer(-2.2)),-6,.5)+ext(st.buffer(2.6).difference(st).intersection(P),-4,6)+ext(unary_union([sb(x-1,-88,x+1,88) for x in(-160,40,110,180)]+[sb(-226,-30,226,-28),sb(-226,40,226,42)]).difference(st.buffer(1)).intersection(P.buffer(-1)),2.2,6)
    H=[(-208,70),(208,70),(-206,-78),(204,-74)]; s=fuse(s,add+[cyl((x,y,0),(0,0,1),8,5) for x,y in H]); s=cut(s,[cyl((x,y,-3),(0,0,1),4.6,14) for x,y in H]+[y for k in range(7) for y in ext(LineString([(125,-70+k*8),(170,-70+k*8)]).buffer(2),-9,9)]); return mv(max(main(s),key=vol),t)
put('pedal_area_trim','Pedal area trim (51458397591)',foot(),num='51458397591')
# quarter-turn locks that hold the panel under the steering column
def locks():
    a,b=[],[]
    for x,y in((192,952),(578,972)):
        q,n=near(KN,(x,y,540)); n=n if n[2]<0 else -n; t=fr(q+n*.1,(1,0,0),n)
        hd=cut(fuse(cyl((0,0,0),(0,0,1),9,2.6),[cyl((0,0,2.5),(0,0,1),7.6,.8)]),[box(-6,-1.1,1.4,6,1.1,5)]); a.append(mv(max(main(hd),key=vol),t))
        t2=fr(q-n*6.6,(1,0,0),-n); ins=cut(fuse(ext(rr(-9,-9,9,9,3),0,1.8)[0],[cyl((0,0,0),(0,0,1),6.4,9)]+[box(-8.6,-2,1.5,8.6,2,6)]),[cyl((0,0,-2),(0,0,1),4.3,20),box(-6,-1.4,4.5,6,1.4,20)]); b.append(mv(max(main(ins),key=vol),t2))
    return a,b
lk,ins=locks(); put('panel_turn_locks','Quarter-turn panel lock (51161932255)',lk,num='51161932255'); put('panel_turn_lock_inserts','Insert for the panel lock (51711916199)',ins,'d8d4c8',num='51711916199')
def caps_():
    o=[]
    LE=trimesh.load(I_+'dash_lower_end.stl')
    for M_,p in((LE,(-150,1090,622)),(KN,(592,1074,600))):   # first one: just below the round button at the inner end of the glove box, listing photo 110
        q,n=near(M_,p); n=n if n[1]*.7-n[2]>0 else -n; t=fr(q+n*.12,(1,0,0),n); prof=[(0,0),(6.4,0),(6.4,.7),(5.6,1.5),(3.5,2.0),(0,2.15)]
        m=BRepBuilderAPI_MakePolygon(); [m.Add(gp_Pnt(r,0,z)) for r,z in prof]; m.Close(); s=pos(BRepPrimAPI_MakeRevol(BRepBuilderAPI_MakeFace(m.Wire()).Face(),gp_Ax1(gp_Pnt(0,0,0),gp_Dir(0,0,1)),2*np.pi).Shape()); s=cut(s,[box(5.2,-1.4,-.1,7,1.4,.55)]); o.append(mv(max(main(s),key=vol),t))
    return o
put('dash_trim_screw_caps','Trim screw cap, dash (51161949793)',caps_(),num='51161949793')
# glove box hardware
def dome(p,d,r,h):   # rubber stop: collar, neck, rounded head
    pr=[(0,0),(r,0),(r,1.6),(r*.72,2.2),(r*.72,3),(r,3.6)]+[(r*np.cos(a),3.6+(h-3.6)*np.sin(a)) for a in np.linspace(.15,np.pi/2,7)]; pr[-1]=(0,h)
    m=BRepBuilderAPI_MakePolygon(); [m.Add(gp_Pnt(float(x),0,float(z))) for x,z in pr]; m.Close(); s=pos(BRepPrimAPI_MakeRevol(BRepBuilderAPI_MakeFace(m.Wire()).Face(),gp_Ax1(gp_Pnt(0,0,0),gp_Dir(0,0,1)),2*np.pi).Shape()); return mv(s,fr(p,(1,0,0.01),d))
put('glove_box_buffers','Glove box rubber stop (51178153364)',[dome((x,1080,665),(0,-1,0),5,9.5) for x in(-585,-185)],'17181a',num='51178153364')
def catch():
    s=ext(rr(-26,-11,26,11,4),0,1.6)[0]; s=cut(s,[cyl((x,0,-2),(0,0,1),2.4,8) for x in(-19,19)]); lp=tube([(-9,0,1),(-9,0,0.9+1),(-9,-22,1.9),(9,-22,1.9),(9,0,1.9),(9,0,1)],1.8,5) if 0 else tube([(-9,8,3),(-9,-24,3),(9,-24,3),(9,8,3)],1.8,6); s=fuse(s,[lp]+[box(x-3.4,0,1.2,x+3.4,8,5.6) for x in(-9,9)]); return mv(max(main(s),key=vol),fr((-386,1078,664),(1,0,0),(0,-.05,1)))
put('glove_box_catch','Glove box striker (51161849472)',catch(),'b9bcc0',num='51161849472')
def gcover():
    P=rr(-74,-35,74,35,8); s=ext(P,0,2)[0]; s=fuse(s,ext(P.difference(P.buffer(-1.8)),-2.6,.5)+[y for x in(-52,52) for y in ext(rr(x-7,-24,x+7,24,2),1.8,3)]); s=cut(s,ext(rr(-20,-6,20,6,5),1.1,5)+[cyl((x,y,-5),(0,0,1),2.1,12) for x in(-62,62) for y in(-24,24)]); return mv(max(main(s),key=vol),tf((-386,922,644),(-1,0,0),(0,1,0)))
put('glove_box_cover','Glove box cover (51168410477)',gcover(),num='51168410477')
def pin(x,s):
    a=fuse(cyl((0,0,0),(0,0,1),3,18),[cyl((0,0,-2),(0,0,1),4.6,2.2)]); c=BRepPrimAPI_MakeCone(gp_Ax2(gp_Pnt(0,0,18),gp_Dir(0,0,1)),3.0,1.6,3.5).Shape(); a=cut(fuse(a,[c]),[box(-.6,-5,11,.6,5,30)]); return mv(max(main(a),key=vol),tf((x,1004,549),(0,1,0),(s,0,0)))
put('glove_box_pins','Glove box hinge pin (51458397589)',[pin(-578,1),pin(-194,-1)],'d8d4c8',num='51458397589')
# radio: sheet cage, support stud at the back, blank for a car without a radio
RA=U_(A(0,126,17)); RF=lambda y:tf(A(0,1119,696)+RA*y,(-1,0,0),RA)   # local z towards the seats, 0 at the radio's face
def cage():
    o,i=rr(-99,-32.4,99,32.2,2),rr(-98.2,-31.6,98.2,31.4,1.4); L=ext(o.difference(i),-112,-32)+ext(rr(-102,-35.4,102,35.2,3).difference(i),-32.8,-32); s=fuse(L[0],L[1:]); C=[]
    for x in(-66,-33,0,33,66):   # bend-out tabs, three sides cut
        for y0,y1 in((30,34),(-34,-30)): C+=[box(x-7,y0,-52,x-6,y1,-38),box(x+6,y0,-52,x+7,y1,-38),box(x-7,y0,-52.5,x+7,y1,-51.5)]
    for z in(-100,-76): C+=[mv(x,tf((0,0,0),(0,0,1),(1,0,0))) for x in ext(LineString([(z,-14),(z,14)]).buffer(4),-105,105)]
    return mv(max(main(cut(s,C)),key=vol),RF(0))
put('radio_frame','Radio mounting frame (65121375737)',cage(),'b9bcc0',num='65121375737')
def rpin(): return mv(max(main(fuse(cyl((0,0,-6),(0,0,1),2.4,16),[cyl((0,0,-3),(0,0,1),6,1.2),cyl((0,0,-1.9),(0,0,1),4,9.5),cyl((0,0,2),(0,0,1),4.8,1.4),cyl((0,0,5),(0,0,1),4.8,1.4)])),key=vol),tf((0,983.6,678.4),(1,0,0),RA))
put('radio_support_pin','Radio support pin (65128370535)',rpin(),'2a2b2e',num='65128370535')
def rblank():
    P=rr(-93.8,-28.5,93.8,28.5,3.5); s=ext(P,2.2,4.8)[0]; s=fuse(s,ext(rr(-90,-25.6,90,25.6,2).difference(rr(-88.2,-23.8,88.2,23.8,1.5)),-10,2.5)+[y for k in range(9) for y in ext(LineString([(-86,-20+5*k),(86,-20+5*k)]).buffer(1.1),4.6,5.5)]+[box(x-6,sy*26.4-1,-9,x+6,sy*26.4+1,-6.5) for x in(-60,60) for sy in(1,-1)]); return mv(max(main(s),key=vol),RF(2.0))
put('radio_blank_cover','Radio opening cover (65111384855), for a car without a radio',rblank(),num='65111384855')
def small():
    m=trimesh.load(I_+'dash_lower_closing.stl'); q,n=near(m,(-200,930,560)); c=q; n=U_(n); n=n if n[2]<0 else -n;   # where it really sits is unknown; kept out of sight, no photo shows it on the dash's face
    P=rr(-15,-17,15,17,4); s=fuse(ext(P,.9,2.7)[0],ext(P.difference(P.buffer(-1.6)),.3,1.2)+ext(rr(-9,-1.2,9,1.2,1.1),2.6,3.3)); return mv(max(main(s),key=vol),fr(c+n*.5,(1,0,0),n))
put('dash_small_cover','Dash cover plug (51168104346)',small(),num='51168104346')
