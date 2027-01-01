"""Draft 5.3: parts of BMW's list that were still missing. Drawn in car axes (mm). Shapes: BMW repair manual photos (heater core R64 0195, 0197, 0201;
evaporator and valve R64 0192 to 0206; flap motor R64 0217, 0218; control unit and sensor R64 0212 to 0214; heater control R64 0215, 0216; relays R61 0244;
light switch R61 0281; clock back R62 0028; cluster back 36 61 157; airbag box and support tube R72 0014). Sizes come from the parts they touch; the rest is estimated."""
import sys
from OCP.BRepPrimAPI import BRepPrimAPI_MakeTorus
from OCP.gp import gp_Ax2,gp_Pnt,gp_Dir
s0=open('heat3.py').read(); i=s0.index("def core():"); exec(s0[:i])      # helpers, heater(), YF YR ZB ZT YE XL
def fr(o,x,z): z=U_(np.array(z,float)); x=np.array(x,float); x=U_(x-z*(x@z)); return tf(o,x,z)
def bx(P,z0,z1,t): return ext(P,z0,z1,t)[0]
def one(*a):
    L=[q for a_ in a for q in(a_ if isinstance(a_,list) else [a_])]; return max(main(fuse(L[0],L[1:])),key=vol)
def ring(o,d,r0,r1,h): return main(cut(cyl(o,d,r1,h),[cyl(np.array(o)-np.array(d)*1.,d,r0,h+2)]))[0]
def screw(o,d,r=4.,h=3.,L=8,rs=2.):    # pan head screw, cross recess
    d=U_(np.array(d,float)); o=np.array(o,float); t=fr(o,(.3,.5,.8) if abs(d[1])<.9 else (1,0,0),d)
    return max(main(cut(fuse(cyl(o-d*L,d,rs,L+.5),[filt(cyl(o,d,r,h),h*.45,lambda x,y,z,L_:np.dot(A(x,y,z)-o,d)>h*.9)]),[bx(sb(-r*.55,-.5,r*.55,.5),h-1.4,h+1,t),bx(sb(-.5,-r*.55,.5,r*.55),h-1.4,h+1,t)])),key=vol)
def hexb(o,d,af=13,h=5.3,L=16,rs=4,w=9.):   # hex bolt with washer; d points out of the head
    d=U_(np.array(d,float)); o=np.array(o,float); t=fr(o,(1,0,0) if abs(d[0])<.8 else (0,1,0),d); a=np.radians(np.arange(6)*60)
    return max(main(fuse(cyl(o-d*L,d,rs,L+.5),[cyl(o,d,w,1.6),bx(Polygon(np.c_[np.cos(a),np.sin(a)]*af/np.sqrt(3)),1.4,1.4+h,t)])),key=vol)
# ---------- heater core: slides in from the driver's side, end tank and cover outside (R64 0201)
HW=U_(A(0,.425,-.905)); HT=A(0,.905,.425); HC=A(0,675,588)       # HW down the core, HT across it; the two pipes sit side by side along HT
cf=lambda x:tf(tuple(HC+A(x,0,0)),tuple(HT),(1,0,0))              # x' along HT, y' along -HW or HW
def hy(): t=cf(0); p=gp_Pnt(0,1,0).Transformed(t); return 1 if (A(p.X(),p.Y(),p.Z())-HC)@HW>0 else -1
HY=hy(); sh=lambda a,b,c,d:sb(a,min(HY*b,HY*d),c,max(HY*b,HY*d))
def heater_core():
    x0,x1=-108.,141.4; t=cf(0); n=int((x1-x0-16)/4.4); fins=[bx(sh(-19,-3,19,99),x,x+.6,t) for x in np.linspace(x0+9,x1-9,n)]
    T=[bx(sh(u-1.3,-2,u+1.3,106) if 0 else sh(-18.6,v-1.2,18.6,v+1.2),x0+3,x1-1,t) for v in np.linspace(2,94,9)]
    tk=[bx(rr(-21,min(HY*-4,HY*100),21,max(HY*-4,HY*100),6),x0,x0+8,t),bx(rr(-21,min(HY*-4,HY*100),21,max(HY*-4,HY*100),6),x1-8,x1,t),bx(rr(-29,min(HY*-14,HY*46),29,max(HY*-14,HY*46),9),x1-1,164,t)]
    tk[2]=filt(tk[2],3,lambda x,y,z,L:x>163.9); so=[ring((158,692,596),(1,0,0),8.,10.4,11),ring((158,658,580),(1,0,0),8.,10.4,11)]
    s=one(T[0],T[1:]+fins+tk+so,[bx(sh(-20,v-.6,20,v+.6),x1-1,x1+1,t) for v in(60,)]); return max(main(cut(s,[cyl((157,692,596),(1,0,0),8.,20),cyl((157,658,580),(1,0,0),8.,20)])),key=vol)
