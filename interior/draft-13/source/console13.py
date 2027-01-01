"""One-piece shell of the center console, draft 13. Drawn from true lines, arcs and single smooth surfaces, in the frame the console was scanned in (the export moves the whole group by DG).
Sizes: steel ruler photos bench-IMG_1011..1016 with solved cameras; scans 152141 (from above) and 162022 (from below) brought to the ruler's scale."""
from ccad import *
W_=3.0                                                                          # wall thickness
# ---- outlines in Y,Z
A_=math.radians(32.18); SLP=math.tan(A_)
DECK=Path([(1426,476.6),(1865.3,472.8),(1963.8,472.8+SLP*98.5),(1974,468)],[26,10])       # deck, rising rear end at 32 degrees, lip, rear face
ZB=364.8
def low(s,y): u=1830-np.asarray(y,float); return ZB+(.04996*u+1.984e-5*u*u if s>0 else .0729*u)
def lowcurve(s,y0,y1):    # exact: parabola (driver), straight (passenger); from y1 back to y0
    a,b=(y1,float(low(s,y1))),(y0,float(low(s,y0)))
    if s<0: return [a,b]
    m=(y0+y1)/2; k=(float(low(s,y1))+(-.04996-2*1.984e-5*(1830-y1))*(m-y1)); return (a,(m,k),b)
def rear(s): g=.04996 if s>0 else .0729; u=77. if s>0 else 82.; return ((1974,468),(1974,412 if s>0 else 408),(1830+u,ZB-g*u),(1830,ZB))
def outline(s,y0=1426.): return [DECK,rear(s),lowcurve(s,y0,1830.),[(y0,float(low(s,y0))),(y0,476.6)]]
def halves(o,f): return one(Solid.extrude(wall(1,o),Vector(-125,0,0))&f(1,-5,150)+Solid.extrude(wall(-1,o),Vector(125,0,0))&f(-1,-150,-5)) if 0 else one((Solid.extrude(wall(1,o),Vector(-125,0,0))&f(1,-5,150))+(Solid.extrude(wall(-1,o),Vector(125,0,0))&f(-1,-150,-5)))
V=halves(0,lambda s,a,b:closed_x(outline(s),a,b)); say('outer',V.is_valid,len(V.faces()))
ZC=484.
def topround(v,r,zc):
    u=one(v&bx(-200,200,1400,2000,zc,600)) if zc else v
    for k in(1,.9,.75,.5):
        es=[e for e in u.edges() if abs(e.center().X)>60 and e.bounding_box().size.Y>.5 and e.center().Z>zc+.3 and e.center().Y>1426.5]
        try:
            t=u.fillet(r*k,es)
            if t.is_valid: say('rounded',r*k,len(es)); return t
        except Exception as ex: pass
    say('NOT rounded'); return u
# upper edges 9 mm round; the cut is a slanted plane that passes below the deck edge everywhere
def split(v,up): 
    b=Solid.extrude(Face(Wire.make_polygon([Vector(-200,y,z) for y,z in ((1400,462),(1868,458),(1960,486),(2000,486),(2000,620),(1400,620))],close=True)),Vector(400,0,0)); return one(v&b) if up else one(v-b)
def rounded(v,r):
    u,l=split(v,1),split(v,0)
    es=[e for e in u.edges() if abs(e.center().X)>60 and e.center().Y>1426.5 and (lambda b:b.size.Y+b.size.Z>.3 and b.size.X<12)(e.bounding_box())]
    P=np.array([(1400,462),(1868,458),(1960,486),(2000,486)]); es=[e for e in es if min(abs(np.interp(p.Y,P[:,0],P[:,1])-p.Z) for p in(e@.3,e@.7))>1.5]
    for k in(1,.95,.85,.7,.5):
        try:
            t=u.fillet(r*k,es)
            if t.is_valid: say('rounded',round(r*k,1),len(es)); return one(t+one(l&CB))
        except Exception as ex: pass
    say('NOT rounded',len(es),[tuple(round(c) for c in e.center()) for e in es]); return v
# the rear corners fade from sharp at the lower edge to 9 mm at the lip
def corners(o):
    L=[]
    yr=lambda z:1974-max(0,z-468)*(1974-1963.8)/(4.8+SLP*98.5)
    for z,r in((330,.3),(425,.3),(468,6.5),(486,9.),(560,9.)):
        Y=yr(z); pt=[(float(wx(-1,Y,z)),Y-o),(float(wx(1,Y,z)),Y-o),(float(wx(1,1930,z)),1930),(160,1930),(160,1380),(-160,1380),(-160,1930),(float(wx(-1,1930,z)),1930)]
        L.append(rwire(pt,[r,r,0,0,0,0,0,0],lambda x,y,z=z:(x,y,z)))
    return [Solid.loft([a,b],True) for a,b in zip(L[:-1],L[1:])]
