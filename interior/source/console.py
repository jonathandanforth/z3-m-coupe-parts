from base import *
import obdgeom as O
A='Center console'; SC='phone scan of the console'; PH='photos of a matching M Coupe'
yc=-46.                                                                       # middle of the console, from the scan of 27 Dec
# --- main body: top width from the scan (half widths about the middle), flanks lean out as scanned
SN='phone scan of 27 December, sized by the printed lid'
KS=1.035                                                                      # that scan reads about 3.5 percent small against the printed console lid and the hazard switch
kx=lambda x:-136+(x+136)*KS
ST=[(350,86),(120,87),(-120,91),(-150,95),(-195,101),(-330,110),(-385,115),(-440,120),(-540,124.5),(-640,129)]
# side profile: rear deck, raised leather rails beside the trim, then the curve of the dash panel
RAIL=[(-150,0),(-165,1),(-200,6.5),(-243,13.5),(-300,23),(-335,30),(-352,37),(-372,50),(-387,63),(-394,76),(-403,91),(-410,106),(-415,121),(-419,138),(-422,158),(-424.5,180),(-426,200),(-429,218),(-435,238),(-441,256)]
RAIL=RAIL[:1]+[(kx(x),z*KS) for x,z in RAIL[1:]]
# the stack (gauges, dials, radio, switch row) is turned 3.5 degrees toward the driver, in place: planes in the scan of 27 Dec (4.5, 3.5, 3.4, 2.7), the shifter trim's front edge (3.2), and the dash ends in photos (3.6)
YAW=3.5; KY=math.tan(math.radians(YAW)); wyaw=lambda x:(lambda t:t*t*(3-2*t))(min(max((-225.-x)/125.,0.),1.)); shy=lambda x,y:x+KY*(y-yc)*wyaw(x); XT=-400.; lat=lambda x:KY*max(0.,XT-x)      # axis at X 0, Y 1165 (1191 with the group's move), agreed with the dashboard thread; lat: what lies ahead of the axis moves toward the passenger
def off2(P,o):     # moves an open outline o to its inside (below the deck, ahead of the panel)
    P=np.array(P,float); d=np.diff(P,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; n=np.c_[-d[:,1],d[:,0]]; n*=-1 if n[0]@np.array([0,1])>0 else 1; m=np.r_[n[:1],n[1:]+n[:-1],n[-1:]]
    for k in range(1,len(P)-1): m[k]/=np.dot(m[k],n[k])
    return [tuple(q) for q in P+m*o]
def shell(o):
    def wire(z,g):
        pr=[(x,yc+h+g-o+lat(x),z) for x,h in ST]; pl=[(x,yc-h-g+o+lat(x),z) for x,h in ST[::-1]]
        pr[0]=(350-o,pr[0][1],z); pl[-1]=(350-o,pl[-1][1],z); pr[-1]=(-640+o,pr[-1][1],z); pl[0]=(-640+o,pl[0][1],z)
        return Wire([Edge.make_spline([Vector(*p) for p in pr]),Edge.make_line(pr[-1],pl[0]),Edge.make_spline([Vector(*p) for p in pl]),Edge.make_line(pl[-1],pr[0])])
    plan=Solid.make_loft([wire(262,-14),wire(-140,9)],True); rl=RAIL if not o else off2(RAIL,o)
    pf=[(350-o,-30-o),(289-o,-30-o),(288-o,2-o)]+rl+[(-560,250-o),(-640+o,205-o),(-640+o,-140-(1 if o else 0)),(350-o,-140-(1 if o else 0))]
    return plan&polyloft([[(shy(x,y),y,z) for x,z in pf] for y in(-400,400)])
body=shell(0)-shell(4.5)
# openings
body-=rbox(-112.8,113,-41.5,41.5,-80,60,3)                                   # storage box drops in
body-=rbox(-151,-120.5,-33,31,-14,30,4)                                       # hazard switch pocket
def pz(p,z0,z1): return Solid.extrude(Face(Wire.make_polygon([Vector(x,y,z0) for x,y in p],close=True)),Vector(0,0,z1-z0))
# handbrake recess: open toward the driver's seat, floor about 5 cm down, front wall slopes
zf=lambda x:-49.8+x*.062
def wplan(x0,x1,y1,yd,r0,r1,z): 
    o=[(x0,yd,z)]
    for cx,cy,r,a0,a1 in((x0+r0,y1-r0,r0,180,90),(x1-r1,y1-r1,r1,90,0)): o+=[(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a)),z if z is not None else 0) for a in np.linspace(a0,a1,9)]
    return o+[(x1,yd+3.5,z)]
def well_(g,yd,up=40,dz=0): 
    top=wplan(-149+g,205-g,-50-g,yd,42-g,24-g,0); bot=[(x,y,zf(x)+dz) for x,y,_ in wplan(-119+g,201-g,-53-g,yd,34-g,22-g,0)]; k=up/52.; hi=[(a+(a-d)*k,b+(b-e)*k,(c-f)*k+c) if 0 else (a,b,up) for (a,b,c),(d,e,f) in zip(top,bot)]; bl=[(x,y,z-3) for x,y,z in bot]
    q=polyloft([p[::-1] for p in((bl,bot,top,hi) if up>0 else (bl,bot,top))]); return q if q.volume>0 else polyloft([bl,bot,top,hi] if up>0 else [bl,bot,top])
