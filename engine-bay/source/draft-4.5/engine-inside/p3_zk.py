"""Draft 4.1, the heater blower under the cowl cover: housing, cover, straps, fan wheels, motor, holder and the
resistor. Shapes follow the photos of a public repair write-up (link in the README). Size: fan wheels 127 mm across,
from the data sheet of a replacement blower; one camera fitted to the wheels' rims and the motor's edges gives the
lengths, a second one places the whole on this car's axes. Axis along X at Y 666, Z 756 (draft 4.2: 20 mm to the right and 6 mm rearward, after the photo camera was corrected at the clip holes and wiper pivots)."""
from p3_zi import *
A7='Heater blower';SB='photos of a public repair write-up, sized from the 127 mm fan wheels (data sheet of a replacement blower)'
YA,ZA,XO=666.,756.,-125.                            # axis; X of the outer rim of the right wheel
X=lambda q:XO+q
RL=(590.,703.);RR_=(742.,703.)                      # front and rear foot of the housing (Y,Z)
pt=lambda r,a:(YA+r*math.cos(math.radians(a)),ZA+r*math.sin(math.radians(a)))      # a from +Y (rear) toward +Z; 180 = front
def yz(x):return cq.Workplane(cq.Plane(origin=(x,0,0),xDir=(0,1,0),normal=(1,0,0)))
def tang(r,p,front):
    d=np.array(p)-(YA,ZA);D=float(np.hypot(*d));b=math.degrees(math.atan2(d[1],d[0]));q=math.degrees(math.acos(r/D));return (b-q)%360 if front else b+q
def hump(x0,x1,r,off=0.,zf=None):
    """section of the housing: round over the wheels, straight down to its front and rear foot"""
    f=(RL[0]-off*.0+(2.4-off)*0,RL[1]);F=(RL[0]+(-off),RL[1]);B=(RR_[0]+off,RR_[1]);a=tang(r,F,True);b=tang(r,B,False)
    return yz(x0).moveTo(*F).lineTo(*pt(r,a)).threePointArc(pt(r,(a+b)/2),pt(r,b)).lineTo(*B).close().extrude(x1-x0)
def ring(x0,x1,r1,r0):return cut(cyl((x0,YA,ZA),(1,0,0),x1-x0,r1),cyl((x0-1,YA,ZA),(1,0,0),x1-x0+2,r0))
def shell(x0,x1,r,t):return cut(hump(x0,x1,r),hump(x0-1,x1+1,r-t,-t).union(box(x0-1,x1+1,RL[0]+t,RR_[0]-t,690,RL[1]+.1)))
def sector(x0,x1,a0,a1,R=160):
    n=max(2,int(abs(a1-a0)/30)+1);return yz(x0).polyline([(YA,ZA)]+[pt(R,a) for a in np.linspace(a0,a1,n)]).close().extrude(x1-x0)
AT=100.                                            # the cover meets the housing's rear half here
def mouth(s):
    """air mouth at one end: rims, text band and the flared opening; s=1 car's right, -1 car's left"""
    e=(lambda q:q) if s>0 else (lambda q:199.-q);bx=lambda a,b:(X(min(e(a),e(b))),X(max(e(a),e(b))))
    w=shell(*bx(-1.6,-38),68.6,2.4);w=fuse(w,shell(*bx(-1.6,-4.2),73.4,6.),shell(*bx(-21,-23.6),72.2,5.),shell(*bx(-36,-38.),70.6,4.))
    x0,x1=bx(-38,-40.4);p=cut(hump(x0,x1,70.6),cyl((x0-5,YA,ZA),(1,0,0),12,54));d=1 if s>0 else -1
    b=rev((X(e(-38)),YA,ZA),(d,0,0),[(54,-2.4),(56.4,-2.4),(56.4,.4),(54.8,4.6),(51.4,8.4),(50.2,7.2),(52.6,4.),(54,.0)])
    return big(fuse(w,p,b))