cb=corners(0.); CB=one(cb[0]+cb[1:]); V=rounded(V,9.); say('outer',V.is_valid,len(V.faces()))
DI=DECK.off(W_)
def inl(s,a,b):
    P=[(1420,DI.P[0][1])]+[tuple(p) for p in DI.P[1:3]]; return closed_x([Path([P[0],P[1],P[2],(1971,310)],[26+W_,7.5]),[(1971,310),(1420,310)],[(1420,310),P[0]]],a,b)
I=halves(W_,inl)
def round_in(v,r):
    es=[e for e in v.edges() if abs(e.center().X)>60 and e.center().Y>1421 and e.center().Z>380 and (lambda b:b.size.Y+b.size.Z>2 and b.size.X<12)(e.bounding_box())]
    for k in(1,.9,.8,.6):
        try:
            t=v.fillet(r*k,es)
            if t.is_valid: say('inner rounded',round(r*k,1),len(es)); return t
        except Exception: pass
    say('inner NOT rounded',len(es)); return v
def round_in(v,r):      # one tangent chain: deck edge, rise, lip and rear corner of each side
    es=[e for e in v.edges() if abs(e.center().X)>60 and e.center().Y>1421 and e.center().Z>380 and (lambda b:b.size.Y+b.size.Z>.5 and b.size.X<12)(e.bounding_box())]
    for k in(1,.9,.8,.6,.4):
        try:
            t=v.fillet(r*k,es)
            if t.is_valid: say('inner rounded',round(r*k,1),len(es)); return t
        except Exception: pass
    say('inner NOT rounded',len(es),[[round(c) for c in e.center()] for e in es]); return v
I=round_in(I,6.); say('inner',I.is_valid,len(I.faces()),round(V.volume/1e3),round(I.volume/1e3))

# ================= handbrake well: open toward the driver, dished round the slot
FL=Path([(1424,484.),(1447.5,466.2),(1483.1,413.9+.03*117),(1640,413.6-.03*40),(1822.5,471.7),(1852,480.)],[20,42,250,30])        # falls 56 degrees, level floor, rises 18 degrees to the deck
ZW=FL.z
def above(P,x0,x1,zt=560):
    p=P.P; return closed_x([P,[tuple(P.S[-1][-1]),(P.S[-1][-1][0],zt)],[(P.S[-1][-1][0],zt),(P.S[0][1][0],zt)],[(P.S[0][1][0],zt),tuple(P.S[0][1])]],x0,x1)
def wellplan(o,z): k=(475-z)*.17; return [(150,1436.5-o-k*.3),(1.6-o+k,1436.5-o-k*.3),(3.9-o+k,1821.8+o+k*.3),(150,1821.8+o+k*.3)],[0,40+o*.5,19+o*.5,0]
def well(o):
    (p0,r0),(p1,r1)=wellplan(o,390),wellplan(o,510); return one(taper(p0,r0,390,p1,r1,510)&above(FL.off(o),-20,149))
def soft(s,sel,r,tag):
    es=[e for e in s.edges() if sel(e)]
    for k in(1,.85,.7,.5,.3):
        try:
            t=s.fillet(r*k,es)
            if t.is_valid and t.volume>0: say(tag,'r',round(r*k,1),len(es)); return t
        except Exception: pass
    say(tag,'not rounded',len(es)); return s
fl=lambda e:all(abs(p.Z-ZW(p.Y))<.4 for p in(e@.2,e@.5,e@.8)) and max(p.X for p in(e@0,e@.5,e@1))<148
WL=well(0); WL=soft(WL,lambda e:fl(e) and e.center().Y>1446,8,'well floor'); WL3=well(W_); say('well',WL.is_valid,WL3.is_valid)
# ================= long tray, 0.4 degrees out of line with the shell, walls 2 degrees open
TRK=.0068; tr=lambda x,y:x+TRK*(y-1660); ROT=Location((0,1660,0),(0,0,-math.degrees(TRK)))*Location((0,-1660,0))
TX0,TX1,TY0,TY1=-74.1,-10.7,1477.,1849.
def drafted(x0,x1,y0,y1,z0,z1,r,d=.035,dr=.17): # from floor z0 up; the rear wall leans more
    h=z1-z0; zt=475-z0; q=lambda z:(z-475)*d; a=q(z0); b=q(z1); e=lambda z:(z-475)*dr; return taper(rect(x0-a,x1+a,y0-a,y1+e(z0)),[r]*4,z0,rect(x0-b,x1+b,y0-b,y1+e(z1)),[r]*4,z1)