def core_plate():       # screwed cover round the end tank, foam strip behind it
    t=cf(0); P=rd(Polygon([(-37,HY*-22),(37,HY*-22),(33,HY*110),(-33,HY*110)]),7); W=rr(-30.5,min(HY*-15.5,HY*47.5),30.5,max(HY*-15.5,HY*47.5),9.5)
    ears=[Point(40,HY*-8).buffer(8),Point(-37,HY*104).buffer(8)]; Q=rd(unary_union([P]+ears),3); hol=[Point(42,HY*-8).buffer(2.3),Point(-39,HY*104).buffer(2.3)]
    pl=bx(Q.difference(unary_union([W]+hol)),142.6,145.2,t); lip=bx(W.buffer(2.2).difference(W),144,150,t); st=[bx(sh(-22,v,22,v+2),145,147.5,t) for v in(62,78,94)]
    fo=bx(P.buffer(-1).difference(unary_union([W.buffer(1),rr(-23,min(HY*-7,HY*102.5),23,max(HY*-7,HY*102.5),4)])),140.1,142.5,t); at=lambda u,v:np.array([145.2,*(HC+HT*u+HW*v)[1:]])
    return one(pl,lip,st),fo,[screw(at(42,-8),(1,0,0)),screw(at(-39,104),(1,0,0))]
def heater_pipes(): return [tube([(159,692,596),(222,692,596),(222,535,596)],8.),tube([(159,658,580),(205,658,580),(205,535,580)],8.)]
# ---------- evaporator: core under the fans, bends and valve in the side bay (R64 0205, 0206)
yT=np.linspace(629,729,5); zT=(613.3,631.5)
def evaporator():
    U=[]; y0,y1,z0,z1=618.,740.,603.8,641.; x0,x1=XL+5,135.; n=int((x1-x0-8)/4.2); P=[box(x,y0,z0,x+.6,y1,z1) for x in np.linspace(x0+5,x1-5.6,n)]+[box(x0,y0-1,z0,x0+2.4,y1+1,z1+.6),box(x1-2.4,y0-1,z0,x1,y1+1,z1+.6)]
    T=[box(x0+1,y-3.6,z-3.6,x1-1,y+3.6,z+3.6) for y in yT for z in zT]+[cyl((x0-1,y,z),(1,0,0),4.6,2.5) for y in yT for z in zT]   # square inside the fin pack where nothing shows them, keeps the mesh small
    for z,ps in((zT[0],((0,1),(2,3))),(zT[1],((1,2),(3,4)))):
        for a,b in ps:
            c=(yT[a]+yT[b])/2; ax=gp_Ax2(gp_Pnt(x0-3.2,float(c),float(z)),gp_Dir(0,0,1),gp_Dir(0,1,0)); U.append(BRepPrimAPI_MakeTorus(ax,float(yT[b]-yT[a])/2,4.6,np.pi).Shape()); U+=[cyl((x0-3.2,yT[q],z),(1,0,0),4.6,5) for q in(a,b)]
    return max(main(fuse(T[0],P+T[1:]+U)),key=vol)
VC=A(-299.5,657,605.5); VU=U_(A(25,0,-13)); VV=A(VU[2],0,-VU[0]); VV=VV if VV[2]<0 else -VV
def valve():
    t=tf(tuple(VC),tuple(VU),(0,1,0)); b=filt(bx(rr(-22,-14,22,14,2),-15,15,t),1.2,lambda x,y,z,L:abs(L-30)<1 and 0)
    hd=[cyl(VC+VV*13,VV,8,4),cyl(VC+VV*16.5,VV,17.5,3.4),cyl(VC+VV*19.8,VV,13,3),cyl(VC+VV*22,VV,3,5)]
    h=[cyl((-287,630,599),(0,1,0),9.2,17),cyl((-312,630,612),(0,1,0),6.7,17),cyl((-287,667,599),(0,1,0),7.2,20),cyl((-312,667,612),(0,1,0),4.8,20)]+[cyl(VC+A(0,-40,0)+VV*q,(0,1,0),2.7,80) for q in(-9.5,9.5)]
    return max(main(cut(fuse(b,hd),h)),key=vol)
def valve_rings(): return [ring((-287,643,599),(0,1,0),8.05,9.1,2),ring((-312,643,612),(0,1,0),5.55,6.6,2)]
def ac_pipes(): return [tube([(-287,646.5,599),(-287,600,599),(-287,568.2,599)],8.),tube([(-312,646.5,612),(-312,600,612),(-312,568.2,612)],5.5)]
def evap_lines():
    x=XL+4; return [tube([(x-.4,729,613.3),(-205,729,611),(-287,722,599),(-287,668,599)],7.,20),tube([(x-.4,629,631.5),(-184,631,631),(-236,690,628),(-312,704,612),(-312,668,612)],4.6,18)]
def fork():   # aluminium capillary clip plate and the two valve screws
    return [screw(tuple(VC+A(0,15,0)+VV*q),(0,1,0),4.3,3,26,2.4) for q in(-9.5,9.5)]
def sensor():
    g=one(ring((-178,831.3,598),(0,1,0),3.2,9,3),ring((-178,834,598),(0,1,0),3.2,6.3,3.4),ring((-178,837.1,598),(0,1,0),3.2,9,3)); p=one(cyl((-178,752,598),(0,1,0),2.2,40),cyl((-178,790,598),(0,1,0),3.1,56),cyl((-178,845,598),(0,1,0),5.4,7)); q=filt(cyl((-178,748,598),(0,1,0),2.9,14),1.2,lambda x,y,z,L:y<749)
    w=tube([(-178,851,598),(-178,866,600),(-206,868,632),(-234,850,664),(-239,790,668)],1.5,12); return g,one(p,q),w