well=well_(0,-190); body-=well
HWT=lambda s_:float(np.interp(s_,[0,1],[78,88]))
# channel for the shifter trim, button strip and gauge panel
SURF=[(-161,-5),(-243,9),(-335,24.5),(-350,29),(-381,47),(-392,57),(-400,75),(-409,90),(-416,105),(-421,120),(-425,135),(-428,150),(-430,165),(-431,180),(-431.5,195),(-433.5,210),(-437,225),(-442,240),(-446,252),(-451,266)]
hwt0=lambda z,x:float(np.interp(-kx(x),[165,225,285,300,330,360,405],[81,85.8,90,92.4,92.4,94.8,99.9]))/KS if z<56 else float(np.interp(z,[56,250],[98,107]))
hwd=lambda z,x:float(np.interp(-kx(x),[165,225,285,300,330,360,405],[81,85.8,90,91.8,92.9,94.2,95.])) if z<56 else float(np.interp(z,[56,153,250],[92.4,101.8,107]))*KS      # driver's side: the padded rail comes in to the edge of the corrected trim (0.8.1)
def chan(up,dn,w=0):
    SK=[(kx(x),z*KS) for x,z in SURF]; A=off2(SK,dn); B=off2(SK,-up); hwt=lambda z,x:hwt0(z,x)*KS; hd=hwd; return polyloft([[(shy(q[0],y),y+lat(q[0]),q[1]) for q,y in((a,yc-hd(p[1],p[0])-w),(a,yc+hwt(p[1],p[0])+w),(b,yc+hwt(p[1],p[0])+w),(b,yc-hd(p[1],p[0])-w))] for p,a,b in zip(SURF,A,B)])
body-=chan(40,6,.6); body-=chan(2,40,-14)
body-=rbox(224,281,-112,-48,-22,30,6)                                         # rear coin tray
body-=rbox(116,287,-41,41,-60,30,3)                                           # cupholder tub
body-=rbox(296,343,-100,0,-62,0,7)                                            # rear end tray
body=one(TC*one(body)-bx(-400,400,880,1112,733.4,900)-bx(-90,115,915,940,625,655)); add('console_body','Center console body (leather-covered)',A,body,'#2b2c2e','leather over plastic','detailed',SC+' and '+SN)
# --- storage box, in the lid's own axes: rim, latch slot, posts, bumpers from the scan and calipers
t=rbox(-114,113.6,-42.1,42.1,-70,-.5,4); t-=rbox(-107.5,109.5,-31.7,30.3,-66,5,4); t-=rbox(-10.3,4.7,-38.7,-34.7,-20,5,.5)
with BuildSketch(Plane.YZ) as sk:
    with BuildLine():
        l1=Line((27.8,-4),(42.1,-4)); l2=Line(l1@1,(41.5,14)); l3=RadiusArc(l2@1,(39,16.4),-2.6); l4=Line(l3@1,(33,15.8)); l5=RadiusArc(l4@1,(27.8,10),-6); Line(l5@1,l1@0)
    make_face()
for a,b in((-110.5,-96.7),(93.8,112.3)): t+=Pos(a,0,0)*extrude(sk.sketch,b-a)
t-=cyl((-104,34.5,9.5),(1,0,0),1.7,210)
box_=one(t); add('storage_box','Console storage box, rim and hinge posts',A,TC*LIDC*box_,'#303133','ABS','detailed',SC+' and the owner\'s caliper readings')
bump=[Pos(x,-36.5,-.5)*Cylinder(3.2,5.6) for x in(-77.8,88)]
for i,b in enumerate(bump): add(f'lid_bumper_{i+1}',f'Lid rubber bumper {i+1}',A,TC*LIDC*(b-box_),'#141414','rubber','detailed',SC)
rod=cyl((-103.9,34.5,9.5),(1,0,0),1.555,209); add('lid_hinge_rod','Lid hinge rod',A,TC*LIDC*rod,'#b9bdc2','steel','detailed','the owner\'s caliper reading, 3.11 mm')
sl=cyl((-84,34.5,9.5),(1,0,0),3.16,165)-cyl((-85,34.5,9.5),(1,0,0),1.62,170); add('lid_hinge_sleeve','Lid hinge rod sleeve',A,TC*LIDC*sl,'#151515','plastic','detailed','the owner\'s caliper reading, 6.32 mm')
# --- hazard switch
hz=rbox(-149.4,-122.4,-30.4,28.4,-10,1.6,3.5,top=1.2); 
tri=lambda r:Plane.XY*Pos(-136,-6,1.3)*RegularPolygon(r,3,rotation=180)
hzt=extrude(tri(8.4)-tri(5.6),.7)+extrude(tri(3.9)-tri(2.2),.7) if 0 else extrude(tri(8.4)-tri(5.6),.7); add('hazard_switch_symbol','Hazard switch triangle',A,TC*one(hzt),'#d8452f','print','detailed',SC); add('hazard_switch','Hazard switch',A,TC*one(hz),'#232426','ABS','detailed',SC)
fr=rbox(-150.8,-120.7,-32.8,30.8,-13,.2,4)-rbox(-149.9,-121.9,-30.9,28.9,-12,5,3.6); add('hazard_switch_frame','Hazard switch frame',A,TC*fr,'#1c1d1f','ABS','detailed',SC)
# --- shifter and window switch trim: parts of the switch trim design, loaded in place.py
# (the aftermarket red light beside the shifter is left out at the owner's request, 27 Dec 2026)
# --- gauge and radio panel: one curved sheet, everything measured on it in the scan
from scipy.interpolate import CubicSpline as _CS
_z=np.array([p[1] for p in SURF[5:]],float); _x=np.array([p[0] for p in SURF[5:]],float); _pc=__import__('scipy.interpolate',fromlist=['x']).UnivariateSpline(_z,_x,s=6)
def fr(z,dy=0,out=0):       # y across from the middle, local x to the passenger, y up the panel, z out into the cabin
    t=float(_pc(z+12)-_pc(z-12))/24; n=np.array([1,0,-t]); n/=np.linalg.norm(n); o_=(-136+(XT+136)/KS,yc,z); return Pos(*o_)*Rot(0,0,-YAW)*Pos(-o_[0],-o_[1],-o_[2])*Plane(origin=(float(_pc(z))+n[0]*out,yc+dy,z+n[2]*out),x_dir=(0,1,0),z_dir=tuple(n)).location