@part('blower-housing','Blower housing with an air mouth at each end',A7,'#3a3d43','plastic','detailed',SB,note='The rear half behind the wheels is hidden in the photos and drawn plain.')
def _():
    m0,m1=mouth(1),mouth(-1);x0,x1=X(-3.),X(202.)
    r=cut(hump(x0,x1,76.),hump(x0-1,x1+1,73.6,-2.4).union(box(x0-1,x1+1,RL[0]+2.4,RR_[0]-2.4,690,RL[1]+.1)));r=big(r.intersect(sector(x0-1,x1+1,-60,AT)))
    a=[pt(64.6,AT),pt(76,AT),pt(76,AT-3),pt(67,AT-2.4),pt(67,AT-8),pt(64.6,AT-8)];rim=yz(x0).polyline(a).close().extrude(x1-x0)            # ledge the cover hooks under
    rib=[yz(X(q)-1.1).polyline([pt(65,AT),pt(76,AT),pt(76,AT-34),pt(68,AT-26),pt(65,AT-8)]).close().extrude(2.2) for q in(64,122,150,24)]
    y=RL[0];L=[(y-4.4,712.4),(y-4.4,699.8),(y+4.8,699.8),(y+4.8,709.4),(y+3.,709.4),(y+3.,703.4),(y-1.2,703.4),(y-1.2,709),(y-2.4,712.4)]
    fr=yz(X(-40.4)).polyline(L).close().extrude(279.8)                                                                                      # groove at the front that takes the cover's foot
    lug=[fil(yz(X(q)-6).polyline([(y-4.6,711),(y-9,709.6),(y-9,706.6),(y-4.2,702)]).close().extrude(12),1.2,'|X') for q in(28,166)]            # hooks for the lower straps
    bk=box(X(-40.4),X(239.4),RR_[0]-2.4,RR_[0]+4,699.8,705)
    w=big(fuse(m0,r,rim,*rib,fr,*lug,bk,m1));return big(cut(w,*[ring(X(q)-5,X(q)+5,80,70.4).intersect(sector(X(q)-6,X(q)+6,91.6,103)) for q in(28,166)]))
def rc(x):                                         # outer radius of the cover along the motor (x from the right wheel's rim)
    P=[(-1,71),(50,71),(54,70.2),(57,67.6),(60,62.4),(62.6,59),(66,57.6),(96,57.2),(112,58),(121,60.2),(129,64.2),(136,68.4),(142,70.4),(148,71),(200,71)]
    from scipy.interpolate import PchipInterpolator as PI
    return float(PI(*np.array(P,float).T)(x))
def cprof(r,off,n=26,R=71.):
    F=(RL[0]+.1-off,703.7);a=tang(r,F,True);A=np.r_[np.linspace(AT+.8,AT+13,12)[:-1],np.linspace(AT+13,a,n-11)];sm=lambda q:(lambda t:t*t*(3-2*t))(min(max((AT+11-q)/9,0),1));p=[pt(r+(R+off-r)*sm(q),q) for q in A];e=np.linspace(0,1,8)[1:];p+=[(p[n-1][0]+(F[0]-p[n-1][0])*t,p[n-1][1]+(F[1]-p[n-1][1])*t) for t in e];return p
@part('blower-cover','Cover over the blower, off for access to the resistor',A7,'#44474e','plastic','detailed',SB)
def _():
    xs=[-1,20,40,50,52,54,56,57.5,59,60.5,62,64,67,72,84,96,106,112,117,121,125,129,133,137,141,145,149,160,180,200];o=[];t=2.
    for x in xs:
        a=cprof(rc(x),0);b=cprof(rc(x)-t,-t,R=71.);o.append(cq.Wire.makePolygon([V(X(x),*p) for p in a+b[::-1]],close=True))
    w=cq.Workplane(obj=cq.Solid.makeLoft(o,True))
    rb=[ring(X(a),X(b),72.4,70.4).intersect(sector(X(a)-1,X(b)+1,AT+2,196)) for a,b in((-1,1.4),(197.6,200))]
    g=[ring(X(a),X(b),71.9,70.6).intersect(sector(X(a)-1,X(b)+1,AT+2,196)) for q in(28.,166.) for a,b in((q-6.2,q-5.),(q+5.,q+6.2))]     # low ribs that guide the straps
    return big(fuse(w,*rb,*g))
