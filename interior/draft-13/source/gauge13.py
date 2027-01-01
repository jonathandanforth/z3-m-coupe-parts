"""Gauge, heater knob and radio panel of the center console, draft 13. Own frame: x toward the driver, y toward the rear, z up, zero at the panel's middle; G puts it in the car.
Measured on bench-IMG_1011 to 1014: two flat faces, 35 degrees (gauges) and 8 degrees (heater knobs and radio) from upright, a soft fold between them, and a padded shelf on top."""
from ccad import *
from trim13 import solids,soft,CAR,PF,DX
Y0=1150.; G=Location((-3.4+DX,Y0,0),(0,0,-2.5))
BOT=(1193.3,536.9); FOLD=(1151.0,597.6); TOP=(1133.2,727.); END=(1114.6,734.)
P_=Path([(y-Y0,z) for y,z in(BOT,FOLD,TOP,END)],[7.,9.]); T_=3.
def fr(a,b,c):    # plane on a face: u to the driver, v up the face, w outward ; origin c
    d=np.array(b)-np.array(a); d=d/np.linalg.norm(d); return Plane(origin=(0,c[0]-Y0,c[1]),x_dir=(1,0,0),z_dir=(0,d[1],-d[0]))
def at(a,b,z): t=(z-a[1])/(b[1]-a[1]); return (a[0]+(b[0]-a[0])*t,z)
# z_dir x x_dir gives v: (0,d1,-d0) x (1,0,0) = (0*0-(-d0)*0, -d0*1-0, -d1) -> v points down; faces below use fl() to flip
def fl(p): return Plane(origin=p.origin,x_dir=(-1,0,0),z_dir=p.z_dir)           # u to the passenger, v up
FG=fl(fr(BOT,FOLD,at(BOT,FOLD,566.6))); FH=fl(fr(FOLD,TOP,at(FOLD,TOP,627.9)))
SP=64.7; GA=[-SP,0,SP]
# half widths at heights z
WZ=[(530.,98.3),(597.6,106.),(727.,110.),(760.,110.)]
def sides(d,y0=-90,y1=70):
    p=[(w-d,z) for z,w in WZ]; q=p+[(-x,z) for x,z in p[::-1]]; return Solid.extrude(Face(rwire(q,0,lambda x,z:(x,y0,z))),Vector(0,y1-y0,0))
def slab(o0,o1):
    a=P_.off(o0) if o0 else P_; b=P_.off(o1); return closed_x([a,[tuple(a.P[-1]),tuple(b.P[-1])],Path(b.P[::-1],b.R[1:-1][::-1]),[tuple(b.P[0]),tuple(a.P[0])]],-120,120)