def tray(o):
    a=drafted(TX0-o,TX1+o,1497-o,TY1+o,421.5-o,500,6+o); b=drafted(TX0-o,TX1+o,1497-o,1598+o,417-o,500,6+o,dr=.03) if 0 else taper(rect(TX0+1.9-o,TX1-1.9+o,1497-o,1598+o),[6+o]*4,417-o,rect(TX0+1.6-o,TX1-1.6+o,1497-o,1602+o),[6+o]*4,430); c=drafted(TX0-o,TX1+o,TY0-o,1580,431-o,500,6+o,dr=.0)
    D=rz([(-45.4-o,1527.3-o),(-14.5+o,1527.3-o),(-14.5+o,1559.6+o),(-45.4-o,1559.6+o)],[14,3,3,14],397.5-o,440); return ROT*one(a+b+c+D)
TRI=tray(0); TR3=tray(W_); say('tray',TRI.is_valid,TR3.is_valid)
B_=one(V-WL-TRI); OPN=Solid.extrude(Face(rwire([(float(wx(-1,1974,470,3.2)),300),(float(wx(1,1974,470,3.2)),300),(float(wx(1,1974,470,3.2)),514.5),(float(wx(-1,1974,470,3.2)),514.5)],[0,0,20,20],lambda x,z:(x,1958.,z))),Vector(0,30,0))
I_=one(I-WL3-TR3)+OPN; S=one(B_-I_); say('shell with pockets',S.is_valid,round(S.volume/1e3),len(S.faces()))

# edges one touches: well 3 mm, tray 1.5 mm
def near(e,f,tol=.5): return all(f(p)<tol for p in(e@.15,e@.5,e@.85))
dz=DECK.z
S=soft(S,lambda e:e.length>4 and near(e,lambda p:abs(p.Z-dz(p.Y))) and e.center().X<-5 and TX0-3<e.center().X<TX1+3 and TY0-3<e.center().Y<TY1+3 and max(abs((e@0).X+42.4),abs((e@1).X+42.4))<36,1.5,'tray edge')
S=soft(S,lambda e:e.length>4 and near(e,lambda p:abs(p.X-float(wx(1,p.Y,p.Z))),.6) and near(e,lambda p:abs(p.Z-ZW(p.Y)),.6) and 1440<e.center().Y<1822,7,'well edge at the seat')
# ================= front walls: outer skin, and above the ridge a seat 7 mm deeper for the leather bolster
RG={1:Path([(1066.,660.9),(1166.9,461.6),(1441.,445.)],[88]),-1:Path([(1076.5,655.),(1168.8,463.5),(1441.,445.2)],[88])}
FR={1:[(884.3,float(low(1,884.3))),(884.3,524.5),(1066.,660.9)],-1:[(919.5,float(low(-1,919.5))),(919.5,525.),(1076.5,655.)]}
from console13_sizes import CUPS,SCF,SCR,ysh
# upper edge of the seat, its front edge and two flanges turned inward: bench-IMG_1013, driver's side; the passenger's side lies under its leather and is the same, moved as its screw pockets are
TPD=[(1111.,666.),(1113.2,656.5),(1122.5,638.5),(1131.6,615.),(1133.4,591.),(1180.,517.3),(1197.,509.5),(1210.,498.3),(1223.,491.9),(1441.,467.)]; TRD=[12.,12.,18.,14.,4.,6.,6.,12.]
TP={s:Path([(ysh(s,y) if y<1400 else y,z) for y,z in TPD],TRD) for s in(1,-1)}
FE={1:[(1071.,651.6),(1108.2,665.5)],-1:[(1081.3,645.9),(1119.2,665.5)]}
def flange_(s,pts,L):      # strip 2 mm thick along the edge, turned into the car's middle by L
    P=Path([(ysh(s,y),z) for y,z in pts],[12.]*(len(pts)-2)); Q=P.off(2.); return slab(s,7.5,7+L,[P,[tuple(P.P[-1]),tuple(Q.P[-1])],rev(Q),[tuple(Q.P[0]),tuple(P.P[0])]])