ZH,ZG,ZR=146.,85.,206.7; HX=(-63,0,63); u_=1/1.0256                                   # u_: true mm into this panel's scan units
RH,RG,RGH=30.,28.*u_,26.65*u_          # rings' outer radius; the gauges' holes are 53.3 mm (photo of a stripped console)
zz=np.linspace(56.8,246.2,30); pp_=[(float(_pc(z)),float(z)) for z in zz]; qq_=off2(pp_[::-1],0)[::-1]; bk_=[(fr(z,0,-3.4).position.X,fr(z,0,-3.4).position.Z) for z in zz]
pn=Pos(KY*(-300-yc),0,0)*Solid.extrude(Face(Wire([Edge.make_spline([Vector(x,-300,z) for x,z in pp_]),Edge.make_line(Vector(pp_[-1][0],-300,pp_[-1][1]),Vector(bk_[-1][0],-300,bk_[-1][1])),Edge.make_spline([Vector(x,-300,z) for x,z in bk_[::-1]]),Edge.make_line(Vector(bk_[0][0],-300,bk_[0][1]),Vector(pp_[0][0],-300,pp_[0][1]))])),Vector(600*KY,600,0))
_xz=lambda z:float(_pc(z)); pn&=Solid.extrude(Face(Wire.make_polygon([Vector(-600,yc+a+KY*(-136+(XT+136)/KS-_xz(z)),z) for a,z in((-94.3/KS*1.0,50),(97.4,50),(102.,153),(106.6,256),(-106.6,256),(-102.,153))],close=True)),Vector(400,0,0))
for x in HX: pn-=fr(ZH,x)*Cylinder(RH-2,40); pn-=fr(ZG,x)*Cylinder(RGH,40)
pn-=fr(ZR)*extrude(RectangleRounded(188.5,59.5,3),30,both=True)
# lip behind the lower edge, under the shifter surround: closes the 1.5 mm joint (corners read from both finished parts)
LIP_={-97.0: [[1166.82, 542.8], [1168.79, 539.44], [1169.33, 534.99], [1171.76, 532.34], [1170.8, 531.46], [1168.1, 534.41], [1167.1, 538.56], [1165.18, 541.84]], 96.0: [[1155.01, 542.8], [1156.98, 539.44], [1156.59, 536.48], [1159.02, 533.82], [1158.06, 532.94], [1155.36, 535.9], [1155.29, 538.56], [1153.37, 541.84]]}
pn=one(pn); _lp=Solid.make_loft([Wire.make_polygon([Vector(x,a_,b_) for a_,b_ in q],close=True) for x,q in LIP_.items()],True)
add('gauge_panel','Center gauge and radio panel',A,one(TC*pn+_lp) if not __import__('os').environ.get('NOLIP') else TC*pn,'#27282a','ABS','detailed',SN)
def ringo(r,ri,h=4.4):                     # chrome ring: round outer bead, groove, thin flat lip inside
    q=[(r-.35,h-1.5),(r-1.5,h-.25),(r-2.5,h-.35),(r-3.1,h-1.5)]; L_=[(ri,h-2.7),(ri,1.05),(r-2.6,1.05),(r-2.6,-3),(r-1.4,-3),(r-1.4,.02),(r,.02),(r,.9)]; V_=lambda p:Vector(p[0],0,p[1])
    w=Wire([Edge.make_line(V_(a),V_(b)) for a,b in zip(L_,L_[1:])]+[Edge.make_spline([V_((r,.9))]+[V_(p) for p in q])]+[Edge.make_line(V_(a),V_(b)) for a,b in zip([q[-1],(q[-1][0],h-2.1),(ri+.3,h-2.3)],[(q[-1][0],h-2.1),(ri+.3,h-2.3),(ri,h-2.7)])])
    return one(revolve(Face(w),Axis.Z))
RHI,RGI=27.3*u_,22.8*u_
add('gauge_rings','Gauge and heater trim rings, chrome (6)',A,[TC*fr(ZH,x)*ringo(RH,RHI) for x in HX]+[TC*fr(ZG,x)*ringo(RG,RGI) for x in HX],'#d5d8dc','chromed plastic','detailed',SN+'; bead, groove and lip from a photo with the camera matched')
UPM=(Align.CENTER,Align.CENTER,Align.MIN)
disc=lambda r,z0,h:Pos(0,0,z0)*Cylinder(r,h,align=UPM)
PH='sizes and depth read in a photo of another M Coupe with the camera matched to six rings (0.3 mm left over)'
DH=1.; add('heater_dials','Heater control dials (3)',A,[TC*fr(ZH,x)*(disc(RHI-.4,-8,8+DH)-disc(18.7*u_,-9,20)) for x in HX],'#1b1b1d','ABS','detailed',PH)
KA=(-32,-132,216); K=[]; KM=[]; KH=11.6
for x,a in zip(HX,KA):
    k=disc(18.*u_,-8,8+DH); b=extrude(SlotOverall(34.4,11.8),KH); b&=Pos(0,0,KH-34)*Rot(90,0,0)*Cylinder(34,60); b&=Pos(0,0,KH-9)*Rot(0,90,0)*(Cylinder(9,60)+Pos(20,0,0)*Box(40,18,60)); b=one(b); k=one(k+Rot(0,0,a)*b); K.append(TC*fr(ZH,x)*k)
    KM.append(TC*fr(ZH,x)*one(Rot(0,0,a)*(Pos(12.6,0,KH-3)*Box(4.8,1.3,8)&(Pos(0,0,.25)*b))-k))