def disc(F,u,v,r,a,b): return F*Pos(u,v,a)*Cylinder(r,b-a,align=(Align.CENTER,Align.CENTER,Align.MIN))
def quad(F,pts,r,a,b): return F*rz(pts,r,a,b)
def fb(F,u0,u1,v0,v1,a,b): return F*bx(u0,u1,v0,v1,a,b)
RAD=[(-96.5,31.8),(96.5,31.8),(92.,92.5),(-92.,92.5)]                    # radio opening in the face, u and v from the heater knobs' middle
def grow(d): return [(-96.5-d,31.8-d),(96.5+d,31.8-d),(92.+d,92.5+d),(-92.-d,92.5+d)]
def panel():
    full=slab(0,-T_)&sides(0); S=one(full)
    # side flanges, 14 mm deep, and the outer edge rounded
    fla=one(slab(0,-14.)&sides(0))-one(slab(5,-20)&sides(2.4)); S=one(S+[q for q in solids(fla)]); say('flanges',S.is_valid,round(S.volume/1e3,1))
    S=soft(S,lambda e:abs(abs(e.center().X)-float(np.interp(e.center().Z,[w[0] for w in WZ],[w[1] for w in WZ])))<.3 and e.length>6 and min(abs(np.hypot(e.center().Y-p[0],e.center().Z-p[1])) for p in P_.pts(30))<14 and all(min(np.hypot(q.Y-np.linspace(a[0],b[0],60),q.Z-np.linspace(a[1],b[1],60)).min() for a,b in zip(P_.pts(30)[:-1],P_.pts(30)[1:]))<.25 for q in(e@.2,e@.5,e@.8)),1.4,'outer edge')
    A=[];C=[]
    # radio opening: a sleeve 16 mm deep, a step in its floor, two tabs with slots for the radio's cage
    A.append(quad(FH,grow(2.2),3.,-16.3,-2)-quad(FH,RAD,1.,-20,5)); C.append(quad(FH,RAD,1.2,-4.,5))
    C.append(quad(FH,[(-96.5-.8,31.8-.8),(96.5+.8,31.8-.8),(92.8,93.3),(-92.8,93.3)],2.,-1.2,5))
    for u in(-32.5,32.5):
        t=FH*Pos(u,30.7,0)*Solid.extrude(Face(Wire.make_polygon([Vector(-15.7,-1.1,-16),Vector(15.7,-1.1,-16),Vector(12.9,-1.1,-27.4),Vector(-12.9,-1.1,-27.4)],close=True)),Vector(0,2.2,0)); t=t-fb(FH,u-9,u+9,25,36,-25.2,-19.2); A.append(one(t))
        for s in(-1,1): A.append(FH*Pos(u+s*13.4-.8,31.8,0)*Solid.extrude(Face(Wire.make_polygon([Vector(0,-.5,-15.8),Vector(0,9.,-15.8),Vector(0,-.5,-26.5)],close=True)),Vector(1.6,0,0)))
    # heater knobs: three holes with a small locating nib on top; gauges: three holes
    for u in GA: C.append(disc(FH,u,0,31.,-6,5)-fb(FH,u-1.6,u+1.6,29.9,34,-7,6)); C.append(disc(FG,u,0,26.8,-6,5))
    # shelf behind the knobs' lower edge, in two lengths, with the two screw holes of the heater control unit
    for a,b in((-97.,-33.),(-26.,97.)): A.append(one(fb(FH,a,b,-35.,-32.5,-24.3,-2)-[FH*Pos(u,-40,-11.3)*Rot(-90,0,0)*Cylinder(2.5,20,align=(Align.CENTER,Align.CENTER,Align.MIN)) for u in(-65.3,72.)]))
    # shelf on top: step for the felt, three fine ribs, two locating pins
    e=np.array(END)-np.array(TOP); L=np.linalg.norm(e); e/=L; FS=fl(Plane(origin=(0,TOP[0]-Y0,TOP[1]),x_dir=(1,0,0),z_dir=(0,e[1],-e[0])))
    C+=[fb(FS,-112,112,12.,40,-1.1,3),fb(FS,-112,112,8.2,9.,-.6,3)]; A+=[fb(FS,-11,11,v-.5,v+.5,-1.6,-.5) for v in(14.5,17.5,20.5,23.5)]
    # two tapered pins that find their holes in the dash, each on a small ear of the side flange; screws beside the radio's upper corners
    for s in(-1,1):
        d=Vector(0,-.885,.465); b=Vector(s*112.5,1124.5-Y0,686.); pin=Plane(origin=tuple(b),z_dir=tuple(d))
        A+=[pin*Cone(4.4,2.7,17,align=(Align.CENTER,Align.CENTER,Align.MIN)),pin*Pos(0,0,17)*Cone(2.7,1.1,6.5,align=(Align.CENTER,Align.CENTER,Align.MIN)),one(bx(*sorted((s*104.5,s*117.)),1121-Y0,1137.-Y0,680,692)-slab(-1.5,60))]
        A.append(disc(FH,s*101.,84.,5.,-11,-2)); C.append(disc(FH,s*101.,84.,1.7,-12,-3.5))
    # two screw posts for the strip that holds the gauges
    for u in(-SP/2,SP/2): A+=[disc(FG,u,-30.2,3.,-21.,-2),FG*Pos(u,-29.5,0)*Solid.extrude(Face(Wire.make_polygon([Vector(-9.5,0,-2),Vector(9.5,0,-2),Vector(4.4,0,-20.5),Vector(-4.4,0,-20.5)],close=True)),Vector(0,-1.4,0))]; C.append(disc(FG,u,-30.2,1.3,-22,-4.))
    A+=[fb(FS,-108,108,L-2.4,L,-12,-1.5)]                                    # front edge turned down
    # lower edge: a lip behind the trim's front rim; feet with the screws into the ledges' front ends
    A.append(one(fb(FG,-96.,96.,-37.2,-34.9,-9.,-2)))
    # two legs under the trim: each takes the screw of the trim's post beside the lighter / beside the last switch
    L=G.inverse()*CAR
    for u,v,u0,u1,v0 in((-87.1,26.2,-92.8,-83.6,11.5),(90,24.2,85.2,95.2,15.7)):      # the one beside the lighter reaches further down (bench-IMG_1016)
        leg=one(PF*rz(rect(u0,u1,v0,54.6),[3,3,.4,.4],-21.6,-19.05)+PF*bx(u0,u1,52.3,54.6,-21.6,-4.)+PF*Pos(u,v,-22.6)*Cylinder(4.3,1.2,align=(Align.CENTER,Align.CENTER,Align.MIN))+[PF*bx(u0+q-.9,u0+q+.9,41.,53.,-19.5,-8.) for q in(.9,u1-u0-.9)]-PF*Pos(u,v,-30)*Cylinder(2.2,20,align=(Align.CENTER,Align.CENTER,Align.MIN))); A.append(one(leg.moved(L)-slab(-.6,60)))
    S=one(S+[q for a in A for q in solids(a)]); say('adds',S.is_valid,round(S.volume/1e3,1),len(S.solids())); S=one(S-C); say('cuts',S.is_valid,round(S.volume/1e3,1),len(S.faces())); return S