def slab(s,o0,o1,paths): return one(Solid.extrude(wall(s,o0,862,1500),Vector(-s*(o1-o0),0,0))&closed_x(paths,55*s,275*s))
def cutpath(P,y):      # path ends at y
    Q=[P.P[0],P.P[1],np.array([y,np.interp(y,[P.P[1][0],P.P[2][0]],[P.P[1][1],P.P[2][1]])])]; return Path(Q,P.R[1:-1])
def rev(P): return Path(P.P[::-1],P.R[1:-1][::-1])
def front(s):
    R=RG[s]; YE=1430.; Rc=cutpath(R,YE); ze=float(Rc.P[-1][1]); zl=float(low(s,YE)); F=FR[s]; q=(YE-60,float(low(s,YE-60)))
    e=(F[0][0],F[0][1]); m=(F[0][0]+9,float(low(s,F[0][0]+9)))
    L=slab(s,0,W_,[Path([m,e,tuple(F[1]),tuple(F[2])],[4,8]),Rc,[(YE,ze),(YE,zl)],lowcurve(s,m[0],YE)])
    Ri=R.off(-3); k=1/math.hypot(*(R.P[1]-R.P[0])); a=tuple(Ri.P[0]); 
    st=slab(s,0,10,[R,[tuple(R.P[-1]),tuple(Ri.P[-1])],rev(Ri),[a,tuple(R.P[0])]])
    T=TP[s]; Ro=R.off(-.5); r0,r1=Ro.P[0],Ro.P[1]; r2=r0+(r1-r0)*(FE[s][0][1]-r0[1])/(r1[1]-r0[1]); Ro=Path([tuple(r2)]+[tuple(q) for q in Ro.P[1:]],Ro.R[1:-1]); seat=slab(s,7,10,[Ro,[tuple(Ro.P[-1]),tuple(T.P[-1])],rev(T),[tuple(T.P[0]),FE[s][1]],[FE[s][1],tuple(r2)]])
    f=Solid.extrude(wall(s,-2,1380,1500),Vector(-s*9,0,0))&closed_x([[(1400.,float(np.interp(1400,[1166.9,1441],[461.6,445]))),(1441.,445.)],[(1441.,445.),(1441.,500.)],[(1441.,500.),(1400.,500.)],[(1400.,500.),(1400.,float(np.interp(1400,[1166.9,1441],[461.6,445])))]],55*s,275*s)
    end=slab(s,0,11,[[(1441.,444.),(1441.,470.)],[(1441.,470.),(1444.,470.)],[(1444.,470.),(1444.,444.)],[(1444.,444.),(1441.,444.)]])
    f1=flange_(s,[(1113.,691.6),(1110.8,678.),(1111.3,666.),(1113.5,656.3),(1122.6,638.3),(1129.,622.)],9. if s>0 else 5.4)
    A_,B_2=np.array(F[1]),np.array(F[2]); u=(B_2-A_)/np.linalg.norm(B_2-A_); n_=np.array([u[1],-u[0]]); tabs=[]      # two tabs on the front edge, turned inward (bench-IMG_1016, both sides)
    for a0,a1 in((.185,.389),(.802,.967)):
        p,q=A_+(B_2-A_)*a0,A_+(B_2-A_)*a1; p2,q2=p+n_*2.4,q+n_*2.4; p,q=p+n_*.15,q+n_*.15; tabs.append(slab(s,W_-.6,W_+8.,[[tuple(p),tuple(q)],[tuple(q),tuple(q2)],[tuple(q2),tuple(p2)],[tuple(p2),tuple(p)]]))
    return L,st,seat,one(f),end,f1,*tabs
P_={s:front(s) for s in(1,-1)}
for s in(1,-1): say('front',s,[round(q.volume/1e3,1) for q in P_[s]],[q.is_valid for q in P_[s]])
S=one(S-[P_[1][3],P_[-1][3]]); S=one(S+[q for s in(1,-1) for k,q in enumerate(P_[s]) if k!=3]); say('with front walls',S.is_valid,round(S.volume/1e3),len(S.faces()))