# ---------- flap motor, control unit, levers
def flap_motor0():
    b=filt(box(-178,672,654,-147,742,708),3.,lambda x,y,z,L:abs(L-31)<1); fl=[box(-150,664,660,-146.5,750,668),box(-150,664,694,-146.5,750,702)]; rim=[box(-164.2,670.8,652.8,-161.8,743.2,709.2)]
    so=box(-188,684,664,-176,716,692); s=fuse(b,fl+rim+[so]); s=cut(s,[box(-190,687,667,-179,713,689)]+[cyl((-160,y,z),(1,0,0),2.2,20) for y,z in((667.5,664),(746.5,698))]); pins=[box(-187,691+5*k,674,-178.6,691.8+5*k,676.5) for k in range(5)]
    s=one(max(main(s),key=vol),pins); lg=sb(-2,-2,2,2)
    P=rd(LineString([(730,684),(730,718),(752,734),(752,741)]).buffer(5.5,cap_style=1),2); lv=one(SX(P,-184,-180.6)[0],cyl((-184,730,684),(1,0,0),9,3.6),cyl((-184,752,741),(1,0,0),3.2,12)); lv=one(lv,cyl((-181,730,684),(1,0,0),4,2.9)); return s,lv
def flap_motor(): return [tr(q,-20.,0,0) for q in flap_motor0()]      # beside the collar, which moved with the blower
RZ=np.radians(38)
def control_unit():
    c=(-259,700,647.6); t=tf(c,(np.cos(RZ),np.sin(RZ),0),(0,0,1)); B=bx(rr(-29,-33,29,33,3),2,26,t); B=one(filt(B,1.6,lambda x,y,z,L:z>673 or 0),bx(sb(-23,-46,23,-32),4,22,t)); B=max(main(cut(B,[bx(sb(-20,-48,20,-36),7,19,t)])),key=vol); B=one(B,[bx(sb(x-.4,-46,x+.4,-35.5),z,z+.8,t) for x in np.linspace(-16,16,7) for z in(10,15)],[bx(sb(-30,-12,-28.6,12),6,22,t),bx(sb(28.6,-12,30,12),6,22,t)])
    Tr=one(bx(rr(-33,-30,33,36.5,3),0,1.8,t),bx(sb(-33,-24,-30.6,30),0,14,t),bx(sb(30.6,-24,33,30),0,14,t),bx(sb(-26,34.2,26,36.5),0,16,t),[bx(sb(s*33-6 if s>0 else -33-6,-4,s*33+6 if s>0 else -33+6,8),0,1.8,t) for s in(1,-1)])
    clip=one(bx(sb(-28,37.2,24,46),6,15,t),bx(sb(-6,20,6,38),26.6,28.4,t),bx(sb(-6,36.6,6,38.4),14,28.4,t),bx(sb(24,39,36,44.4),7.6,13.4,t)); return B,Tr,clip
def levers():
    o=[]
    for x,s,Y,Z,L,a in((141.2,1,806,646,30,0),(141.2,1,764,665,26,0),(-163.4,-1,806,664,28,150)):
        d=A(np.cos(np.radians(a)),np.sin(np.radians(a))); P=rd(LineString([(Y,Z),(Y+d[0]*L,Z+d[1]*L)]).buffer(5.2),1); X=(x+s*4,x+s*7); q=SX(P,min(X),max(X))[0]; e=(Y+d[0]*L,Z+d[1]*L)
        o.append((one(q,cyl((min(x,x+s*11),Y,Z),(1,0,0),7.5,11),cyl((min(x+s*4,x+s*16),*e),(1,0,0),2.2,12),cyl((min(x+s*14,x+s*16),*e),(1,0,0),3.4,2)),A(x+s*10,*e)))
    return o