# ---- fan wheels
NB=32
def wheel(x0,s):
    """x0 = outer rim, s=1 blades run toward the car's left; rim, 32 straight vanes, web and hub"""
    R=63.5;f=lambda q:x0+s*q;bx=lambda a,b:(min(f(a),f(b)),max(f(a),f(b)));a,b=bx(0,5);w=ring(a,b,R,R-6.2)
    d=(s,0,0);hub=rev((f(0),YA,ZA),d,[(4.05,14),(9,14),(9.6,30),(12,36.4),(52.6,40.4),(58.6,40.4),(58.6,42.8),(52,42.8),(12,39.4),(4.05,38)])
    a,b=bx(4,47.7);v=[];n=7
    for k in range(NB):
        t0=360/NB*k;q=[]
        for i in range(n):
            u=i/(n-1);r=R-.15-12.5*u;q.append((r,t0-13*u-6*u*u))                                    # vane leans back toward the hub
        th=1.5;p=[pt(r,t) for r,t in q];p=np.array(p);g=np.gradient(p,axis=0);g/=np.linalg.norm(g,axis=1)[:,None];nn=np.c_[-g[:,1],g[:,0]];h=(th*np.linspace(1.0,.75,n)/2)[:,None];P=[tuple(z) for z in np.r_[p+nn*h,(p-nn*h)[::-1]]]
        v.append(yz(a).polyline(P).close().extrude(b-a))
    a,b=bx(38.,42.8);web=ring(a+1.2,b-1.2,R-3.4,44.);return big(fuse(w,hub,web,*v))
@part('blower-wheel-right','Blower fan wheel, right',A7,'#4a4d54','plastic','detailed',SB)
def _():return wheel(X(0),1)
@part('blower-wheel-left','Blower fan wheel, left',A7,'#b7c493','plastic','detailed',SB)
def _():return wheel(X(199),-1)
# ---- motor
@part('blower-motor','Blower motor with its shaft',A7,'#aeb4b8','zinc-plated steel','detailed',SB,note='The end inside the right wheel is hidden and drawn plain.')
def _():
    r=39.3;w=rev((X(0),YA,ZA),(1,0,0),[(0,58),(14,58),(16,60),(33,62),(r-1.6,64),(r,65.4),(r,116),(0,116)]);w=cut(w,ring(X(65.2),X(73),33.61,23.4));w=fuse(w,cyl((X(18),YA,ZA),(1,0,0),164,4.))
    wi=[]                                          # windows in the can's end, copper shows through
    for a in(150,215,330,40):wi.append(yz(X(63)).polyline([pt(33,a-9),pt(41,a-9),pt(41,a+9),pt(33,a+9)]).close().extrude(12.5))
    w=cut(w,*wi);w=fuse(w,ring(X(64.6),X(116),37.4,33.6))
    pl=yz(X(113.4)).polyline([pt(q,a) for a,q in ((100,41.5),(120,43.5),(135,43.5),(150,42),(166,45.4),(173,49),(182,49),(186,42),(215,42),(260,42),(300,42),(340,42),(20,42),(60,42))]).close().extrude(2.6)
    dm=[rev((X(q),*pt(39.0,a)),(0,math.cos(math.radians(a)),math.sin(math.radians(a))),[(0,-1),(4.6,-1),(4.6,1.3),(2.6,1.3),(2.6,.3),(0,.3)]) for q,a in((81,140),(81,250))]
    return big(fuse(w,pl,*dm))
@part('blower-motor-winding','Copper winding that shows in the motor',A7,'#b8733a','copper','approximate',SB)
def _():return ring(X(66.2),X(72),33.2,24)
@part('blower-motor-sleeve','Rubber sleeve on the motor',A7,'#3d4147','rubber','detailed',SB)
def _():
    w=ring(X(84.6),X(113.2),42.2,39.4);k=yz(X(80)).polyline([pt(36,205),pt(46,205),pt(46,222),pt(36,222)]).close().extrude(5.4)
    t=yz(X(86)).polyline([pt(41.4,172),pt(43.6,172),pt(46.2,184.6),pt(44.2,185),pt(41.4,182)]).close().extrude(13);return big(fuse(w,t))