# ================= openings, screw seats, ribs, marks
CUT=[]; ADD=[]
def wpl(s,y,z,off=0.):       # plane on the wall: x toward the rear, z outward
    p=np.array([float(wx(s,y,z,off)),y,z]); a=np.array([float(wx(s,y+2,z,off))-float(wx(s,y-2,z,off)),4,0]); b=np.array([float(wx(s,y,z+2,off))-float(wx(s,y,z-2,off)),0,4]); n=np.cross(a,b); n/=np.linalg.norm(n); n*=np.sign(n[0]*s); return Plane(origin=tuple(p),x_dir=tuple(a/np.linalg.norm(a)),z_dir=tuple(n))
def wloc(pl,y,z):            # local coordinates of the wall point at (y,z)
    o=np.array([*pl.origin]); xd=np.array([*pl.x_dir]); n=np.array([*pl.z_dir]); yd=np.cross(n,xd); d=np.array([0,y-o[1],z-o[2]]); d[0]=-(d[1]*n[1]+d[2]*n[2])/n[0]; return float(d@xd),float(d@yd)
def wshape(s,c,pts,rad,d0,d1,off=0.):
    pl=wpl(s,*c,off); L=[wloc(pl,*p) for p in pts]; f=lambda u,v:tuple(pl.from_local_coords(Vector(u,v,d0))); return Solid.extrude(Face(rwire(L,rad,f)),Vector(*pl.z_dir)*(d1-d0))
def wcyl(s,y,z,r,d0,d1,off=0.): pl=wpl(s,y,z,off); return Plane(origin=pl.origin+pl.z_dir*d0,z_dir=pl.z_dir)*Cylinder(r,d1-d0,align=(Align.CENTER,Align.CENTER,Align.MIN))
for s in(1,-1):
    for y,z in SCF[s]: ADD.append(wcyl(s,y,z,9.8,-8.6,-1.5)); CUT+=[wcyl(s,y,z,7.25,-5.6,5),wcyl(s,y,z,2.6,-12,2)]
    y,z=SCR[s]; ob=lambda g,d0,d1,a=0.,b=14.:wshape(s,(y,z),[(y-8.5-g+a,z-8.5-g),(y+8.5+b+g,z-8.5-g),(y+8.5+b+g,z+8.5+g),(y-8.5-g+a,z+8.5+g)],8.5+g-.01,d0,d1)
    ADD+=[ob(2.6,-9.,-1.5)]; CUT+=[ob(0,-3.6,5),wcyl(s,y,z,8.5,-6.4,2),wcyl(s,y,z,3.,-14,2)]
OBD=[(1073.5,531),(1107.5,477),(1143,489),(1109,555.5)]; VQ=[(1073,452),(1045,498),(1073,515),(1101,469)]
def inset(Q,d): c=np.mean(Q,0); return [tuple(c+(np.array(q)-c)*(1-d/np.linalg.norm(np.array(q)-c))) for q in Q]
import obd13,chime13; CUT+=[obd13.opening(),chime13.opening(),obd13.seat()[1]]; OBDSEAT=obd13.seat()[0]
WIN=[(1098.8,622.3,7.,3.8,53.6,1.),(1117,602.9,6,6.5,0,[5.9,.8,.8,5.9]),(1312.5,468.,5.4,5.8,0,2.5)]
CUPP={}
for s in(1,-1):
    for k,(y,z,a,b,dp) in enumerate(CUPS[s]):
        CUPP[s,k]=(y,z); r=rect(y-a,y+a,z-b,z+b); g=rect(y-a-2.2,y+a+2.2,z-b-2.2,z+b+2.2)
        if k==0:      # the lower front pocket is open toward the edge of the wall
            f=lambda d,o:[(y-16.-d,478.6-d),(y+10.+d,478.6-d),(y+10.+d,497.5+o),(y-2.,508.+o),(y-16.-d,514.5+o)]; ADD.append(wshape(s,(y,z),f(2.2,0),[14.5,14.5,1.,2.,1.],-dp-2,-8.5)); CUT+=[wshape(s,(y,z),f(0,25),[12.4,12.4,0,0,0],-dp,-4.5),wcyl(s,y,z,2.6,-22,-5)]; continue
        ADD.append(wshape(s,(y,z),g,min(a,b)+2.,-dp-1.8,-8.5)); CUT+=[wshape(s,(y,z),r,min(a,b)-.05,-dp,-4.5),wcyl(s,y,z,2.6,-22,-5)]
    for y,z,a,b,w,r in WIN:
        y=ysh(s,y); c,q=math.cos(math.radians(w)),math.sin(math.radians(w)); CUT.append(wshape(s,(y,z),[(y+u*c-v*q,z+u*q+v*c) for u,v in((-a,-b),(a,-b),(a,b),(-a,b))],r,-14,-5))