def hpin(k,a,h): t=fr((0,1111.,633.5),(1,0,0),tuple(U_(A(0,.98,.19)))); g=np.radians(a); p=gp_Pnt(float(k+27*np.cos(g)),float(27*np.sin(g)),float(h)).Transformed(t); return A(p.X(),p.Y(),p.Z())
HP3=((0,90),(65.2,64),(65.2,116))      # drum arms: temperature on the middle knob, defroster and footwell on the outer one
def cables(E):   # inner wire with an eye at both ends, outer sleeve with ferrules; under the radio, through the open front of the console
    mid=[((22,1010,626),(64,950,632),(96,905,640)),((74,1010,626),(100,950,640),(112,900,654)),((20,1010,619),(-50,950,628),(-104,905,646))]; o=[]; hn=U_(A(0,.98,.19))
    for (k,a),h,e in zip(HP3,mid,E):
        p=hpin(k,a,-27); d0=U_(A(*h[0])-p); d0=U_(d0-hn*(d0@hn)*.0); h0=p+d0*26
        s=np.sign(e[0]); q=e+A(0,54,-3); d=U_(e-q)
        tb=lambda j:tube([tuple(h0+d0*j*.1),*h,(e[0]+s*3,886+j*3,e[2]-4),tuple(q-d*j*.1)],2.7,30); L=[]
        for j in(0,.13,.31,.47,.7):      # small shifts until the booleans keep the whole cable
            L.append(one(tb(j),cyl(q-d*(9+j),d,3.6,9),cyl(h0-d0*(1+j),d0,3.6,8),cyl(q-d*2,d,.8,np.linalg.norm(e-q)-1),cyl(p+d0*3,d0,.8,25),ring((e[0]-1,e[1],e[2]),(1,0,0),2.5,4.6,2),ring(tuple(p-hn*1.),tuple(hn),2.4,4.4,2)))
            if vol(L[-1])>5000: break
        o.append(max(L,key=vol))
    e=E[0]; c=one(box(141.2,e[1]+38,e[2]-12,143.2,e[1]+52,e[2]+8),box(141.2,e[1]+38,e[2]+2.2,e[0]+4,e[1]+52,e[2]+3.8),box(e[0]+3.6,e[1]+38,e[2]-6,e[0]+5,e[1]+52,e[2]+3.8)) ; return o,c
# ---------- heater control behind the three knobs (R64 0215, 0216)
HN=A(0,.98,.19); HN=U_(HN)
def heater_control():
    o=A(0,1111.,633.5); t=fr(o,(1,0,0),tuple(HN)); F=lambda P,a,b:bx(P,a,b,t); K=(-65.2,0,65.2)
    pl=rr(-94,-26,94,26,4); ri=[sb(-94,-26,94,-23.6),sb(-94,23.6,94,26)]; base=one(F(pl,-4,-1.6),[F(r,-9,-1.6) for r in ri],[F(Point(k,0).buffer(24.5),-11,-1.6) for k in(0,65.2)],[F(Point(x,y).buffer(3.4),-12,-1.6) for x in(-88,88) for y in(-18,18)])
    base=max(main(cut(base,[F(Point(k,0).buffer(3.2),-14,0) for k in K]+[F(Point(k,0).buffer(22.3),-12,-4) for k in(0,65.2)])),key=vol)
    dr=[]
    for k,L in((0,(90,)),(65.2,(64,116))):
        q=[F(Point(k,0).buffer(21.6).difference(Point(k,0).buffer(15)),-17,-5),F(Point(k,0).buffer(21.6),-19,-16.6),F(Point(k,0).buffer(5.5),-22,-4.4),F(Point(k,0).buffer(2.9),-5,1.2)]
        for a in L: g=np.radians(a); P=(k+27*np.cos(g),27*np.sin(g)); q+=[F(rd(LineString([(k,0),P]).buffer(5),1),-25,-21),F(Point(P).buffer(2.2),-30,-21),F(Point(P).buffer(3.2),-30.8,-29)]
        dr.append(one(*q))
    k=-65.2; sw=one(F(Point(k,0).buffer(16.5),-31,-4.2),F(Point(k,0).buffer(18.4),-9,-4.2),F(Point(k,0).buffer(2.9),-4.5,1.2),[F(affinity.rotate(sb(k+16,-2.4,k+18,2.4),a,origin=(k,0)),-26,-8) for a in range(0,360,45)],F(rr(k-11,-9,k+11,9,2),-40,-30.5)); sw=max(main(cut(sw,[F(sb(k-9,-7,k+9,7),-42,-33)])),key=vol); sw=one(sw,[F(sb(k-7+4.2*i-.4,j-2,k-7+4.2*i+.4,j+2),-38.5,-32) for i in range(4) for j in(-3.5,3.5)])
    ms=one(F(rr(-24,12,-4,21.5,1),-22,-20.2) if 0 else F(rr(36.5-1.5,-22.5,56-1.5,-14.5,1) if 0 else rr(-43,12.5,-26.5,21.5,1),-16,-4.2),F(sb(-41,21,-29,22.4),-14,-8)); bs=one(F(Point(33,17).buffer(4.6),-14,-4.2),F(Point(33,17).buffer(5.6),-7,-4.2),F(sb(29,15.6,37,18.4),-17,-13.6)); return base,dr,sw,ms,bs
# ---------- clock, temperature gauge and voltmeter bodies (R62 0028)
def gauge_bodies():
    n=U_(A(0,.9,.44)); o=[]; soc=[]; m=A(0,1138.8,565.1)-n*24.2
    for X in(-65.2,0,65.2):
        t=fr(m+A(X,0,0),(1,0,0),tuple(n)); F=lambda P,a,b:bx(P,a,b,t); b=one(F(rr(-22.5,-22.5,22.5,22.5,7),-20,-.1),F(rr(-25,-23.6,25,23.6,7),-3,-.1),F(Point(0,0).buffer(12),-22.4,-19),[F(Point(x,y).buffer(3.4),-24,-19) for x,y in((-16,-16),(16,16))],[F(sb(-18,y-.8,18,y+.8),-21,-19) for y in(-15,15)])
        b=max(main(cut(b,[F(Point(13,-13).buffer(5.1),-26,-8),F(sb(-10,14,10,19),-26,-13)]+[F(sb(x-2.4,y-.5,x+2.4,y+.5),-25,-23) for x,y in((-16,-16),(16,16))])),key=vol); b=one(b,[F(sb(x-.4,15,x+.4,18),-21,-12.8) for x in(-6,0,6)]); o.append(b)
        soc.append(one(F(Point(13,-13).buffer(5.),-24.5,-9),F(Point(13,-13).buffer(6.6),-26.5,-24.2) ,F(rr(6.4,-15,19.6,-11,1),-29,-26.2)))
    return o,soc