@part('blower-motor-brush-end','Brush holder on the motor',A7,'#3a3937','plastic','detailed',SB)
def _():
    w=rev((X(0),YA,ZA),(1,0,0),[(4.6,116.2),(36,116.2),(36.4,118),(36.4,139),(34,143.6),(29.4,146.4),(16,147.4),(12,147.4),(12,151),(4.6,151)])
    c=[]
    for a in(172,352):
        d=(math.cos(math.radians(a)),math.sin(math.radians(a)));p=pt(30,a);q=cq.Workplane(cq.Plane(origin=(X(127),*p),xDir=(1,0,0),normal=(0,*d))).rect(13,17).extrude(9);c.append(q)
        w=fuse(w,cq.Workplane(cq.Plane(origin=(X(133.5),*pt(28,a)),xDir=(1,0,0),normal=(0,*d))).rect(5,19).extrude(12))
    w=cut(w,*c)
    r=[yz(X(118.6)).polyline([pt(35,a-1.6),pt(38.2,a-1.6),pt(38.2,a+1.6),pt(35,a+1.6)]).close().extrude(20) for a in(110,130,215,235,290,60)];return big(fuse(w,*r))
def spring(p,d,R,wr,L,n,x=None,m=14):
    """round-wire coil from p along d"""
    d=unit(d);x=np.array(x,float) if x is not None else (np.array((0,0,1.)) if abs(d[2])<.9 else np.array((1.,0,0)));x=unit(x-d*(x@d));y=np.cross(d,x);p=np.array(p,float)
    N=int(n*m)+1;t=np.linspace(0,2*np.pi*n,N);Q=p+np.outer(np.cos(t),x)*R+np.outer(np.sin(t),y)*R+np.outer(np.linspace(0,L,N),d);return Q
def sweepmesh(name,Qs,wr,k=8):
    """closed tubes along wire paths: mesh for the print file, matching sweep for the STEP"""
    import trimesh,manifold3d as M;ms=[]
    for Q in Qs:
        T=np.gradient(Q,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];u=np.cross(T[0],(.3,.5,.8));u/=np.linalg.norm(u);V_=[];n=len(Q)
        for i in range(n):
            u=u-T[i]*(u@T[i]);u/=np.linalg.norm(u);v=np.cross(T[i],u);a=np.arange(k)*2*np.pi/k;V_.append(Q[i]+wr*(np.outer(np.cos(a),u)+np.outer(np.sin(a),v)))
        V_=np.concatenate(V_+[Q[:1],Q[-1:]]);F=[]
        for i in range(n-1):
            for j in range(k):a,b,c,d=i*k+j,i*k+(j+1)%k,(i+1)*k+j,(i+1)*k+(j+1)%k;F+=[(a,b,d),(a,d,c)]
        F+=[(n*k,(j+1)%k,j) for j in range(k)]+[(n*k+1,(n-1)*k+j,(n-1)*k+(j+1)%k) for j in range(k)];ms.append((V_,F))
    U=M.Manifold()
    for v,f in ms:
        q=M.Manifold(M.Mesh(np.asarray(v,'f4'),np.asarray(f,'u4')))
        if q.volume()<0:q=M.Manifold(M.Mesh(np.asarray(v,'f4'),np.asarray(f,'u4')[:,::-1]))
        U+=q
    return U
@part('blower-brush-spring','Spring and lead at the motor brush',A7,'#a9764a','copper','approximate',SB)
def _():
    c=pt(33.4,172);return big(tube([(X(121),c[0]-1,c[1]-5),(X(124),c[0]-3.4,c[1]-5.6),(X(127),c[0]-1.4,c[1]-4.4),(X(130),c[0]-3.6,c[1]-2),(X(131),c[0]-2,c[1]+3)],1.1))
@part('blower-motor-plug','Plug on the motor',A7,'#8f8a80','plastic','detailed',SB)
def _():
    a=146;d=np.array((0,math.cos(math.radians(a)),math.sin(math.radians(a))));t=np.cross(d,(1,0,0));f=VF((X(137),*pt(36.6,a)),d,(1,0,0))
    w=f.poly([(-5,-9),(5,-9),(5,9),(-5,9)],0,7.4,1.2);return big(cut(w,f.poly([(-3.4,2),(-.6,2),(-.6,7.6),(-3.4,7.6)],3,9),f.poly([(.6,2),(3.4,2),(3.4,7.6),(.6,7.6)],3,9)))