add('heater_knobs','Heater control knobs (3)',A,K,'#232427','ABS','detailed',PH)
def arc_(r0,r1,a0,a1,z=DH,h=.3):          # r0, r1: numbers, or functions of the angle
    n=max(4,int(abs(a1-a0)/5)); G_=np.linspace(a0,a1,n); f=lambda r,g:r(g) if callable(r) else r; q=lambda r,g:Vector(f(r,g)*u_*math.cos(math.radians(g)),f(r,g)*u_*math.sin(math.radians(g)),z)
    return Solid.extrude(Face(Wire.make_polygon([q(r1,g) for g in G_]+[q(r0,g) for g in G_[::-1]],close=True)),Vector(0,0,h))
def txt(t,x,y,h,z=DH): return [Pos(x*u_,y*u_,z)*q for q in extrude(Text(t,font_size=h*u_,font_style=FontStyle.BOLD),.3).solids()]
def ln_(P,w=.7,z=DH,h=.3):                # stroke with round ends through points, true mm
    P=[np.array(p,float)*u_ for p in P]; w*=u_; o=None
    for p in P: q=Pos(p[0],p[1],z)*Cylinder(w/2,h,align=UPM); o=q if o is None else o+q
    for p,q in zip(P,P[1:]):
        d=q-p; l=float(np.hypot(*d)); o+=Pos(*((p+q)/2),z+h/2)*Rot(0,0,math.degrees(math.atan2(d[1],d[0])))*Box(l,w,h)
    return o.solids()
at=lambda r,g,P:[(r*math.cos(math.radians(g))+x,r*math.sin(math.radians(g))+y) for x,y in P]
sh=lambda P,x,y:[(a+x,b+y) for a,b in P]
def body(x,y,s): c_=[(x-s*1.2,y+1.),(x-s*.7,y-1.1),(x+s*1.,y-1.3),(x+s*1.3,y-3)]; return ln_(c_,.8)+list(Pos((x-s*1.)*u_,(y+2.5)*u_,DH)*Cylinder(.85*u_,.3,align=UPM).solids())      # seated figure: head, back, thigh, shin
W=[fr(ZH,-63)*arc_(20.7,24.5,a,b) for a,b in((118,193),(78,-13),(-50,-130))]
wx,wy=at(22.8,98,[(0,0)])[0]; S_=ln_([(wx-3,wy+1),(wx-1.6,wy+1.7),(wx,wy+1.9),(wx+1.6,wy+1.7),(wx+3,wy+1),(wx+2.3,wy-1.2),(wx-2.3,wy-1.2),(wx-3,wy+1)],.6)
for d in(-1.3,0,1.3): S_+=ln_([(wx+d,wy-2.2),(wx+d+.3,wy-1.),(wx+d-.2,wy+.2)],.45)
f1=at(22.6,211.5,[(0,0)])[0]; f2=at(22.6,-31.5,[(0,0)])[0]; S_+=body(f1[0]+1,f1[1],1)+ln_([(f1[0]-2.6,f1[1]-1.2),(f1[0]-1.6,f1[1]-2.8),(f1[0]+.4,f1[1]-3)],.6)+body(f2[0]-.6,f2[1],1)+ln_([(f2[0]+2.6,f2[1]+2.4),(f2[0]+.9,f2[1]+2.4)],.6)+ln_([(f2[0]-3.2,f2[1]-1.2),(f2[0]-2.4,f2[1]-2.8),(f2[0]-.9,f2[1]-3)],.6)
from functools import reduce as _rd
W+=[fr(ZH,-63)*q for q in Compound(_rd(lambda a,b:a+b,S_).solids()).solids()]
W+=[fr(ZH,63)*q for i,t_ in enumerate('43210') for q in txt(t_,22.3*math.cos(math.radians(97+28*i)),22.3*math.sin(math.radians(97+28*i)),4.7)]
fx,fy=at(21.6,243.5,[(0,0)])[0]; F_=None
for i in range(4):                        # fan: four looped blades around a hub
    q=Pos(fx*u_,fy*u_,DH)*Rot(0,0,20+90*i)*Pos(1.85*u_,.35*u_,0)*(Cylinder(1.45*u_,.3,align=UPM)-Cylinder(.85*u_,1)); F_=q if F_ is None else F_+q