# ---- handbrake slot with a turned-down lip, four clips and the seat of the boot frame's tongue
SL=[(13.9,1482.6),(61.3,1482.6),(69.3,1801.8),(13.9,1801.8)]; SR=[21.,22.,15.,15.]
def slot(o,z0,z1): return rz([(SL[0][0]-o,SL[0][1]-o),(SL[1][0]+o,SL[1][1]-o),(SL[2][0]+o,SL[2][1]+o),(SL[3][0]-o,SL[3][1]+o)],[r+o for r in SR],z0,z1)
CUT.append(slot(0,380,540)); ADD.append(one((slot(2.2,385,520)&above(FL.off(5.4),-20,149))-above(FL.off(2.),-21,150)-slot(0,384,521)))
for x,y,g in((13.9,1512.5,-1),(61.9+.75,1513.5,1),(13.9,1556,-1),(63.2,1555.5,1)):
    z=ZW(y)-W_; ADD.append(bx(x-g*3.4,x+g*3.,y-9,y+9,z-7,z+.5)-bx(x-g*1.7,x+g*1.3,y-5.5,y+5.5,z-9,z+2)); CUT.append(bx(x-g*1.7,x+g*1.3,y-5.5,y+5.5,z-9,z-1.))
zr=ZW(1806); ADD.append(bx(33,54,1800.5,1812,zr-9,zr-2.5)); CUT.append(bx(35,52,1799,1810,zr-7,zr-4.6))
# ---- hazard switch opening with its collar
hz=lambda g,z0,z1,r:rz(rect(-71.4-g,-13.8+g,1441.8-g,1468.6+g),r,z0,z1)
ADD+=[hz(2.2,457,474.,5.7)-hz(0,455,480,3.5),hz(.5,457,459,3.9)-hz(-2.4,456,460,1.5)]; CUT+=[hz(0,459,490,3.5),hz(-2.4,440,490,1.5)]
# ---- tray: seats and holes of the insert's two screws, windows, keyhole, strap opening, rear opening
R_=lambda x0,x1,y0,y1,z0,z1,r=.8:ROT*rz(rect(x0,x1,y0,y1),r,z0,z1)
hole=lambda x,y,r,z0,z1:cyl((x,y,z0),(0,0,1),r,z1-z0)
CUT+=[R_(-44.5,-30.8,1505.4,1521.8,416.1,440),R_(-45.,-31.2,1566.4,1583,416.1,440),hole(-39,1511,3.4,400,430),hole(-39,1577.6,3.4,400,430),R_(-44.6,-30.8,1499.4,1505.3,405,440),R_(-44.8,-30.9,1582.9,1596.4,405,440),hole(-26.3,1585,9.2,405,440)]
CUT+=[R_(-32.8,-14.8,1474.,1483.,405,436,1.),Solid.extrude(Face(rwire([(-32.8,429.),(-14.8,429.),(-15.4,457.),(-16.4,471.3),(-30.1,471.3)],[0,0,2.,5.,1.5],lambda x,z:(x,1470.8,z))),Vector(0,9.,0)),Solid.extrude(Face(rwire([(-65.7,449.5),(-57.6,449.5),(-57.6,471.5),(-65.7,471.5)],[2.,2.,2.,2.],lambda x,z:(x,1470.8,z))),Vector(0,9.,0)),hole(-27.9,1544.,5.4,380,420),R_(-49.4,-35.2,1603.4,1612.6,405,440),R_(-47.2,-37.,1622,1633.6,420.2,440,1.5),hole(-42.2,1626.8,3.2,405,435)]
CUT+=[R_(-47.6,-37.2,1633.4,1649,405,440),R_(-59.6,-26.4,1646.8,1678.8,405,440),R_(-66.,-22.6,1787.8,1823.8,405,440,1.5),hole(-42.8,1828.4,3.3,405,445)]
ADD+=[hole(-42.8,1828.4,5.6,412.5,419.5),hole(-27.9,1544.,9.5,391,395.5)]
# ---- screw behind the handbrake, crease line, rear opening
CUT+=[hole(43.7,1847.9,5.9,471.9,490),hole(43.7,1847.9,3.2,455,490)]; ADD.append(hole(43.7,1847.9,8.2,464,471.2)-hole(43.7,1847.9,3.2,460,480))
# clearance for the trim's posts and edges
CUT+=[bx(c[0]-d[0]/2-.3,c[0]+d[0]/2+.3,c[1]-d[1]/2-.3,c[1]+d[1]/2+.3,c[2]-d[2]/2-.3,c[2]+d[2]/2+.3) for c,d in(((66.2,1427,474.2),(11.4,1.8,3.4)),((82,1393,471.2),(3.2,14,3.2)),((69,1282,483),(2.2,15.6,4.8)),((-83,1393,472),(2.6,7.8,1.6)),((84,1393,472),(2.8,5,1)),((101,1187.5,491),(3.4,7,16.6)),((87,1243,483),(2.4,2.6,6)))]
RP=Plane(origin=(3.5,1905,497.8),x_dir=(1,0,0),z_dir=(0,-math.sin(A_),math.cos(A_)))
def rop(x0,x1,v0,v1,d0,d1,r): return Solid.extrude(Face(rwire(rect(x0,x1,v0,v1),r,lambda u,v:tuple(RP.from_local_coords(Vector(u,v,d0))))),Vector(*RP.z_dir)*(d1-d0))
CUT+=[rop(-46,46,-30.5,31.,-25,25,6),rop(-33,33,27,34.,-25,25,.8),rop(15,29,-33,-27,-25,25,1),rop(-25,-10,-33,-27,-25,25,1),rop(-50.5,50.5,-35,35.5,-.5,20,11.4)]
yr_=lambda x:1871.-(x-89.8)*2.7/170.6; yc_=1872.3; cz=dz(yc_); ca=[(-80.5,1852.,dz(1852.)),(-80.5,yc_-8.5,dz(yc_-8.5))]
L_=lambda x,y:Vector(x,y,dz(y)); cl,cr=yr_(-80.8),yr_(89.8)
cw=Wire([Edge.make_line(L_(-80.8,1850),L_(-80.8,cl-8.5)),Edge.make_spline([L_(-80.8,cl-8.5),L_(-78.3,cl-2.5),L_(-72.3,yr_(-72.3))]),Edge.make_line(L_(-72.3,yr_(-72.3)),L_(81.3,yr_(81.3))),Edge.make_spline([L_(81.3,yr_(81.3)),L_(87.3,cr-2.5),L_(89.8,cr-8.5)]),Edge.make_line(L_(89.8,cr-8.5),L_(89.8,1850))])
q=sweep(Plane(origin=cw@0,z_dir=cw%0)*Circle(.8),path=cw); ADD.append(one(q))
# ---- ribs between tray and walls, wall under the front edge of the deck with the notches for the trim's tabs
for y in(1523,1548,1580,1630,1668,1710,1750):
    ADD+=[bx(float(wx(-1,y,450,2.4)),tr(TX0,y)-1.2,y-.9,y+.9,436,463.),bx(tr(TX1,y)+1.,-.6,y-.9,y+.9,446,472.)]