WB=[(X(104),*pt(44.4,128)),(X(98.5),*pt(45.8,138)),(X(96.8),*pt(45.4,150)),(X(97.4),*pt(45,164)),(X(100),*pt(45.4,176)),(X(106),*pt(51.4,184)),(X(109.6),*pt(57.4,190)),(X(110.4),*pt(59.2,196))]
WN=[(X(137),*pt(44.2,142)),(X(131),*pt(48.6,137)),(X(121),*pt(49.6,140)),(X(110),*pt(48,147)),(X(103.4),*pt(46.6,156)),(X(100.6),*pt(46.4,164)),(X(103.4),*pt(46.6,176)),(X(109.6),*pt(51.8,183.4)),(X(113.6),*pt(57.6,189.6)),(X(114.4),*pt(59.4,195.6))]
@part('blower-wire-blue','Blue wire from the motor to the resistor',A7,'#2f6fd6','plastic','detailed',SB)
def _():return big(tube(WB,1.7))
@part('blower-wire-brown','Brown wire from the motor to the resistor',A7,'#7a5644','plastic','detailed',SB)
def _():return big(tube(WN,1.7))
@part('blower-wire-tape','Cloth tape around the two wires',A7,'#4a433c','cloth tape','detailed',SB)
def _():
    c=lambda a,b:[tuple((np.array(p)+np.array(q))/2) for p,q in zip(a,b)]
    a=vtube([(X(98.6),*pt(46.2,157)),(X(98.8),*pt(46.2,164)),(X(101),*pt(46.6,173))],[4.3,4.8,4.3]);b=vtube([(X(107),*pt(51.2,183)),(X(110.6),*pt(56.6,188.4)),(X(112.2),*pt(58.8,193))],[3.9,4.4,4.0]);o=[]
    for q in(a,b):o.append(big(cut(q,tube(WB,1.72),tube(WN,1.72))))
    return compound(o)
@part('blower-wire-tie','Tie that holds the wires to the motor',A7,'#d9d4b4','nylon','detailed',SB)
def _():
    w=ring(X(97.6),X(100.4),43.8,42.4).intersect(sector(X(97),X(101),176,190));o=np.array(pt(43.4,177));f=VF((X(90),*pt(43.2,182)),(0,math.cos(math.radians(182)),math.sin(math.radians(182))),(1,0,0))
    b=f.poly([(-5,-2.8),(1,-2.8),(1,2.8),(-5,2.8)],0,4.6,.8);b=cut(b,f.poly([(-3.4,-1.4),(-.8,-1.4),(-.8,1.4),(-3.4,1.4)],-1,6));s=f.poly([(.6,-1.5),(16,-1.5),(16,1.5),(.6,1.5)],.6,1.9);return big(fuse(b,s))

# ---- holder of the motor
@part('blower-motor-holder','Holder of the motor, with the slot for the resistor',A7,'#36393f','plastic','approximate',SB,note='The front beam and its bracket show in the photos; the part under the motor is hidden.')
def _():
    XA,XB=X(54),X(133);w=yz(X(50.6)).polyline([pt(43.6,185.6),pt(49.6,186.4),pt(54,191),pt(53.6,194.4),pt(48,192.4),pt(43.6,192)]).close().extrude(X(133)-X(50.6))
    w=cut(w,ring(X(50),X(64),63.6,44.4+3.4).intersect(sector(X(50),X(58),150,186)))
    b=yz(X(119)).polyline([pt(45,185.6),pt(56,187),pt(57,197),pt(48.,200)]).close().extrude(14);b=cut(b,yz(X(118)).polyline([pt(48.4,188.8),pt(54,189.4),pt(54.6,195.4),pt(49.6,197)]).close().extrude(11.4))
    arc=[ring(x0,x1,47.6,43.6).intersect(sector(x0-1,x1+1,180,356)) for x0,x1 in((X(50.8),X(53.6)),(X(118.6),X(122.4)))]
    sad=ring(X(50.8),X(122.4),46.,43.2).intersect(sector(X(50),X(123),284,356))
    arm=[yz(x0).polyline([pt(44,350),pt(46,338),pt(74.8,344),pt(74.8,350)]).close().extrude(6) for x0 in(X(56),X(112))]
    w=fuse(w,b,*arc,sad,*arm);w=cut(w,ring(X(50),X(64.2),66,58.4));return big(w)