F_+=Pos(fx*u_,fy*u_,DH)*Cylinder(.6*u_,.3,align=UPM); W+=[fr(ZH,63)*q for q in F_.solids()]
add('heater_markings','Heater dial markings, white',A,[TC*q for q in W]+KM,'#e6e2d2','print','detailed',PH)
RB=lambda g:float(np.interp(g,(74,146),(25.5,20.2)))                                       # where blue turns into red: two crescents
add('heater_markings_blue','Heater dial marking, blue',A,TC*fr(ZH,0)*arc_(lambda g:max(20.1,RB(g)-.0),25.6,78,231),'#2459c9','print','detailed',PH)
add('heater_markings_red','Heater dial marking, red',A,TC*fr(ZH,0)*arc_(20.1,lambda g:min(25.6,RB(g)+.05),142,-46),'#d0392c','print','detailed',PH)
ZF,ZC=-4.*u_,-2.5*u_                       # the round gauges' faces lie 4 mm behind the panel, the clock's 2.5
GF_=[fr(ZG,x) for x in HX]; add('gauges','Clock, voltmeter and oil temperature gauge',A,[TC*g*(disc(RGI+1.2,-22,22+z_)+(disc(RGI+1.2,-22,23)-disc(RGI+.05,-23,40))) for g,z_ in zip(GF_,(ZC,ZF,ZF))],'#101112','plastic','detailed',PH)
M=[]; pol=lambda r,a:(r*math.sin(math.radians(a)),r*math.cos(math.radians(a)))          # angle clockwise from the top, true mm
def tick(g,z,py,a,r0,r1,w): return GF_[g]*Pos(0,py*u_,0)*Rot(0,0,-a)*Pos(0,(r0+r1)/2*u_,z+.15)*Box(w*u_,(r1-r0)*u_,.3)
for h in range(60): M.append(tick(0,ZC,0,h*6,19.1,21.9,.6 if h%5 else 1.05))
for h in range(1,13): x,y=pol(15.,h*30); M+=[GF_[0]*q for q in txt(str(h),x,y,4.9,ZC)]
PV=-11.; TV=(-44,-36.5,-26.7,-14.6,0,14.6,26.7,36.5,44)                                   # volts 8 to 16: the steps get narrower toward the ends
for i,a in enumerate(TV): M.append(tick(1,ZF,PV,a,22.1,27.3,.95 if i%4==0 else .75))
for s_,x,y in(('8',-13.6,4.05),('12',0,9.45),('16',12.9,4.05)): M+=[GF_[1]*q for q in txt(s_,x,y,5.3,ZF)]
M+=[GF_[1]*q for q in txt('VOLT',0,18.7,3.6,ZF)]
_bt=lambda P:[(x,y+1.35) for x,y in P]; bt_=ln_(_bt([(-4.6,2.3),(4.6,2.3),(4.6,-2.4),(-4.6,-2.4),(-4.6,2.3)]),.55,ZF)+ln_(_bt([(-3.9,3),(-2.5,3)]),.9,ZF)+ln_(_bt([(2.5,3),(3.9,3)]),.9,ZF)+ln_(_bt([(-3.4,.9),(-2.2,.9)]),.4,ZF)+ln_(_bt([(2.2,.9),(3.4,.9)]),.4,ZF)+ln_(_bt([(2.8,.3),(2.8,1.5)]),.4,ZF)
M+=[GF_[1]*q for q in _rd(lambda a,b:a+b,bt_).solids()]
for a in(-44,-22.8,22.8,44): M.append(tick(2,ZF,PV,a,22.1,27.3,.9))
for s_,x,y in(('120',-14.2,2),('200',-7.4,7),('260',7.4,7),('300',14.2,2)): M+=[GF_[2]*q for q in txt(s_,x,y,4.9,ZF)]
M+=[GF_[2]*q for q in txt('F',0,18.7,3.6,ZF)]
oc_=ln_([(-1.9,-2.8),(1.7,-2.8),(4.1,-.4)],.55,ZF)+ln_([(-1.9,-2.8),(-1.9,-1),(1.1,-1),(3.6,-.2)],.55,ZF)+ln_([(-1.9,-1.2),(-4,-.4)],.55,ZF)+ln_([(-.9,-1),(-.9,4.2)],.7,ZF)+ln_([(-.9,3.4),(.6,3.4)],.4,ZF)+ln_([(-.9,2),(.6,2)],.4,ZF)+ln_([(4.6,-1.4),(4.6,-1.1)],.7,ZF)
M+=[GF_[2]*q for q in _rd(lambda a,b:a+b,oc_).solids()]
for g in(1,2): M+=[GF_[g]*q for q in txt('VDO',0,-18.85,4.1,ZF)]
add('gauge_markings','Gauge markings',A,[TC*q for q in M],'#e8e8e4','print','detailed',PH)
def hand(a,l,w0,w1,z,s=0,h=.8): return Rot(0,0,a)*(polyloft([[(-w0/2*u_,s*u_,z+q),(w0/2*u_,s*u_,z+q),(w1/2*u_,l*u_,z+q),(-w1/2*u_,l*u_,z+q)] for q in(0,h)]))
N=[GF_[0]*one(disc(3.4*u_,ZC+.8,1.6)+hand(8,13.2,4.4,1.7,ZC+.8)),GF_[0]*one(disc(3.*u_,ZC+2.6,.8)+hand(149,20.5,3.2,1.1,ZC+2.6)),GF_[1]*Pos(0,PV*u_,0)*one(hand(55,23,2.7,1.3,ZF+2.6,4.6)),GF_[2]*Pos(0,PV*u_,0)*one(hand(55,23,2.7,1.3,ZF+2.6,4.6))]
add('gauge_needles','Gauge needles and clock hands',A,[TC*q for q in N],'#e8502a','plastic','detailed',PH)
HB=[]
for g in(1,2):
    q=disc(5.25*u_,ZF+.2,3.6); q=fil(q,q.faces().sort_by(Axis.Z)[-1].edges(),.7); q-=Rot(0,0,55)*Pos(0,5*u_,ZF+3)*Box(3.*u_,1.6*u_,.9)
    for s_ in(-1,1): q+=Pos(s_*15.15*u_,1.6*u_,ZF)*(Cylinder(2.*u_,.7,align=UPM)-Pos(0,0,.7)*Rot(0,0,35*s_)*Box(4,.6,.6))
    HB+=[TC*GF_[g]*Pos(0,PV*u_,0)*k_ for k_ in q.solids()]+[TC*GF_[g]*Pos(-10*u_,(PV+6.5)*u_,ZF)*Cylinder(.55,2.2,align=UPM)]