# ---------- back of the instrument cluster (36 61 157): bulb holders, sockets for the plugs, coding plug
def cluster_back():
    n=U_(A(-.012,-.987,-.162)); k=.343; C=A(324.5,0,0); P0=A(330.,1009.65,886.9)
    def on(u,v): X=324.5+(u-523)*k; Z=779+(925-v)*k*1.03; Y=P0[1]-((X-P0[0])*n[0]+(Z-P0[2])*n[2])/n[1]; return A(X,Y,Z)
    S=[(116,766),(222,704),(481,622),(520,622),(560,622),(822,704),(930,764),(652,830),(523,872)]+[(232+38.7*i,906) for i in range(15)]; L=[(232,762),(812,760),(523,808)]; o=[]
    for (u,v),r in[(q,4.2) for q in S]+[(q,6.4) for q in L]:
        p=on(u,v); t=fr(p,(1,0,.6),tuple(n)); h=2.6; o.append(one(cyl(p+n*.3,n,r-1.1,1),cyl(p+n*.3,n,r,1.3),bx(rr(-r*.9,-1,r*.9,1,.4),1,h,t)))
    con=[]
    for u,v,w,h,rows in((297,716,42,120,12),(750,714,42,120,12),(882,760,44,72,6)):
        p=on(u,v); t=fr(p,(1,0,0),tuple(n)); W,H=w*k/2,h*k/2; D=5 if v<750 else 7; q=bx(rr(-W,-H,W,H,.8).difference(sb(-W+1.4,-H+1.4,W-1.4,H-1.4)),.05,D,t); con.append(one(q,bx(sb(-W+1,-H+1,W-1,H-1),.05,.9,t),[bx(sb(x-.35,y-.35,x+.35,y+.35),.4,D-1.4,t) for x in(-2.2,2.2) for y in np.linspace(-H+4,H-4,rows)]))
    p=on(655,836-28 if 0 else 800); t=fr(on(655,790),(1,0,0),tuple(n)); cod=one(bx(rr(-15,-9,15,9,1.5),.05,5,t),bx(rr(-11,-6,11,6,1),4.6,6.4,t),bx(sb(-4,8.6,4,11),.05,3,t)); return o,con,cod
# ---------- light switch body behind the left panel (R61 0281)
def light_switch():
    n=U_(A(.41,.91,.03)); c=A(559.5,1006,752.5); t=fr(c,(.91,-.41,0),tuple(n)); F=lambda P,a,b:bx(P,a,b,t); b=one(F(rr(-15,-20,15,20,2.5),-66,-37),F(Point(0,0).buffer(9),-38,-31),F(Point(0,0).buffer(3),-32,-24),F(rr(-13,-17,13,17,1.5),-74,-65)); b=max(main(cut(b,[F(sb(-11,-15,11,15),-76,-68)])),key=vol)
    return one(b,[F(sb(x-.5,y-1.6,x+.5,y+1.6),-73,-67) for x in(-6,0,6) for y in(-10,-3.3,3.3,10)],[F(sb(s*15-1.2,-6,s*15+1.2,6),-52,-39) for s in(1,-1)])
# ---------- support tube across the car, its brackets, center leg, column holder (R72 0014)
TY,TZ,TR=935.,718.,19.; XB=508.
def beam():
    tb=main(cut(cyl((-XB,TY,TZ),(1,0,0),TR,2*XB),[cyl((-XB-1,TY,TZ),(1,0,0),TR-2,2*XB+2)]))[0]; return tb
def side_bracket(s):
    c=Point(TY,TZ); P=rd(unary_union([c.buffer(31),Polygon([(TY-27,TZ+8),(TY+20,TZ-24),(TY-8,639),(TY-66,639),(TY-66,664)])]),7); q=P.difference(unary_union([c.buffer(TR+.2),Point(TY-38,656).buffer(9),Point(TY-32,684).buffer(6)])); X=sorted((s*(XB-6),s*(XB-3.6))); a=SX(q,*X)[0]
    col=main(cut(cyl((min(s*(XB-20),s*(XB-4)),TY,TZ),(1,0,0),TR+2.4,16),[cyl((-600,TY,TZ),(1,0,0),TR+.2,1200)]))[0]
    X2=sorted((s*(XB-6),s*(XB+34))); fl=box(X2[0],TY-66,639,X2[1],TY-8,641.4); fl=max(main(cut(fl,[cyl((s*(XB+18),y,620),(0,0,1),4.5,30) for y in(TY-54,TY-20)])),key=vol); return one(a,col,fl),[hexb((s*(XB+18),y,641.5),(0,0,1),13,5.3,3.5) for y in(TY-54,TY-20)]
