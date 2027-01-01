"""Warning chime of the center console (the part behind the slotted grille in the driver's footwell), draft 13: one black housing with grille, green back, contacts.
Measured: barrel from bench-IMG_1015/1016 (0.5 mm left over), grille from bench-IMG_1013, green back flattened from IMG_1001 and IMG_1009. Estimated: wall thickness, what is inside (buzzer not seen, left empty).
Own frame: x along the grille's long side (up and forward), y forward and down, z out of the wall; zero on the wall's outer face in the middle of the grille."""
from ccad import *
from trim13 import solids
from surfmesh import fmesh
UP=(Align.CENTER,Align.CENTER,Align.MIN)
GQ=np.array([(1045.8,499.4),(1071.6,516.1),(1099.9,469.7),(1072.3,452.6)])
def frame():
    c=GQ.mean(0); f=lambda y,z:float(wx(1,y,z)); d=5.; n=np.array([1,-(f(c[0]+d,c[1])-f(c[0]-d,c[1]))/2/d,-(f(c[0],c[1]+d)-f(c[0],c[1]-d))/2/d]); n/=np.linalg.norm(n)
    Q=np.array([[f(*p),*p] for p in GQ]); l=Q[0]-Q[3]+Q[1]-Q[2]; l-=n*(l@n); l/=np.linalg.norm(l); o=np.array([f(*c),*c]); return Plane(origin=tuple(o),x_dir=tuple(l),z_dir=tuple(n)).location
CH=frame(); GL,GW=56.3,33.3; BK,FR=-65.5,-16.; R=27.7; WT=3.7
cy=lambda r,z0,z1,x=0,y=0:Pos(x,y,z0)*Cylinder(r,z1-z0,align=UP)
def rr(l,w,r,z0,z1,x=0,y=0): return Pos(x,y,z0)*extrude(RectangleRounded(l,w,r),z1-z0)
OL,OW_=52.3,29.3                                               # hole in the console's side: 2 mm smaller than the grille all round (estimated)
def opening(): return CH*one(rr(OL,OW_,3.4,-14,8)+rr(GL+.5,GW+.5,5.5,0,9))          # the grille sits on a flat seat (the wall there is twisted by about 1 mm)
def six(d): return [(34.5-d,17.5-d*.6),(4.5-d*.3,34.8-d),(-4.5+d*.3,34.8-d),(-34.5+d,17.5-d*.6),(-34.5+d,-17.5+d*.6),(-4.5+d*.3,-34.8+d),(4.5-d*.3,-34.8+d),(34.5-d,-17.5+d*.6)]
def sx(d,z0,z1,r=4.): return rz(six(d),[max(.5,r-d*.5)]*8,z0,z1)
A4=(45,135,225,315)
def housing():
    b=cy(R,BK,FR)-cy(R-1.8,BK-1,FR-2.2)-cy(20.,FR-5,FR+1)                                  # barrel with a front wall
    b=one(b+(cy(24.5,FR-1.,FR+1.6)-cy(20.,FR-2,FR+3)))                                        # neck between barrel and flange
    box=sx(2.2,FR+.5,-6.2)-sx(4.2,FR+2.4,-5); rim=sx(0,-6.4,-WT-.1)                       # flange: box, and a rim that rests on the inside of the wall; the grille's collar reaches into it
    q=one(box+rim); q=one(q-rr(OL+1.,OW_+1.,3.4,-9.,0)-rr(OL+3.4,13.,1.,-9.,0)-cy(20.,FR-1,FR+3)); b=one(b+q); say('body',b.is_valid,round(b.volume/1e3,2)); C=[]
    for a in A4:                                                                                # four windows for the back's hooks, four spring tongues
        t=Rot(0,0,a); C.append(t*Pos(R,0,(-49.-55.8)/2)*Box(8,5.6,6.8)); w=7.2
        C+=[t*Pos(R,s*w/2,(-20.2-34.6)/2)*Box(8,.7,14.4) for s in(-1,1)]+[t*Pos(R,0,-20.2)*Box(8,w+.7,.7)]
    b=one(b-C); say('slots',b.is_valid,round(b.volume/1e3,2))
    for a in(0,180):                                                                            # flat recess with a snap hook on both ends, letters on its rear rib
        t=Rot(0,0,a); b=one(b+t*((Pos(22.9,0,(-37.6+FR)/2)*Box(3.6,25.,-37.6*-1+FR)&cy(R,BK,FR))-cy(19.,BK,0))); b=one(b-t*Pos(25.2+4,0,(-37.2+FR)/2)*Box(8,22.9,37.2+FR+.01)); b=one(b-t*Pos(23.+3,0,(-33.6+FR)/2)*Box(6,20.5,33.6+FR+.01))
        b=one(b-[t*Pos(23,s*4.4,-24.6)*Box(6,.8,15.5) for s in(-1,1)]); b=one(b+t*(Pos(23.,0,-19.3)*Box(2.6,8,2.6)))
    t=Rot(0,0,180); tx=extrude(Text('>PA66-GF50<',2.6,font_style=FontStyle.BOLD,align=(Align.CENTER,Align.CENTER)),.5); pl=Plane(origin=(25.,0,-35.4),x_dir=(0,1,0),z_dir=(1,0,0)).location
    b=one(b+[q for q in (t*(pl*tx)).solids()]); say('pads',b.is_valid,round(b.volume/1e3,2)); return b