kb=disc(1.9*u_,ZC+1,3.6)+disc(5.3*u_,ZC+4.4,5.2); kb=one(kb-[Rot(0,0,i*15)*Pos(5.45*u_,0,ZC+7)*Cylinder(.42,12) for i in range(24)]); kb=fil(kb,[e for e in kb.edges() if e.center().Z>ZC+9.5 and e.length<3],.25) if 0 else kb
HB.append(TC*GF_[0]*kb); add('gauge_hubs','Gauge needle covers and clock setting knob',A,HB,'#17181a','plastic','detailed',PH)
add('gauge_lenses','Gauge glasses (3)',A,[TC*g*one(disc(RGI-.25,.2,1.)-disc(2.2*u_ if i==0 else .01,-5,20)) if i==0 else TC*g*disc(RGI-.25,.2,1.) for i,g in enumerate(GF_)],'#dfe6ea55','clear plastic','approximate','flat; its height in the ring is estimated')
# radio: the aftermarket one in the car, set 3 mm back in its frame; brand left off
FR=fr(ZR); rf=extrude(RectangleRounded(188,59,3),-125)-Pos(0,0,.5)*extrude(RectangleRounded(181,52,2.5),-9.5); rf=one(rf); fc_=Pos(0,1.6,-9)*extrude(RectangleRounded(169,42,3),8.6); fc_=fil(fc_,fc_.faces().sort_by(Axis.Z)[-1].edges(),1.2)
fc_-=Pos(-6,6.5,-.9)*extrude(RectangleRounded(78,18,1.5),3)                                              # display window
for i in range(7): fc_-=Pos(-40+i*14.4,-13.6,-.4)*(extrude(RectangleRounded(13.4,5.4,1)-RectangleRounded(12.4,4.4,.8),3))
fc_-=Pos(57,0,-4)*Cylinder(1.8,12); fc_-=Pos(74,-.5,-.4)*extrude(RectangleRounded(16,19,1.4)-RectangleRounded(15,18,1.2),3); fc_-=Pos(67,-14.4,-.4)*extrude(SlotOverall(29,6.6)-SlotOverall(28,5.6),3)
rd=one(rf+fc_); add('radio','Radio',A,TC*FR*rd,'#141517','electronics','detailed',SN+'; the brand is left off')
vk=Pos(-59,1,-.4)*Cylinder(13.4,13,align=UPM); vk=fil(vk,vk.faces().sort_by(Axis.Z)[-1].edges(),1.8); vk-=Pos(0,0,0)*Pos(-59,1,11.6)*Cylinder(11,2); add('radio_display','Radio display and eject tab',A,[TC*FR*one(Pos(-6,6.5,-.88)*extrude(RectangleRounded(77.6,17.6,1.4),.6)),TC*FR*one(Pos(67,-14.4,-.38)*extrude(SlotOverall(27.8,5.4),.9))],'#3b4754','glass and plastic','detailed',SN+'; display blank')
add('radio_knob','Radio volume knob',A,TC*FR*one(vk-rd),'#a9adb2','plated plastic','detailed',SN)
# bring the parts measured on the new scan to true size, about the hazard switch
for r in REG:
    if r['name'] in('gauge_panel','gauge_rings','heater_dials','heater_knobs','heater_markings','heater_markings_blue','heater_markings_red','gauges','gauge_markings','gauge_needles','gauge_hubs','gauge_lenses','radio','radio_display','radio_knob'):
        c0=(TC*Pos(-136,yc,0)).position; q=[scale(t,KS,about=c0).solids()[0] for t in r['sol'].solids()]; r['sol']=q[0] if len(q)==1 else Compound(q)
# --- handbrake
pan=well_(.6,-136.5,-.6,.4)-well_(3.4,-160,6,3)
from stitch import *
# leather hump under the lever with its center crease
def hump_(x,w,h,cr):
    y0=-79; b=zf(x)-1.5; o=[(x,y0-w,b)]
    for t in np.linspace(math.pi-.06,.06,23): c,q=math.cos(t),math.sin(t); yy=y0+w*np.sign(c)*abs(c)**.6; o.append((x,yy,b+(h-b)*abs(q)**.5-cr*math.exp(-((yy-y0)/2.6)**2)))
    return o+[(x,y0+w,b)]
hx=[-107,-104,-98,-88,-70,-45,-15,10,40,70,105,140,170,188,194]; hm=polyloft([hump_(x,w,h,c) for x,w,h,c in zip(hx,[9,16,22,26,28,28,28,28,28,28,28,28,27,22,15],[-55,-51,-47.5,-45,-43.5,-41,-37,-31,-22,-18,-14,-11,-13,-22,-31],[0,.3,1,1.6,2,2,2,2,2,1.6,1.2,1,.6,0,0])])
JH="the two console scans and the owner\'s photos, about 5 mm"
gp=[(176,-80,-14),(120,-82,2),(40,-84,30.5),(-40,-85,50),(-100,-86,64)]
GP=Spline(*gp); tt=lambda x:min(np.linspace(0,1,801),key=lambda q:abs((GP@float(q)).X-x))
def fr_(x):
    q=float(tt(x)); d=GP%q; return Plane(origin=GP@q,x_dir=tuple(Vector(0,1,0)-d*d.Y),z_dir=d)      # local x to the passenger, y down
def sup(x,a,b,e=3.,n=24,wob=0):
    pl=fr_(x); o=[]
    for t in np.linspace(0,2*np.pi,n,endpoint=False): c,s=math.cos(t),math.sin(t); r=1+wob*math.cos(5*t+x*.13); o.append(tuple(pl.from_local_coords((a*r*np.sign(c)*abs(c)**(2/e),b*r*np.sign(s)*abs(s)**(2/e),0))))
    return o
# sleeve: pleated leather tube over the lever, gathered at the rear
def slsec(x):
    f=min(max((x-105)/70,0),1); f=f*f*(3-2*f); w=.55*math.sin(x*.62)*(1-.5*f)+.8*f*math.sin(x*.31); a,b,e=17.2+w+8.3*f,15.5+.45*math.sin(x*.62+.6)-1.5*f,2.6+2.4*f; pl=fr_(x); o=[]
    for t in np.linspace(0,2*np.pi,32,endpoint=False):
        c,s=math.cos(t),math.sin(t); X=a*np.sign(c)*abs(c)**(2/e); Y=b*np.sign(s)*abs(s)**(2/e)
        if s>0 and X!=0: pass
        o.append((X,Y))
    q=pl.from_local_coords((0,1,0))-pl.origin; up=-1 if q.Z<0 else 1                       # which way is up in this section
    return [tuple(pl.from_local_coords((X,Y-(up*5.5*f*math.exp(-(X/4.5)**2) if Y*up>0 else 0),0))) for X,Y in o]