def center_leg():
    H=475.; w=sb(-26,H,26,TZ-TR-4); q=w.difference(unary_union([Point(0,z).buffer(8) for z in(505,545,585,625,662)])); a=SY(q,903,905.2)[0]; s=[box(x0,903,H,x0+2.2,919,TZ-TR-4) for x0 in(-26,23.8)]; ft=box(-43,893,H-2.2,43,919,H); ft=max(main(cut(ft,[cyl((x,906,H-9),(0,0,1),4.4,20) for x in(-35,35)])),key=vol)
    C=Point(TY,TZ).buffer(TR+2.2).difference(Point(TY,TZ).buffer(TR)).intersection(sb(TY-40,TZ-40,TY+2,TZ+3)); web=rd(Polygon([(903,TZ-TR-22),(919,TZ-TR-22),(924,TZ-TR+3),(TY-TR-1,TZ),(903,TZ-10)]),1).difference(Point(TY,TZ).buffer(TR+.6)); sd=[SX(C,-26,26)[0]]+SX(web,-26,-23.8)+SX(web,23.8,26)+[box(-26,903,TZ-TR-8,26,905.2,TZ-10)]
    return one(a,s,ft,sd),[hexb((x,906,H+.1),(0,0,1),13,5.3,12) for x in(-35,35)]
def col_holder():
    o=[]
    for x in(279,346): o+=SX(rd(Polygon([(TY-6,TZ+22),(TY+TR+4,TZ+17),(1035,738),(1035,722),(TY+TR,TZ-14),(TY+6,TZ-22)]),2).difference(Point(TY,TZ).buffer(TR+.2)),x,x+2.4)
    C=Point(TY,TZ).buffer(TR+2.4).difference(Point(TY,TZ).buffer(TR+.2)).intersection(sb(TY-3,TZ-40,TY+40,TZ+40)); o+=SX(C,270,358); P=sb(270,727.5,358,741).difference(unary_union([Point(290,734).buffer(4.4),Point(336,734).buffer(4.4)])); o+=SY(P,1031.4,1034); return one(o[0],o[1:]),[hexb((x,1031.2,734),(0,-1,0),13,5.3,8) for x in(290,336)]
# ---------- passenger airbag box: outer shape only, closed and empty of any mechanism
def airbag_box():
    x0,x1=-462.,-216.; Y0,Y1,Z0,Z1=888.,964.,744.,776.; b=filt(box(x0,Y0,Z0,x1,Y1,Z1),6,lambda x,y,z,L:z<Z0+.5); s=fuse(b,[box(x0-9,Y0-4,Z1-3,x1+9,Y1+4,Z1-.6)]+[box(x,Y0-1.5,Z0+5,x+3,Y1+1.5,Z1-3) for x in(-420,-380,-300,-260)]); b=max(main(s),key=vol); A_=[]; B=[]
    for x in(-440,-238):
        C=Point(TY,TZ).buffer(TR+2.6).difference(Point(TY,TZ).buffer(TR+.2)).intersection(sb(TY-40,TZ-4,TY+40,TZ+24.5)); pl=unary_union([C,sb(TY-44,TZ-4,TY-TR-.4,TZ-1.4),sb(TY+TR+.4,TZ-4,TY+44,TZ-1.4)]); up=[sb(TY-44,TZ-4,TY-41.4,Z0+1.2) if 0 else sb(TY-44,TZ-4,TY-41.4,TZ+24.6),sb(TY+26,TZ-4,TY+28.4,TZ+25.4)]
        q=one(*[SX(u,x-14,x+14) for u in(C.intersection(sb(TY-40,TZ-4,TY+40,TZ+24.5)),sb(TY-44,TZ-4,TY-TR-1,TZ-1.4),sb(TY+TR+1,TZ-4,TY+44,TZ-1.4),*up)]); q=max(main(cut(q,[cyl((x,y,TZ-12),(0,0,1),4.3,14) for y in(TY-32,TY+37)])),key=vol); A_.append(q); B+=[hexb((x,y,TZ-4.1),(0,0,-1),13,5.3,13) for y in(TY-32,TY+37)]
    return b,A_,B