# ---- resistor
RX=-45.2;RW=49.5;P0=np.array((603.,738.));QP=np.array((-.927,.375));PL=24.;C0=P0-QP*PL;PD=np.array((.75,-.661))
CF=VF((RX,*C0),(0,-.661,-.75),(1,0,0));PF=VF((RX,*C0),(0,-.375,-.927),(1,0,0))          # coil side of the plate: y runs up to the panel; coil side of the panel: y runs to its front edge
BL='#1f7fd4';S9=SB+'; the new unit in them is the one this car got'
HX=[(-17.6,-9.),(-17.6,-18.4),(-17.6,-27.8)]
@part('blower-resistor','Blower resistor: plastic body (64116912633)',A7,BL,'plastic','detailed',S9)
def _():
    w=RW/2;pl=CF.poly([(-w,-39),(w,-39),(w,.6),(-w,.6)],-2.2,0,.8);pn=PF.poly([(-w,-.6),(w,-.6),(w,19.6),(-w,19.6)],-2.2,0,.4);tg=PF.poly([(-w+3,15),(w-3,15),(w-3,PL),(-w+3,PL)],-4.6,-1.8,.5)
    st=PF.poly([(-w+3,20),(w-3,20),(w-3,21.4),(-w+3,21.4)],-5.6,-4.4);rb=[PF.poly([(s*16.4-1,1),(s*16.4+1,1),(s*16.4+1,16),(s*16.4-1,16)],-4.6,-2) for s in(-1,1)]
    bar=CF.poly([(-w+3.6,-2.2),(w-6.2,-2.2),(w-6.2,.8),(-w+3.6,.8)],-5.8,-2)
    g=[]
    for s in(-1,1):                                # side guards: open frames, a little wider at the top
        x=s*(w-1.1);f=VF(CF.P(x,-19.6,0),CF.u*s,CF.v*1.);sg=1 if f.v@CF.n>0 else -1
        o=[(-19,-2*sg),(19,-2*sg),(19,17*sg),(12.4,25*sg),(-12.4,25*sg),(-19,17*sg)][::sg];i=[(-12.6,.0*sg),(12.6,.0*sg),(12.6,15.6*sg),(8.8,20.4*sg),(-8.8,20.4*sg),(-12.6,15.6*sg)][::sg]
        q=cut(f.poly(o,-1.1,1.1,1.2),f.poly(i,-3,3,1.2));g.append(q);g.append(cut(f.poly([(-19,14*sg),(-12.4,22.4*sg),(12.4,22.4*sg),(19,14*sg),(19,17*sg),(12.4,25*sg),(-12.4,25*sg),(-19,17*sg)][::sg],-5.2,1.1,.8),f.poly([(-17,9*sg),(-10.8,22.6*sg),(10.8,22.6*sg),(17,9*sg)][::sg],-9,-1.1)))
    r=fuse(pl,pn,tg,st,bar,*rb,*g);c=[]
    for x,y in HX:
        for s in(-1,1):c.append(CF.wp(-3).center(s*abs(x),y).polygon(6,6.6).extrude(4))
    for x in(17.6,-4,-13.2):c.append(CF.cyl(x-2,-3.8-1.6,-.9,1,4.7))
    for x in(17.6,-4,-13.2):c.append(CF.cyl(x-2,-5.4,-4,1,1.9))
    c.append(CF.cyl(6.6,-5.4,-4,1,1.9));c.append(CF.cyl(-8,-23,-4,1,1.9));return big(cut(r,*c))
COIL=[(-9.,10.4,3.35,.5,24),(-18.4,12.4,3.35,.5,14),(-27.8,14.4,3.4,.62,25)]            # y on the plate, height, radius, wire radius, turns
@part('blower-resistor-coils','Blower resistor: three wire coils',A7,'#c3c8cc','steel','detailed',S9,note='Three pieces in one file.')
def _():
    Q=[]
    for y,h,R_,wr,n in COIL:
        a,L=(-16.6,33.2);q=spring(CF.P(a,y,h),CF.u,R_,wr,L,n,x=-CF.n);e0=np.array([CF.P(a-2.2,y,h-R_)]);e1=np.array([CF.P(a+L+2.2,y,h-R_)]);Q.append(np.r_[e0,q,e1])
    
    import trimesh,manifold3d as M;U=M.Manifold();sol=[]
    for q,(y,h,R_,wr,n) in zip(Q,COIL):
        U+=sweepmesh('',[q],wr*1.085,7);w=cq.Workplane(cq.Plane(origin=tuple(q[1]),xDir=tuple(CF.v),normal=tuple(unit(q[2]-q[1])))).circle(wr)
        hx=cq.Wire.makeHelix(33.2/n,33.2,R_,cq.Vector(*CF.P(-16.6,y,h)),cq.Vector(*CF.u));p=hx.startPoint();t=hx.tangentAt(0);s=cq.Workplane(cq.Plane(origin=p.toTuple(),normal=t.toTuple())).circle(wr).sweep(cq.Workplane(obj=hx),isFrenet=True);sol.append(s)
    g=U.to_mesh();m=trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts);hlp.MESH['blower-resistor-coils']=m;return compound(sol)
