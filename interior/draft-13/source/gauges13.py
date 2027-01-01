"""The three gauges with their backs, and the heater dials, knobs and rings in the gauge panel, draft 13.
Fronts: sizes from a photo of another M Coupe with the camera matched to six rings. Backs: bench-IMG_1015 and 1016 (sizes from the 64.7 mm between the gauges)."""
from ccad import *
from base import *
from trim13 import solids
from gauge13 import G,FG,FH,SP,disc as dsc,fl
from surfmesh import fmesh
REG={}
def add(name,title,asm,shape,color,mat,det,src,*a):
    q=[]
    for s in (shape if isinstance(shape,(list,tuple)) else [shape]): q+=solids(s)
    REG[name]=(title,q,color,mat,det,src)
A='';SN='phone scan';u_=1.;KS=1.;TC=G;ZH,ZG=1,2;HX=(-63,0,63)
def fr(z,x): return (FH if z==ZH else FG).location*Pos(x*SP/63,0,0)
RH,RG,RGH=30.7,28.,26.3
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
GF_=[fr(ZG,x) for x in HX]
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
# ---- backs: white molded cups with twenty shallow flutes, a raised rim and a sunken back plate
def flute(r,n,depth,z0,z1,a0=0.):
    c=Pos(0,0,z0)*Cylinder(r,z1-z0,align=UPM); ch=2*r*math.sin(math.pi/n); R=(ch*ch/4+depth**2)/(2*depth)
    for i in range(n): a=math.radians(a0+360*i/n); d=r*math.cos(math.pi/n)-depth+R+ (r-r*math.cos(math.pi/n))*0; c-=Pos(d*math.cos(a),d*math.sin(a),z0-1)*Cylinder(R,z1-z0+2,align=UPM)
    return one(c)
WB=-35.                         # back rim, measured from the face of the panel
RB_=29.2
def blade(x,y,z0,l,w=6.3,t=.8,a=0.): # flat plug blade with its small hole
    b=Pos(x,y,0)*Rot(0,0,a)*(Pos(0,0,(z0+z0-l)/2)*Box(w,t,l)); tip=Pos(x,y,0)*Rot(0,0,a)*(Pos(0,0,z0-l)*Rot(90,0,0)*(Box(w*3,2,20)-Pos(0,4,0)*Box(w-2.4,8.1,30))) if 0 else None
    b=one(b-Pos(x,y,z0-l+3.)*Rot(0,0,a)*Rot(90,0,0)*Cylinder(.9,4)); return b
def cup(rim=True):
    c=one(flute(RB_,20,.55,WB,-3.2)+disc(25.3,-3.4,1.2)-disc(24.,WB+2.4+1.6,40)); c=one(c-disc(25.6,WB-1,1.+2.4)); return c           # wall, back plate 1.6 mm thick, plate lies 2.4 mm inside the rim
UB,RBX,LBX,LBL=-16.2,5.4,-7.2,12.5
def small_gauge(i,stud,tip):
    w=cup(); zb=WB+2.4; w=one(w-Pos(0,13.8,zb-2)*Cylinder(8.,6,align=UPM))
    w=one(w+[one(Pos(x,5.6,zb-1.7)*Cylinder(3.3,1.8,align=UPM)-Pos(x,5.6,zb-2)*Cylinder(1.2,4,align=UPM)) for x in(-19.,19.)]+[one(Pos(9.9,-10.8,zb-1.1)*Cylinder(3.,1.2,align=UPM)-Pos(9.9,-10.8,zb-2)*Cylinder(.9,5,align=UPM)),
        one(Pos(0,-17.9,zb-1.9)*Box(9.4,1.5,3.9)),one(Pos(-4.9,-11.5,zb-1.9)*Box(1.2,12.5,3.9)),one(Pos(4.9,-11.5,zb-1.9)*Box(1.2,12.5,3.9)),Pos(-6.2,3.2,zb-.7)*Box(2.6,2.6,1.5),Pos(7.2,2.,zb-.7)*Box(2.6,2.6,1.5)])
    w=one(w-Pos(-7.4,-10.6,zb)*Box(.9,10,8)); x,y=stud; l=zb-tip; C2=lambda r,z,h:Pos(x,y,z)*Cylinder(r,h,align=UPM)
    bolt=one(C2(2.,tip,l)); bolt=fil(bolt,[e for e in bolt.edges() if abs(e.center().Z-tip)<.05],.5)            # M4 stud, hexagon nut over a washer, flat plate under both
    nut=one(Pos(x,y,zb-4.)*extrude(RegularPolygon(3.5,6,major_radius=False),3.)-C2(2.02,zb-9,12)); wash=one(C2(4.4,zb-1.,.5)-C2(2.1,zb-3,9)); pl=one(Pos(x,y-3.,zb-.25)*Box(7.4,8.4,.5)-C2(2.05,zb-4,9)); pl=one(pl+blade(x,UB,zb+.1,8.7,6.3,.8))     # plate under the nut, bent up into an upright blade (contact 2)
    L=[bolt,nut,wash,pl,blade(RBX,-9.3,zb,7.4,6.3,.8,90)]
    if i==2: L.append(blade(LBX,-10.6,zb,LBL,6.3,.8,90))      # only the oil gauge has the third contact; the voltmeter's slot is empty
    return w,L