# ---------- relays behind the glove box (R61 0244 for the carriers)
RC=[('c8862f','orange'),('e9e9e4','white'),('6b4a8c','violet'),('2f5fa8','blue'),('b9bcc0','grey')]
def relays():
    y,z=806.,628.; X=[-540+31.5*i for i in range(5)]; pl=box(X[0]-18,y-20,z-6,X[-1]+18,y+20,z-3.6); up=box(X[0]-18,y-20,z-6,X[-1]+18,y-17.6,z+52); P=max(main(cut(fuse(pl,[up]),[cyl((x,y-30,z+44),(0,1,0),3.3,20) for x in(X[0]-8,X[-1]+8)]+[box(x-10,y-11,z-9,x+10,y+11,z) for x in X])),key=vol); C=[]; R=[]
    for x in X:
        c=filt(box(x-14.5,y-14.5,z-3.4,x+14.5,y+14.5,z+12),1.2,lambda a,b,c_,L:abs(L-15.4)<.5); c=cut(c,[box(x-12.6,y-12.6,z+6,x+12.6,y+12.6,z+20)]+[box(x+dx-3.3,y+dy-1.2,z-6,x+dx+3.3,y+dy+1.2,z+8) for dx,dy in((-6.5,-7),(6.5,-7),(-6.5,0),(6.5,0),(0,8))]); c=one(max(main(c),key=vol),box(x-9.5,y-10.5,z-12,x-7.4,y+10.5,z-3) if 0 else box(x-3,y+14,z-3,x+3,y+15.4,z+18)); C.append(c)
        r=box(x-12.4,y-12.4,z+6.2,x+12.4,y+12.4,z+40); r=filt(r,1.6,lambda a,b,c_,L:c_>z+7); R.append(one(r,[box(x+dx-3.1,y+dy-.4,z-2,x+dx+3.1,y+dy+.4,z+7) for dx,dy in((-6.5,-7),(6.5,-7),(-6.5,0),(6.5,0),(0,8))]))
    return P,C,R
def body_holder():   # pressed arm from the firewall to the steering column bracket (BMW 41117042136), beside the column
    P=rd(Polygon([(620,628),(620,694),(700,690),(890,690),(960,694),(1034,732),(1034,750),(1042,750),(1042,724),(966,672),(890,664),(700,664)]),4); x0,x1=246.,262.
    w=SX(P.difference(unary_union([Point(y,677).buffer(6) for y in(740,800,860)])),x0,x0+2)+SX(P.difference(P.buffer(-2)),x0,x1); fl=[box(x0-16,618.5,624,x1+14,621,700),box(x0,1034,734,x1+6,1046,736.4) if 0 else box(x0,1032,730,x1+4,1034.4,750)]
    s=one(w,fl); return max(main(cut(s,[cyl((x,610,z),(0,1,0),3.4,20) for x in(x0-9,x1+7) for z in(634,690)])),key=vol)
def drains():   # condensation hoses down through the tunnel
    return [max(main(cut(tube([(x,y,473.6),(x,y,462),(x+s*4,y+6,444)],9.,8),[tube([(x,y,484),(x,y,462),(x+s*4,y+6,442)],6.6,8)])),key=vol) for x,y,s in((-96,770,-1),(100,770,1))]
def clutch_switch():
    o=[]
    for Y,Z in((742,700),(742,664)):
        P=rr(484.5,Z-9,502.5,Z+9,3); b=one(SY(P,Y-22,Y+22),SY(rr(486.5,Z-6.5,500.5,Z+6.5,2),Y-36,Y-21),cyl((493.5,Y+21,Z),(0,1,0),4.4,8),cyl((493.5,Y+28,Z),(0,1,0),2.2,9),box(477.3,Y-10,Z-6,485,Y+10,Z+6)); o.append(b)
    return o