def grille():              # BMW 51 16 8 398 996: clipped in from outside. Face and slots measured on IMG_1013; collar and hooks behind it estimated, no photo of its back
    p=rr(GL,GW,5.3,.02,1.9); p=fil(p,p.faces().sort_by(Axis.Z)[-1].edges(),1.1); c=rr(OL-.5,OW_-.5,3.1,-5.6,.5)-rr(OL-3.7,OW_-3.7,1.6,-9,-.0); p=one(p+c)
    f=lambda l,w,y,z0,z1:Pos(0,y,z0)*extrude(SlotOverall(l,w),z1-z0); C=[f(51.,3.6,s*4.1,-9,4) for s in(-1,1)]
    for s in(-1,1): C+=[f(45.5,3.6,s*12.3,1.,4),Pos(0,s*12.3,0)*Box(18.5,3.6,20)]
    # collar cut down to four spring legs: the two on the short sides hook behind the wall, the two on the long sides behind the chime's rim
    for sx_ in(-1,1):
        for sy_ in(-1,1): C.append(bx(*sorted((sx_*16.,sx_*40.)),*sorted((sy_*7.,sy_*30.)),-9,-1.2))
    C+=[bx(-16.1,-10.,-20,20,-9,-1.2),bx(10.,16.1,-20,20,-9,-1.2)] ; p=one(p-C); H=[]
    for s in(-1,1):
        x=s*(OL/2-.3); q=Solid.extrude(Face(Wire.make_polygon([Vector(x,-6.,-3.3),Vector(x+s*1.3,-6.,-3.3),Vector(x+s*1.3,-6.,-3.7),Vector(x,-6.,-5.6)],close=True)),Vector(0,12.,0)); H.append(q)
    return one(p+H)
P3=(-6.5,-.4,5.7)      # three contacts under the cream plug (BMW's connector view 04-3); the other groups are seen on the photo
PINS=[(-11.8,y) for y in P3]+[(1.2,-14.),(1.2,12.)]+[(13.,y) for y in(-7.,-1.,5.)]
def back():
    z=BK+.8; b=cy(R-2.,z,z+2.2); b=b+[Pos(x,y,z)*extrude(Rectangle(l,w),7.5) for x,y,l,w in((-11.8,-.3,11.5,37.),(1.2,-15.,11.,18.),(1.2,10.5,11.,19.),(13.,-1.,12.,26.))]; b=one(one(b)&cy(R-2.,z-1,z+40)); C=[]
    C+=[rr(9.,25.,1.5,z-1,z+5.5,-11.8,-.4),Pos(-12.4,-15.7,z)*Box(8.,2.5,9),Pos(-12.4,16.,z)*Box(8.,2.5,9)]
    C+=[rr(8.6,7.6,1.5,z-1,z+5.5,1.2,-13.7),Pos(1.6,-20.8,z)*Box(8.,2.5,9),Pos(1.6,-8.2,z)*Box(8.,2.2,9),rr(8.6,9.6,1.5,z-1,z+5.5,1.2,9.3),Pos(1.6,2.2,z)*Box(8.,2.5,9),Pos(1.6,17.4,z)*Box(8.,2.5,9)]
    C+=[rr(9.6,23.,1.2,z-1,z+5.5,13.,-1.)]+[cy(.77,z-2,z+12,x,y) for x,y in PINS]        # the contacts sit in their own holes
    b=one(b-C)
    for a in A4:
        t=Rot(0,0,a); b=one(b+t*(Pos(24.9,0,(z+.5-47.2)/2)*Box(1.5,5.,-47.2-z-.5)&cy(R-2.,z-1,-40))); b=one(b+t*Pos(0,0,0)*(ry([(-2.4,-54.9),(2.4,-54.9),(2.4,-49.9),(-2.4,-49.9)],0,24.6,R-.5)&cy(R-.5,-60,-40)))
    lg=Pos(3.4,-4.4,z-.22)*(extrude(Circle(3.),.4)-extrude(Circle(2.6),.4)); tx=extrude(Text('2',3.,align=(Align.CENTER,Align.CENTER)),.4)
    b=one(b+lg); say('back',b.is_valid,round(b.volume/1e3,2)); return b
def pins():
    z=BK+.8; o=[]
    for x,y in PINS: p=cy(.75,z+.6,z+10.,x,y); p=fil(p,[e for e in p.edges() if abs(e.center().Z-z-.6)<.01],.4); o.append(one(p))
    return o
if __name__=='__main__':
    O='work/w/c13/out/'
    for n,f in(('console_grille',grille),('chime_housing',housing),('chime_back',back),('chime_pins',pins)):
        s=f(); s=Compound(s) if isinstance(s,list) else s; c=s.moved(CH); export_step(s,O+n+'_own.step'); export_step(c,O+n+'.step'); fmesh(c,.04,.2).export(O+n+'.stl')
    say('saved')