fw=bx(-83,79,1426,1428.5,453,474.5)
for x in(64.8,-.35,-66.8): fw-=bx(x-6.4,x+6.4,1420,1436,463.5,472.6)      # where the trim's three tongues slip in
ADD+=[fw]+[bx(x-.9,x+.9,1428,1439 if x<0 else 1432.5,457,474) for x in(-76,-44,-12,14,38,54)]
# ---- shelves for the trim, with the screw hole in front of each window switch
def ledge(s):      # shelf under each long side of the trim: one flat strip parallel to the trim, one straight inner edge, gussets below; the driver's is twice as long (bench-IMG_1015 and 1016)
    from trim13 import CAR as CT
    p=[v for v in((CT*Location((k*70.5,79,-14.95))).position for k in(1,-1)) if v.X*s>0][0]; Z=lambda y:p.Z-2.5-.118*(y-p.Y); pg=lambda Q:closed_x([[Q[i],Q[(i+1)%len(Q)]] for i in range(len(Q))],-130,130)
    y0,x0,y1,x1=(1214.4,80.9,1357.2,62.2) if s>0 else (1293.5,66.4,1355.5,59.9); xi=lambda y:x0+(x1-x0)*(y-y0)/(y1-y0); e=1.5        # inner edge; the rear edge leans back a little toward the door
    w=Solid.extrude(wall(s,9.,1180,1420),Vector(-s*70,0,0)); pl=Solid.extrude(Face(Wire.make_polygon([Vector(s*x0,y0,430),Vector(s*x1,y1,430),Vector(s*112,y1+e*2,430),Vector(s*112,y0,430)],close=True)),Vector(0,0,90)); w=one(w&pl); t=2.5; h=3.2; ya,yb=1304.,1319.3
    Q=[(y0,Z(y0)),(ya,Z(ya)),(ya,Z(ya)+h),(yb,Z(yb)+h),(yb,Z(yb)),(1362,Z(1362)),(1362,Z(1362)+t),(yb+2,Z(yb+2)+t),(yb+2,Z(yb+2)+t+h),(ya-2,Z(ya-2)+t+h),(ya-2,Z(ya-2)+t),(y0,Z(y0)+t)] if s>0 else [(y0,Z(y0)),(1362,Z(1362)),(1362,Z(1362)+t),(y0,Z(y0)+t)]
    o=[w&pg(Q)]; d_=np.array([s*(112-x1),e*2,0]); d_/=np.linalg.norm(d_); o.append(w&Solid.extrude(Face(Wire.make_polygon([Vector(s*x1,y1-2,Z(y1)),Vector(*(np.array([s*x1,y1-2,Z(y1)])+d_*45)),Vector(*(np.array([s*x1,y1+.0,Z(y1)])+d_*45)),Vector(s*x1,y1,Z(y1))],close=True)),Vector(0,0,t+3.)))      # low wall along the rear edge
    for y in((1226.2,1257.6,1289.4,1341.) if s>0 else (1308.,1338.5)):        # gussets: nothing at the inner edge, 8.5 deep at the wall
        xo=float(wx(s,y,Z(y)-5,9.)); g=Solid.extrude(Face(Wire.make_polygon([Vector(s*xi(y),y-.9,Z(y)+.5),Vector(s*xi(y),y-.9,Z(y)-.25),Vector(s*abs(xo),y-.9,Z(y)-8.5),Vector(s*125,y-.9,Z(y)-8.5),Vector(s*125,y-.9,Z(y)+.5)],close=True)),Vector(0,1.8,0)); o.append(w&g)
    for x,y,r in(((87.3,1244.9,7.3),(75.5,1329.7,6.8)) if s>0 else ((-73.,1322.5,7.),)):      # fine ring left by an ejector pin
        q=Plane(origin=(x,y,Z(y)),z_dir=(0,.118,1)); o.append(one(q*Cylinder(r,.9)-q*Cylinder(r-.5,3)))
    L=[q for k in o for q in(k.solids() if hasattr(k,'solids') else [k])]; L.sort(key=lambda q:-q.volume); b=one(L[0]+L[1:]); b=one(b-hole(p.X,p.Y,2.3,p.Z-12,p.Z+12)); say('ledge',s,b.is_valid,round(b.volume/1e3,1),[round(v,1) for v in(p.X,p.Y,p.Z)]); return b