def clamp():     # black strip round the lower half of the three gauges, held by two screws (shape from bench-IMG_1016, thickness estimated)
    R=29.6
    b=one(Solid.extrude(Face(line_closed(R,1.8)),Vector(0,0,10.5)))
    for u in(-SP/2,SP/2): b=one(b+rz([(u-9,-34.7),(u+9,-34.7),(u+3.,-15.6),(u-3.,-15.6)],[3,3,1,1],0,2.)-cyl((u,-30.2,-1),(0,0,1),2.3,9))
    return FG*Pos(0,0,-23.)*b
def line_closed(R,t):     # the strip's outline: the same chain drawn at R and at R+t
    def ch(R,dy):
        a=math.radians(38); E=[]; P=lambda x,y:Vector(float(x),float(y),0); q=[]
        q.append(('l',P(-96.4,-R*math.sin(a)+.0),P(-SP-R*math.cos(a),-R*math.sin(a))))
        for i,u in enumerate((-SP,0,SP)):
            l,r=P(u-R*math.cos(a),-R*math.sin(a)),P(u+R*math.cos(a),-R*math.sin(a)); q.append(('a',l,P(u,-R),r))
            if i<2: m=u+SP/2; q+=[('l',r,P(m,-15.-dy)),('l',P(m,-15.-dy),P(u+SP-R*math.cos(a),-R*math.sin(a)))]
        q.append(('l',q[-1][-1],P(96.4,-R*math.sin(a)))); return q
    A=ch(R,0);B=ch(R+t,t); e=lambda c:[Edge.make_line(s[1],s[2]) if s[0]=='l' else Edge.make_three_point_arc(s[1],s[2],s[3]) for s in c]
    return Wire.combine(e(A)+[Edge.make_line(A[-1][-1],B[-1][-1])]+e(B)+[Edge.make_line(B[0][1],A[0][1])],tol=1e-3)[0]
def felt():     # two strips of dark blue felt, 1.6 mm, glued on the shelf
    e=np.array(END)-np.array(TOP); L=np.linalg.norm(e); e/=L; FS=fl(Plane(origin=(0,TOP[0]-Y0,TOP[1]),x_dir=(1,0,0),z_dir=(0,e[1],-e[0])))
    o=[FS*rz(rect(a,b,12.2,L+.6),1.,-1.1,.9) for a,b in((-110.5,-11.5),(11.5,110.5))]; return o
if __name__=='__main__':
    O='work/w/c13/out/'; s=panel(); export_step(s,O+'gauge_panel_own.step'); c=s.moved(G); export_step(c,O+'gauge_panel.step'); export_stl(c,O+'gauge_panel.stl',.05,.12)
    c=clamp().moved(G); export_step(c,O+'gauge_clamp.step'); export_stl(c,O+'gauge_clamp.stl',.05,.12)
    f=Compound(felt()).moved(G); export_step(f,O+'panel_felt.step'); export_stl(f,O+'panel_felt.stl',.05,.12); say('saved')