if __name__=='__main__':
    only=set(sys.argv[1:]); import trimesh; os.makedirs('g3',exist_ok=True); M='manual'; E_='estimate'; AL,BK,WH,ST='b4b8bb','1c1d1f','e6e2d6','b9bcc0'
    HP,AP=heater_pipes(),ac_pipes(); t=cf(0); hh=heater(); slot=[bx(sh(-24,-7,24,103),-111,146,t)]+HP+AP+[cyl((-178,820,598),(0,1,0),6.4,40)]; hh=cut(hh,slot); hh=max(main(hh if not isinstance(hh,list) else hh),key=vol); put('heater_housing','Heater and air conditioning housing',hh,'202124',M,'64116912251')
    put('heater_core','Heater core (64518398746)',heater_core(),AL,M,'64518398746'); a,b,c=core_plate(); put('heater_core_cover','Heater core cover plate',a,'202124',M); put('heater_core_gasket','Heater core gasket (64118398888)',b,'3a3b3d',M,'64118398888'); put('heater_core_screws','Heater core cover screws',c,ST,M)
    put('heater_pipes','Heater water pipes (64538398747)',HP,ST,M,'64538398747'); put('evaporator_pipes','Evaporator pipes, valve to firewall (64508381190)',AP,ST,M,'64508381190')
    put('evaporator_core','Evaporator core (64518398840)',evaporator(),AL,M,'64518398840'); put('expansion_valve','Expansion valve (64118362851)',valve(),'c4c7ca',M,'64118362851'); put('expansion_valve_rings','Expansion valve sealing rings',valve_rings(),'2f7a4a',M,'64506904700'); put('evaporator_lines','Pipes between evaporator and valve',evap_lines(),ST,M); put('expansion_valve_screws','Expansion valve screws',fork(),ST,M)
    g,p,w=sensor(); put('evaporator_sensor_grommet','Sensor grommet (64511377494)',g,BK,M,'64511377494'); put('evaporator_sensor','Evaporator temperature sensor (64511377476)',p,'8a8d90',M,'64511377476'); put('evaporator_sensor_cable','Evaporator sensor cable',w,BK,M)
    a,b=flap_motor(); put('flap_motor','Fresh air flap motor (64518398838)',a,BK,M,'64518398838'); put('flap_motor_lever','Fresh air flap motor lever',b,WH,M)
    a,b,c=control_unit(); put('ac_control_unit','Air conditioning control unit (64118367931)',a,'26282b',M,'64118367931'); put('ac_control_unit_tray','Tray for the air conditioning control unit',b,'202124',M); put('sensor_plug_clip','Sensor plug with holder',c,WH,M)
    L=levers(); put('heater_flap_levers','Heater flap levers (64518398743)',[x[0] for x in L],WH,E_,'64518398743'); o,c=cables([x[1] for x in L])
    for n,ti,nu,x in zip(('temperature','defroster','footwell'),('Temperature','Defroster','Footwell'),('64518397725','64118397721','64118397723'),o): put(f'heater_cable_{n}',f'{ti} control cable ({nu})',x,BK,E_,nu)
    put('heater_cable_clamp','Control cable clamp (64111367615)',c,ST,E_,'64111367615')
    a,b,c,d,e=heater_control(); put('heater_control_base','Heater control base plate (64118398937)',a,WH,M,'64118398937'); put('heater_control_drums','Heater control cable drums',b,'d9d6cc',M); put('blower_switch','Blower switch (61311376908)',c,BK,M,'61311376908'); put('heater_control_microswitch','Heater control micro switch',d,BK,M); put('heater_control_bulb','Heater control bulb socket (61138353797)',e,'3b6fb0',M,'61138353797')
    a,b=gauge_bodies(); put('center_gauge_bodies','Clock, temperature gauge and voltmeter bodies (62132491474, 62132695215)',a,'2a2b2e',M,'62132695215'); put('center_gauge_bulb_holders','Center gauge bulb sockets (62132695217)',b,BK,M,'62132695217')
    a,b,c=cluster_back(); put('cluster_bulb_holders','Instrument cluster bulb holders',a,'2f3033',M,'62131383311'); put('cluster_plug_sockets','Instrument cluster plug sockets',b,BK,M); put('cluster_coding_plug','Instrument cluster coding plug (62118364215)',c,'3b6fb0',M,'62118364215')
    put('light_switch_body','Light switch body (61318353506)',light_switch(),BK,M,'61318353506')
    put('support_tube','Dashboard support tube (51458410024)',beam(),'2c2f32',M,'51458410024'); BL=[]
    for s,n,nu in((1,'left','51458398095'),(-1,'right','51458398096')): q,b=side_bracket(s); BL+=b; put(f'support_bracket_{n}',f'Support tube bracket, {n} ({nu})',q,'2c2f32',E_,nu)
    q,b=center_leg(); BL+=b; put('support_center','Support tube center leg (51458398751)',q,'2c2f32',E_,'51458398751'); q,b=col_holder(); BL+=b; put('steering_column_holder','Holder for the steering column bracket (51458399089)',q,'2c2f32',E_,'51458399089')
    a,b,c=airbag_box(); put('airbag_box','Passenger airbag box, outer shape only (72128411479)',a,'3a3c3f',M,'72128411479'); put('airbag_box_brackets','Airbag box brackets',b,ST,M); put('support_bolts','Support tube and bracket bolts M8 (07119904279)',BL+c,ST,E_,'07119904279')
    a,b,c=relays(); put('relay_bracket','Relay bracket behind the glove box',a,'2c2f32',E_); put('relay_carriers','Relay carriers behind the glove box',b,BK,M)
    T5={'blue':('Crash alarm relay (61358364691)','61358364691'),'grey':('Hazard warning relay (61361388547)','61361388547')}
    for x,(co,n) in zip(c,RC): put(f'relay_{n}',T5[n][0] if n in T5 else f'Relay behind the glove box, {n}',x,co,E_,T5[n][1] if n in T5 else '')
    put('steering_column_body_holder','Body bracket for the steering column (41117042136)',body_holder(),'c9b400' if 0 else '2c2f32',E_,'41117042136')
    put('condensation_hoses','Condensation water hoses (64111370998)',drains(),BK,E_,'64111370998'); put('clutch_switches','Clutch switches (61318360421, 61318363710)',clutch_switch(),WH,M,'61318360421')
    for f in os.listdir('g3'):
        if f.endswith(('.stl','.brep')): os.remove('g3/'+f)
    for n,q in G.items():
        for i,x in enumerate(q['solids']):
            BRepTools.Write_s(x,f'g3/{n}.{i}.brep'); w=StlAPI_Writer(); w.ASCIIMode=False; w.Write(x,f'g3/{n}.{i}.stl'); m=trimesh.load(f'g3/{n}.{i}.stl'); m.merge_vertices(digits_vertex=4); m.update_faces(m.nondegenerate_faces()); m.export(f'g3/{n}.{i}.stl')
            if not m.is_watertight or m.volume<=0: print('  OPEN',n,i)
    json.dump({n:{k:v for k,v in q.items() if k!='solids'}|{'n':len(q['solids'])} for n,q in G.items()},open('g3/parts.json','w')); print(len(G),'parts',sum(len(q['solids']) for q in G.values()),'solids')