sl_=one(polyloft([slsec(x) for x in np.r_[np.linspace(178,112,21),np.linspace(108,36,20)]])); pan=pan+hm; pan=one(pan-sl_); add('handbrake_boot_pan','Handbrake leather cover',A,TC*pan,'#212224','leather','detailed',JH)
add('handbrake_boot_sleeve','Handbrake lever boot sleeve',A,TC*sl_,'#242528','leather','detailed',JH)
cl_=loops([sup(x,a,b,2.6,12) for x,a,b in((39,16.5,15),(37.6,18.8,17.4),(34.4,18.8,17.4),(33,16.5,15))],True); add('handbrake_grip_collar','Collar between the handbrake grip and sleeve',A,TC*(cl_-sl_),'#2b2c2f','leather','detailed',JH)
gr_=polyloft([sup(x,a,b,3.4) for x,a,b in((32.6,14.6,14),(20,14.6,14.2),(-20,14.3,15),(-60,14.3,16),(-84,14.6,16.8),(-94,14,16.4),(-99,12.2,14.6),(-100.5,9.5,11.8))])
add('handbrake_lever','Handbrake lever grip',A,TC*gr_,'#1c1d1f','leather','detailed',JH+'; height from the cargo photo')
e0=fr_(-99.5); bn=Location(e0)*(Pos(0,-1,0)*Cylinder(7.6,15,align=(Align.CENTER,Align.CENTER,Align.MIN))); bn=fil(bn,bn.edges(),1.8); bn=one(bn-gr_); add('handbrake_button','Handbrake release button',A,TC*bn,'#0e0e0f','ABS','detailed',JH)
# stitching: two rows along each lower side of the grip and sleeve, one row round the well
HS=[]
for s_ in(-1,1):
    for X,a,b,e in((np.linspace(-84,28,40),14.5,15.2,3.4),(np.linspace(44,132,30),17.3,15.6,2.6)):
        P=[];N=[]
        for x in X:
            pl=fr_(x); bb=b+(1.2*np.interp(x,[-84,20],[1,-.8]) if e>3 else 0); t=math.radians(38); c_,s2=math.cos(t),math.sin(t); P.append(tuple(pl.from_local_coords((s_*a*c_**(2/e),bb*s2**(2/e),0)))); N.append(tuple(pl.from_local_coords((s_*.8,.6,0))-pl.origin))
        for off in(-2.6,2.6): HS+=stitches(P,N,off,4.6,3,.9,.9,.3)
e_=wplan(-154,210,-45,-131,47,29,0); e_=[(x,y,float(np.interp(x,[-165,-150,288],[1,0,2]))) for x,y,_ in e_]
for g in(0,3.4): HS+=stitches([(x+(g if x<0 else -g)*0,y,z) for x,y,z in e_] if not g else [(x,y,z) for x,y,z in [(a,b,float(np.interp(a,[-165,-150,288],[1,0,2]))) for a,b,_ in wplan(-157.4,213.4,-41.8 if 0 else -45,-131,50,32,0)]][:10],np.tile([0,0,1.],(len(e_) if not g else 10,1)),0,5,3.2,1,.9,.3)
RS=[]
_r=resample([(x,0,z) for x,z in off2(RAIL[1:],-.1)],3) if 0 else [(x,0,z) for x,z in off2(RAIL[1:],-.15)]
_n=np.gradient(np.array(_r)[:,[0,2]],axis=0); _n=np.c_[_n[:,1],0*_n[:,0],-_n[:,0]]; _n*=np.sign(_n[:,2]+_n[:,0]*2)[:,None]; _n/=np.linalg.norm(_n,axis=1)[:,None]
HH=lambda x,z:float(np.interp(-x,[-p[0] for p in ST],[p[1] for p in ST]))+9-(z+140)/402*23
for sg in(-1,1):
    for g in(3.2,6.6): RS+=stitches([(shy(x,yc+sg*(HH(x,z)-g)),yc+sg*(HH(x,z)-g)+lat(x),z) for x,_,z in _r],_n,0,5,3.2,1,.9,.3)
add('console_rail_stitching','Console side rail stitching',A,[TC*q for q in RS if q.center().Z<249],'#3a3b3f','thread','detailed',SN)
add('handbrake_stitching','Handbrake grip, sleeve and well stitching',A,[TC*q for q in HS],'#3a3b3f','thread','detailed','seam lines from the owner\'s photos; stitch spacing read from them')
# --- cupholder with its lid, rear trays
JC='the owner\'s photo of the open cupholder at the scan\'s scale, about 2 mm; depth is a guess'
c0=rbox(116.3,286.7,-40.7,40.7,-55,21,3)
for x in(164,243):
    c0+=Pos(x,0,21)*(Cylinder(35.4,1.1,align=(Align.CENTER,Align.CENTER,Align.MIN))); c0-=Pos(x,0,-4)*Cone(31.6,33.4,40,align=(Align.CENTER,Align.CENTER,Align.MIN)); c0-=Pos(x,0,-49)*Cone(27.6,28.8,46,align=(Align.CENTER,Align.CENTER,Align.MIN))
c0-=bx(186,205,-40,-33.2,2,30)                                      # latch slot, driver's side
for s in(-1,1): h_=Pos(281,s*33.4,21)*(bx(-5,4.4,-3.6,3.6,-1,6.6)+Pos(0,0,6.6)*Rot(90,0,0)*Cylinder(4.4,7.2)); c0+=h_
c0-=cyl((281,-60,27.6),(0,1,0),1.75,120)
c0=one(c0); add('cupholder_base','Cupholder, base',A,TC*c0,'#1f2022','ABS','detailed',JC,option='factory cupholder')
rd_=cyl((281,-40.6,27.6),(0,1,0),1.5,81.2); sp_=[]
for s in(-1,1):
    n=5; H=[(281+3.1*math.cos(t),s*(22+t/(2*math.pi)*1.55),27.6+3.1*math.sin(t)) for t in np.linspace(0,2*math.pi*n,n*10+1)]
    hw=Wire([Edge.make_spline([Vector(*p) for p in H])]); a_=sweep(Plane(origin=hw@0,z_dir=hw%0)*RegularPolygon(.7,6),path=hw)
    arm=[(284.1,s*22,27.6),(283.8,s*21.8,36),(277,s*21.5,44.6),(262,s*21.3,46.4)]; b_=tube(arm,.7); sp_+=[one(a_),one(b_)]