ADD+=[ledge(1),ledge(-1)]
# ---- marks on the underside of the tray, read from below
def mark(txt,x,y,z,h,font=None,ang=0):
    t=Text(txt,font_size=h,align=(Align.CENTER,Align.CENTER)); p=Plane(origin=(x,y,z),x_dir=(0,-1,0),z_dir=(0,0,-1)); p=Plane(origin=(x,y,z),x_dir=(math.sin(math.radians(ang))*-1,-math.cos(math.radians(ang)),0),z_dir=(0,0,-1)); return [q for q in extrude(p*t,.35).solids()]
def ringm(x,y,z,r,w=.5,h=.35): return one(hole(x,y,r,z-h,z+.2)-hole(x,y,r-w,z-1,z+1))
MK=[]; ZF=418.5
MK+=mark('24222',-44,1733,ZF,5)
MK+=[ringm(-58,1716,ZF,6),ringm(-58,1748,ZF,6),ringm(-58,1716,ZF,3),ringm(-58,1748,ZF,3)]+[one(bx(-62.5,-53.5,1694,1706,ZF-.35,ZF+.2)-bx(-62,-54,1694.5,1705.5,ZF-1,ZF+1))]+mark('>ABS<',-58,1700,ZF,2.6)
ADD+=MK+[OBDSEAT]
if __name__=='__main__':
    import sys
    S0=S; S=one(S+[q if isinstance(q,Solid) else one(q) for q in ADD]); say('adds',S.is_valid,round(S.volume/1e3)); S=one(S-CUT); say('cuts',S.is_valid,round(S.volume/1e3),len(S.faces()))
    export_step(S,'work/w/c13/out/shell.step'); export_stl(S,'work/w/c13/out/shell.stl',.05,.12); say('saved')