@part('blower-resistor-contacts','Blower resistor: contact springs, plates and posts',A7,'#d6dadd','plated steel','detailed',S9,note='Four spring contacts face the motor holder; ten pieces in one file.')
def _():
    o=[]
    for i,x in enumerate((16.6,5.3,-6.,-17.)):     # springs bent out from under the bar
        f=VF(CF.P(x,0,-2.2),CF.u,-CF.n);sg=1 if f.v@(-CF.v)>0 else -1;q=lambda a,b:(a,b*sg)
        L=[q(0,2.6),q(0,16),q(.7,16),q(.7,3.4),q(2.1,3.),q(2.7,6.4),q(1.5,14.8),q(2.2,15.2),q(3.4,6.2),q(2.6,2.2),q(.6,2.2)][::sg]
        a=f.poly(L,-3,3);o.append(a)
    pl=lambda p:CF.poly(p,-2.95,-2.3,.3)
    A=[o[0]];B=[o[1],o[2]];w0=fuse(o[1],o[2],CF.poly([(-7.4,-14),(6.6,-14),(8.4,-14),(8.4,-32),(1.,-32),(1.,-22.6),(-4,-22.6),(-7.4,-19)][::1],-2.95,-2.2,.3))
    w1=fuse(o[3],CF.poly([(-21,-14),(-13.4,-14),(-13.4,-22),(-21,-22)][::1],-2.95,-2.2,.3));w2=CF.poly([(-22,-24.4),(-9,-24.4),(-9,-31.4),(-22,-31.4)],-2.95,-2.25,.3)
    ps=[]
    for s in(-1,1):
        for y,h,R_,wr,n in COIL:ps.append(CF.poly([(s*18.5-.4,y-2.2),(s*18.5+.4,y-2.2),(s*18.5+.4,y+2.2),(s*18.5-.4,y+2.2)],-2.3,h+.8))
    return compound([o[0],w0,w1,w2]+ps)
@part('blower-resistor-fuse','Blower resistor: heat fuse with its rivets',A7,'#b98a4a','brass and copper','detailed',S9)
def _():
    a=np.array((6.6,-5.4));b=np.array((-8.,-23.));d=(b-a)/np.hypot(*(b-a));n=np.array((-d[1],d[0]));p=lambda s,t:tuple(a+d*s+n*t);L=float(np.hypot(*(b-a)))
    st=CF.poly([p(-3.4,-1.6),p(-1.6,-2.7),p(L+3,-2.7),p(L+3,2.7),p(-1.6,2.7),p(-3.4,1.6)],.05,.75);bl=CF.poly([p(6.4,-3.2),p(L-6,-3.2),p(L-6,3.2),p(6.4,3.2)],.7,2.6,.4);up=CF.poly([p(5,-2.),p(L+1.6,-2.),p(L+1.6,2.),p(5,2.)],2.5,3.2)
    rv=[rev(CF.P(*q,0),CF.n,[(0,-3.4),(1.85,-3.4),(1.85,.7),(2.9,.7),(2.7,1.7),(1.7,2.1),(0,2.1)]) for q in(a,)]+[rev(CF.P(*b,0),CF.n,[(0,-3.4),(1.85,-3.4),(1.85,3.1),(2.7,3.1),(2.4,4.1),(0,4.3)])];return big(fuse(st,bl,up,*rv))