def bulb(zb,back=-47.8,tip=-55.,ri=7.6):        # black bulb socket, a quarter turn locks it; two blades for the plug sit 3.8 mm above its middle
    k=one(Pos(0,0,zb-1.9)*Cylinder(9.9,1.8,align=UPM)+Pos(0,1.5,back)*extrude(RectangleRounded(13.3,10.5,1.2),zb-1.-back)+Pos(0,0,zb-.2)*Cylinder(ri,8,align=UPM)+[Pos(s*(ri+.3),0,zb+2.6)*Box(2.,4,1.6) for s in(-1,1)])
    k=one(k-Pos(0,-1.5,back-1)*Box(5.,1.6,5)); return k,[blade(s*5.3,3.8,back+.3,back+.3-tip,4.8,.8,90) for s in(-1,1)],one(Pos(0,0,zb+7.6)*Cylinder(2.4,7.6,align=UPM)+Pos(0,0,zb+15.2)*Sphere(2.4))
CB=(-3.6,19.6)
def clock():
    zb=-49.; zs=-34.; w=one(flute(RB_,20,.55,zs,-3.2)+disc(25.3,-3.4,1.2)+disc(25.,zb,20)-disc(23.4,zb+1.7,60))
    w=one(w-Pos(*CB,zb-3)*Cylinder(7.5,12,align=UPM)); w=one(w+one(one(Pos(*CB,zb-2.)*(Cylinder(8.9,3.2,align=UPM)-Cylinder(7.5,12)))&disc(25.,zb-4,9)))
    w=one(w+[one(Pos(x,y,-69.)*Cylinder(3.,69+zb+1.,align=UPM)) for x,y in((16.,-.8),(-17.1,16.7))]); w=fil(w,[e for e in w.edges() if abs(e.center().Z+69)<.05 and e.length<20],.8)
    return w,[blade(-11.3,-7.6,zb,13.5,6.3,.8,55),blade(-4.7,-11.6,zb,13.5,6.3,.8,-39)]
def backs():
    W=[];M=[];K=[];B=[]
    w,m=clock(); g=TC*GF_[0]; W.append(g*w); M+=[g*q for q in m]
    for i,st,tp_ in((1,(-.7,-7.6),-44.5),(2,(-.1,-9.2),-45.3)):
        w,m=small_gauge(i,st,tp_); g=TC*GF_[i]; W.append(g*w); M+=[g*q for q in m]
    for i,(x,y) in enumerate((CB,(0,13.8),(0,13.8))):    # one bulb socket per gauge; two stayed in the harness, the oil gauge's is on the photo
        k,bl,lamp=bulb(-49.,-62.5,-69.5,7.2) if i==0 else bulb(WB+2.4); g=TC*GF_[i]*Pos(x,y,0); K.append(g*k); M+=[g*q for q in bl]; B.append(g*lamp)
    W=[one(w-[q for q in M+K if (q.bounding_box().center()-w.bounding_box().center()).length<45]) for w in W]
    add('gauge_backs','Gauge housings, white',A,W,'#eeeeea','plastic','detailed','bench-IMG_1015/1016'); add('gauge_terminals','Gauge terminals, studs and nuts',A,M,'#b9b8b0','tinned brass','detailed','bench-IMG_1015/1016')
    add('gauge_bulb_sockets','Gauge bulb sockets (3)',A,K,'#1a1a1c','plastic','detailed','bench-IMG_1015/1016'); add('gauge_bulbs','Gauge bulbs (3)',A,B,'#e8e4d0','glass','approximate','size estimated')
if __name__=='__main__':
    import sys
    backs(); N=sys.argv[1:] or list(REG); O='work/w/c13/out/'
    for n in N: c=REG[n][1]; c=c[0] if len(c)==1 else Compound(c); export_step(c,O+n+'.step'); fmesh(c,.04,.2).export(O+n+'.stl'); print(n,len(REG[n][1]),all(q.is_valid for q in REG[n][1]),round(c.volume/1e3,2),flush=True)
    say('saved')