add('cupholder_hinge_springs','Cupholder lid hinge rod and springs',A,[TC*rd_]+[TC*q for q in sp_],'#b9bdc2','steel','detailed',JC,option='factory cupholder')
def rr(x0,x1,h,z,r):
    o=[]
    for cx,cy,a0 in((x1-r,h-r,0),(x0+r,h-r,90),(x0+r,-h+r,180),(x1-r,-h+r,270)):
        for a in(5,30,60,85): o.append((cx+r*math.cos(math.radians(a0+a)),cy+r*math.sin(math.radians(a0+a)),z))
    return o
def tilt(p,k): return [(x,y,z+k*(x-116)) for x,y,z in p]
cl=polyloft([tilt(rr(115.2,289,42,22.5,5),.0),tilt(rr(115.6,288.6,41.4,47,5.5),.02),tilt(rr(116.6,287.6,40.4,50.5,6),.025),tilt(rr(120,284.5,37,52.5,6),.027)])
cl-=polyloft([tilt(rr(118,286.2,39.2,20,4),0),tilt(rr(118.4,285.8,38.8,48,4),.022)])
cl-=cyl((281,-60,27.6),(0,1,0),1.75,120)
for y in(-1,1):
    cl+=Pos(137,y*39.3,28)*Rot(0,0,0)*Cylinder(2.6,11)&bx(100,300,-41.5,41.5,20,60)                     # nubs near the front corners
    cl+=bx(268,274,y*27-7,y*27+7,42,50.4)                                                                 # hinge pads
cl+=bx(192,200,-39.6,-35.8,17,40)+bx(192,200,-38.4,-33.6,14.5,18)                                          # latch hook
cl-=Location((117,0,20),(0,90,0))*Pos(0,0,-6)*scale(Cylinder(1,12),by=(5,27,1))                            # scalloped front edge
for x,y in((131,-28),(131,28),(232,-28),(232,28)): cl-=Pos(x,y,48.2+.022*(x-116))*(Cylinder(5.6,1.2)-Cylinder(5,3))   # molding marks
cl=[one(cl)][0]
add('cupholder_lid','Cupholder lid',A,TC*cl,'#1d1e20','ABS','detailed',SC+' for the front end and height; length from the owner\'s photo (174.5 mm, about 10 either way)',option='factory cupholder')
# removable tray for the storage box
st_=rbox(-106.6,108.6,-30.8,29.4,-25,-1.2,5,bot=2.5); st_-=rbox(-104.4,106.4,-28.6,27.2,-22.8,5,4)
lip=rbox(-107.2,109.2,-31.4,30,-3.2,-1.2,5.4)-rbox(-104.4,106.4,-28.6,27.2,-9,5,4); st_+=lip
st_-=pz([(-38,-40),(-38,-22),(-28,-6),(-16,-2),(14,-24),(14,-40)],-40,10)                                     # finger opening in the side wall and floor
st_+=bx(-34,-29,26.4,29,-22,1.2)+bx(-34,-29,25.4,31.4,-.4,1.2)                                             # hook tab on the hinge side
for x in(-72,72): st_-=Pos(x,0,-22.8)*(Cylinder(9.4,.8)-Cylinder(8.8,2))
add('storage_box_tray','Removable tray for the storage box',A,TC*LIDC*one(st_),'#3a3c40','ABS','detailed','shape from the owner\'s photo of it out of the car, sized to the scanned box; which way round it sits is a guess')
tr=rbox(224.6,280.4,-111.4,-48.6,-20,1.6,5.5); tr-=rbox(229,276,-107,-53,-17.5,10,5); add('rear_coin_tray','Console tray beside the cupholder',A,TC*one(tr),'#1f2022','ABS','detailed','traced from the owner\'s photo at the scan\'s scale')
rt=rbox(293,346.5,-103,3,-33,-29.6,8)+rbox(296.4,342.6,-99.6,-.4,-61,-30,7); rt-=rbox(299,340,-97,-3,-58,0,6); add('rear_end_tray','Tray at the rear end of the console',A,TC*one(rt),'#1f2022','ABS','detailed','traced from the owner\'s photo at the scan\'s scale')
# diagnostic socket and its cover, passenger side: geometry and all sizes in obdgeom.py
SO="the owner's console scan of 27 December, where this cover hangs open: outline, ribs, hooks, catches and opening about 1.5 mm; "
add('obd_cover','Cover of the diagnostic socket, marked OBD',A,O.LOC*O.cover(),'#242527','ASA','detailed',SO+"scoop and letters from BMW's photos of 51162497214; thickness 3.8 mm and depth of hooks are estimates",side='one')
add('obd_cover_strap','Strap that keeps the diagnostic socket cover on the car',A,O.LOC*O.strap(),'#4a4c4e','nylon','approximate',"seen in the owner's console scan; folded up behind the closed cover, that course is assumed",side='one')
add('obd_socket','Diagnostic socket (OBD II, 16 pins)',A,O.LOC*Pos(-3,-3,-3)*O.socket(),'#111213','ABS','approximate','shape of the 16-pin standard socket, sizes about 1 mm; place from the adapter plugged in there in the scan; its bracket was not seen',side='one')