@part('blower-resistor-rivets','Blower resistor: three brass eyelets',A7,'#d8b45a','brass','detailed',S9,note='Three pieces in one file.')
def _():return compound([rev(CF.P(x-2,-5.4,0),CF.n,[(1.0,-3.6),(1.8,-3.6),(1.8,-.88),(3.1,-.88),(2.9,-.1),(1.5,.1),(1.0,-.4)]) for x in(17.6,-4,-13.2)])
# ---- straps over the cover
AFT=None
def skirt():
    F=(RL[0]+.1,703.7);a=tang(71.,F,True);T_=np.array(pt(71.,a));d=np.array(F)-T_;L=float(np.hypot(*d));d/=L;return a,T_,d,L
SA,ST,SD,SLN=skirt()
def sframe(x):return VF((x,*ST),(1,0,0),(0,*SD))    # x runs down the cover's front, y outward
def strap_up(x):
    f=sframe(x);sg=1 if f.v@V3(0,-1,0)>0 else -1;q=lambda s,h:(s,h*sg);w=8.
    a=ring(x-w/2,x+w/2,72.4,71.15).intersect(sector(x-w,x+w,98,SA+.01));hk=yz(x-w/2).polyline([pt(71.15,98),pt(72.4,98),pt(74.6,95),pt(78,95),pt(78,93.6),pt(74,93.6),pt(71.15,96.6)]).close().extrude(w)
    s=f.poly([q(-.05,.15),q(.0,.15),q(5,1.55),q(34,1.55),q(34,3.5),q(3.4,3.5),q(-.05,1.4)][::sg],-w/2,w/2)
    n=f.v*sg;c=lambda s_,h:np.array((x,*ST))+f.u*s_+n*h;tab=cyl(c(27,1.55),n,1.95,7.6);thk=f.poly([q(3,1.55),q(28,1.55),q(28,3.5),q(3,3.5)][::sg],-4.6,4.6)
    s=fuse(a,hk,cut(s,box(x-9,x+9,500,800,600,900).intersect(f.poly([q(27,-9),q(60,-9),q(60,9),q(27,9)][::sg],-9,9))),thk,tab)
    g=VF(c(0,0),n,f.u);sl=cq.Workplane(cq.Plane(origin=tuple(c(10,-2)),xDir=tuple(f.u),normal=tuple(n))).slot2D(7.2,3.8).extrude(9);ho=[cyl(c(27,-2),n,9,1.9)]
    d=(0,math.cos(math.radians(SA-9)),math.sin(math.radians(SA-9)));ho.append(cyl((x,*pt(66,SA-9)),d,12,1.8));s=cut(s,sl,*ho)
    L=[(x-3.4,*pt(71.9,SA-24)),(x-6.4,*pt(72.2,SA-18)),(x-6.6,*pt(72.3,SA-9)),(x-8.8,*pt(72.8,SA-1)),tuple(c(6,1.8)-V3(8.6,0,0)),tuple(c(9.6,2.6)-V3(4,0,0))];return big(fuse(s,tube(L,.7)))
def strap_low(x):
    f=sframe(x);sg=1 if f.v@V3(0,-1,0)>0 else -1;q=lambda s,h:(s,h*sg);n=f.v*sg;c=lambda s_,h:np.array((x,*ST))+f.u*s_+n*h;w=3.8;E_=SLN-9.2
    s=f.poly([q(5.4,.2),q(SLN-14,.2),q(E_,3.6),q(SLN-3.4,8.6),q(SLN+1.6,10),q(SLN+3.4,7.),q(SLN+4.4,7.6),q(SLN+2.6,11.4),q(SLN-4.4,9.8),q(E_-.8,4.8),q(SLN-14.6,1.4),q(5.4,1.4)][::sg],-w,w)
    pins=[rev(c(27,1.2),n,[(0,0),(1.6,0),(1.6,2.7),(2.2,3.1),(1.4,4.2),(0,4.2)]),rev(c(10,1.2),n,[(0,0),(1.6,0),(1.6,2.7),(1.75,3.1),(1.2,4.),(0,4.)])];return big(fuse(s,*pins))
NY='#dfe0bb'
for nm,sd,x in(('right','right',X(28.)),('left','left',X(166.))):
    part(f'blower-strap-{nm}',f'Nylon strap over the blower cover, {sd}: upper piece with the pull tab',A7,NY,'nylon','detailed',SB)(lambda x=x:strap_up(x))
    part(f'blower-strap-{nm}-lower',f'Nylon strap over the blower cover, {sd}: lower piece with two pins',A7,NY,'nylon','detailed',SB)(lambda x=x:strap_low(x))
