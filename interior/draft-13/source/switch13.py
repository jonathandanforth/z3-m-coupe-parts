"""Cigarette lighter socket and the five switches of the button row, draft 13. Places: the trim's button panel (trim13.PF); w points out of the face.
Measured: lighter from bench-IMG_1015/1016 and IMG_0989; switch bodies from IMG_0990, 0993, 0996 (camera solved from the cap plate, 22.1 x 41.3 mm, which the shifter trim thread measured). Insides are not seen."""
from ccad import *
from trim13 import solids,PF,U5,VB,LI,CAR
from surfmesh import fmesh
UP=(Align.CENTER,Align.CENTER,Align.MIN); LT=CAR*PF.location
cy=lambda r,z0,z1,x=0,y=0:Pos(x,y,z0)*Cylinder(r,z1-z0,align=UP)
def rr(l,w,r,z0,z1,x=0,y=0): return Pos(x,y,z0)*extrude(RectangleRounded(l,w,r),z1-z0)
bb=lambda x0,x1,y0,y1,z0,z1:bx(x0,x1,y0,y1,z0,z1)
def rev(P): return one(revolve(Face(Wire.make_polygon([Vector(x,0,z) for x,z in P],close=True)),Axis.Z))
LL=LT*Pos(*LI,0)
# ---------------- lighter socket: empty, as in the owner's car (no plug-in element there)
def lighter():
    P={}
    s=rev([(10.45,.3),(11.,1.1),(12.2,1.5),(13.3,1.1),(13.95,.05),(13.95,-.35),(11.35,-.35),(11.35,-34.8),(10.45,-34.8)]); s=fil(s,[e for e in s.edges() if .9<e.center().Z<1.6 or abs(e.center().Z-.3)<.01],.35)
    for a,z in((-90,-24.),(90,-24.),(0,-20.),(180,-20.)):      # stamped tongues that catch the frames of the light ring
        t=Rot(0,0,a); s=one(s-[t*Pos(11,y,z+2.2)*Box(4,.6,5.) for y in(-2.1,2.1)]-t*Pos(11,0,z+4.7)*Box(4,4.8,.6)); s=one(s+t*Pos(11.5,0,z+3.6)*Box(.9,3.4,1.2))
    P['lighter_socket']=[s]
    # black insulator at the back: a cross with two walls that guide the plug, and a ring that is pressed into the tube
    i=cy(10.4,-36.,-33.)-cy(8.6,-40,-30); i=one(i+(bb(-2.8,2.8,-10.2,10.2,-37.4,-33.)+bb(-10.2,10.2,-3.7,3.7,-37.4,-33.)&cy(10.4,-50,0))); i=one(i+(bb(-10.2,-1.,-9.,-2.,-36.6,-34.4)&cy(10.4,-50,0)))
    i=one(i+[one(bb(-5.6,-4.2,4.4,8.2,-49.,-34.)&cy(10.4,-60,0)),one(bb(3.4,4.8,4.4,8.2,-49.,-34.)&cy(10.4,-60,0)),bb(-5.6,4.8,7.,8.2,-46.,-34.)]); i=one(i-cy(1.1,-40,-30,-.8,-6.5)-cy(1.6,-40,-30,-.9,.3)); P['lighter_insulator']=[i]
    # contacts: brass plate with rivet and blade (plus), steel blade (ground)
    g=one(bb(-4.9,3.,-3.6,3.9,-38.,-37.4)+bb(-4.9,-4.1,-3.,3.3,-52.,-37.6)); g=fil(g,[e for e in g.edges().filter_by(Axis.X) if e.center().Z<-51.9],2.2); g=one(g-Pos(-4.5,.2,-48.5)*Rot(0,90,0)*Cylinder(.9,4)+cy(1.5,-39.,-31.,-.9,.3)); g=fil(g,[e for e in g.edges() if abs(e.center().Z+39.)<.05],.6)
    m=bb(6.5,7.3,-3.,3.3,-53.,-33.5)+bb(6.5,10.6,-3.,3.3,-34.1,-33.3); m=one(m); m=fil(m,[e for e in m.edges().filter_by(Axis.X) if e.center().Z<-52.9],2.2); m=one(m-Pos(6.9,.2,-49.5)*Rot(0,90,0)*Cylinder(.9,4))
    P['lighter_contact_plus']=[g]; P['lighter_contact_ground']=[m]; P['lighter_insulator']=[one(i-bb(6.45,7.35,-3.1,3.4,-54.,-33.)-bb(6.4,10.7,-3.1,3.4,-34.15,-33.))]
    # inside: bronze cross whose two bent side arms hold the heating element, upper arm slotted in three
    k=bb(-2.9,2.9,-8.6,8.6,-32.9,-32.5)+cy(4.2,-32.9,-32.5)
    for s_ in(-1,1):
        k+=bb(*sorted((s_*3.,s_*7.)),-3.,3.,-32.9,-32.5); k+=Pos(0,0,0)*Solid.extrude(Face(Wire.combine([Edge.make_line(Vector(s_*7.,-3,-32.9),Vector(s_*7.,-3,-32.5)),Edge.make_three_point_arc(Vector(s_*7.,-3,-32.5),Vector(s_*8.3,-3,-31.6),Vector(s_*8.4,-3,-30.)),Edge.make_line(Vector(s_*8.4,-3,-30.),Vector(s_*6.9,-3,-25.)),Edge.make_line(Vector(s_*6.9,-3,-25.),Vector(s_*7.9,-3,-22.5)),Edge.make_line(Vector(s_*7.9,-3,-22.5),Vector(s_*8.3,-3,-22.6)),Edge.make_line(Vector(s_*8.3,-3,-22.6),Vector(s_*7.35,-3,-25.)),Edge.make_line(Vector(s_*7.35,-3,-25.),Vector(s_*8.8,-3,-29.9)),Edge.make_three_point_arc(Vector(s_*8.8,-3,-29.9),Vector(s_*8.7,-3,-31.9),Vector(s_*7.,-3,-32.9))],tol=1e-3)[0]),Vector(0,6,0))
    k=one(k); k=one(k-cy(1.52,-35,-30,-.9,.3)-[bb(x-.25,x+.25,5.4,9,-34,-31) for x in(-1.4,0,1.4)]-cy(.9,-34,-31,0,-6.3)); P['lighter_spring']=[k]
    # clear-grey light ring: sits in the trim's collar, lit by the lamp in the tube beside it; frames stand up along the socket
    r=one(rev([(11.7,-.9),(13.35,-.9),(13.35,-13.25),(14.9,-13.25),(15.3,-13.3),(15.3,-14.2),(11.7,-14.2)])); 
    for a,z,w in((-90,-24.,9.),(90,-24.,9.),(0,-20.,7.),(180,-20.,7.)):
        t=Rot(0,0,a); z1=z+2.; fr=(cy(13.,z1,-13.5)-cy(11.7,z1-1,0))&t*bb(5,16,-w/2,w/2,z1,0); fr=one(fr)-t*bb(5,20,-w/2+2.1,w/2-2.1,z1+1.6,-12.4); r=one(r+fr); r=one(r+[t*bb(12.9,15.6,*sorted((q*w/2,q*(w/2-2.1))),-14.9,-13.4) for q in(-1,1)]) if a in(-90,90) else r
    P['lighter_light_ring']=[r]; return {k:[LL*q for q in v] for k,v in P.items()}
LC={'lighter_socket':'#c9c6bd','lighter_insulator':'#1b1b1d','lighter_contact_plus':'#c9a645','lighter_contact_ground':'#c4c6c8','lighter_spring':'#b98b4a','lighter_light_ring':'#c6cbc3cc'}
# ---------------- switches
at=lambda u:LT*Pos(u,VB,.05)
def plate(): p=rr(22.1,41.3,1.3,-2.45,0); return fil(p,p.faces().sort_by(Axis.Z)[-1].edges(),.35)
def dome(r,h,e=0.):       # press pad: cylinder with a shallow spherical top and a round edge
    R_=(r*r+h*h)/(2*h)*1.; return one((Pos(0,0,h+e-R_)*Sphere(R_))&cy(r+e,-1.,h+e+1))
def button(r,h,R_,rc,e=0.,z0=-.8):      # round button: straight side, edge arc, spherical top, all tangent
    c=h-R_; r+=e; R_+=e; rc+=e; a=r-rc; zc=c+math.sqrt((R_-rc)**2-a*a); u=np.array([a,zc-c])/(R_-rc); t=math.atan2(u[1],u[0]); V=lambda x,z:Vector(float(x),0,float(z))
    m=math.atan2(u[1],u[0]); k=(m+math.pi/2)/2
    return one(revolve(Face(Wire([Edge.make_line(V(0,z0),V(r,z0)),Edge.make_line(V(r,z0),V(r,zc)),Edge.make_three_point_arc(V(r,zc),V(a+rc*math.cos(t/2),zc+rc*math.sin(t/2)),V(u[0]*R_,c+u[1]*R_)),Edge.make_three_point_arc(V(u[0]*R_,c+u[1]*R_),V(R_*math.cos(k),c+R_*math.sin(k)),V(0,c+R_)),Edge.make_line(V(0,c+R_),V(0,z0))])),Axis.Z))
def pill(w,l,h,e=0.):     # long press pad, pillow top
    q=extrude(SlotOverall(l+2*e,w+2*e),h+1+e).moved(Location((0,0,-1),(0,0,90))); return fil(q,q.faces().sort_by(Axis.Z)[-1].edges(),h*.8)
def body(d,step,win):     # black box behind the plate: front part with two cages top and bottom, main part, socket for the plug
    b=one(rr(20.2,36.2,.8,-d,-2.)+bb(-10.1,10.1,-18.15,18.15,-step,-2.)); C=[]
    for s in(-1,1):
        for v0,v1 in((11.6,14.0),(15.2,17.3)): C.append(bb(-11,11,*sorted((s*v0,s*v1)),-step+.6,-3.6))       # two slots on each end, one over the other
        C+=[bb(-4.,4.,*sorted((s*16.5,s*19)),-step-6,-step+1.)]
        C.append(Pos(s*10.3,0,-step-.0)*Box(.5,36.3,.5))                                                       # seam line between front part and main part
    C.append(rr(17.2,31.,1.,-d-1,-d+9.)); 
    for v,w,l,h in win: C.append(Pos(0,v,w)*Box(30,l,h))
    C.append(Pos(0,-.2,-4.5 if step<12 else -12.5)*Rot(0,90,0)*Cylinder(.9,30)); return one(b-C)
def spring(d):            # steel leaf on each end: held near the back, free bent end behind the trim's face
    o=[]
    for s in(-1,1):
        P=[(18.2,-d+4.),(18.25,-16.5),(20.4,-6.2),(20.1,-4.9)]; t=.45; Q=[(a+t,b) for a,b in P]; f=Solid.extrude(Face(Wire.make_polygon([Vector(-5.2,s*a,b) for a,b in P+Q[::-1]],close=True)),Vector(10.4,0,0)); o.append(one(f))
    return o
def stroke(P,w=.75,h=9.):
    o=None
    for p in P: q=Pos(*p,-1)*Cylinder(w/2,h,align=UP); o=q if o is None else o+q
    for p,q in zip(P,P[1:]): d=np.array(q)-p; l=float(np.hypot(*d)); o+=Pos(*((np.array(p)+q)/2),-1+h/2)*Rot(0,0,math.degrees(math.atan2(d[1],d[0])))*Box(l,w,h)
    return o
def arr(x0,y0,y1,w=.6): return [stroke([(x0-.25,y0),(x0+.3,(y0+y1)/2-.4),(x0-.2,(y0+y1)/2+.4),(x0+.1,y1-.3)],w),stroke([(x0-.75,y1-.9),(x0+.1,y1),(x0+.95,y1-.9)],w)]
def seat(n):              # seat in side view with 3 or 1 rising heat arrows
    o=[stroke([(-2.9,-1.1),(-2.2,-2.9),(1.3,-2.9),(1.3,-1.1),(-2.9,-1.1)],.7),stroke([(1.6,-2.4),(3.1,2.9)],.7),stroke([(1.6,-.9),(2.3,2.9),(3.1,2.9)],.6)]
    for x in((-1.9,-.6,.7) if n==3 else (-.4,)): o+=[stroke([(x-.1,-2.2),(x+.25,-.9),(x-.05,.2),(x+.2,1.5)],.5),stroke([(x-.35,.9),(x+.2,1.6),(x+.65,.8)],.4)]
    return o
def flake():
    o=[]
    for i in range(6):
        a=math.radians(90+60*i); c,s=math.cos(a),math.sin(a); f=lambda r,t:(r*c-t*s,r*s+t*c); o+=[stroke([(0,0) if i%1 else f(1.2,0),f(4.4,0)],.6),stroke([f(3.9,1.2),f(2.8,0),f(3.9,-1.2)],.5)]
    for i in range(6): a=math.radians(60*i+60); b=math.radians(60*i+120); o.append(stroke([(1.5*math.cos(a+.52),1.5*math.sin(a+.52)),(1.5*math.cos(b+.52),1.5*math.sin(b+.52))],.45))
    return o
def recirc():
    o=[]
    for a0,a1 in((115,245),(-65,65)):
        A=[(3.7*math.cos(math.radians(a)),3.7*math.sin(math.radians(a))) for a in np.linspace(a0,a1,9)]; o.append(stroke(A,.7)); t=math.radians(a1); p=A[-1]; d=(-math.sin(t),math.cos(t)); n=(math.cos(t),math.sin(t)); o.append(stroke([(p[0]-d[0]*1.3+n[0]*1.1,p[1]-d[1]*1.3+n[1]*1.1),p,(p[0]-d[0]*1.3-n[0]*1.1,p[1]-d[1]*1.3-n[1]*1.1)],.6))
    return o
def defrost():
    o=[stroke([(-2.9,-1.),(-4.1,-1.),(-4.1,2.5),(4.1,2.5),(4.1,-1.),(2.9,-1.)],.7)]
    for x in(-1.9,0,1.9): o+=arr(x,-3.3,1.2,.55)
    return o
def text(t,h): return [Pos(0,0,-1)*q for q in extrude(Text(t,h,font_style=FontStyle.BOLD,align=(Align.CENTER,Align.CENTER)),9).solids()]
def put(S,pad,pad2,x=0,y=0):       # print on a curved pad: 0.12 mm thick, follows the surface
    L=[q for s_ in S for q in solids(Pos(x,y,0)*s_)]; o=L[0]; o=o+L[1:] if len(L)>1 else o
    return [k for q in solids(o) for k in solids((q&pad2)-pad)]
def switch(kind):
    pl=plate(); W=[]; 
    if kind in('seat_left','seat_right'):
        d,st=26.3,9.; sl=extrude(SlotOverall(31.,17.),5).moved(Location((0,0,-.7),(0,0,90))); pl=one(pl-sl); base=extrude(SlotOverall(30.2,16.2),1.1).moved(Location((0,0,-1.),(0,0,90)))
        D=[one(Pos(0,y,.2)*dome(8.05,3.)&(bb(-9,9,0,20,-3,9) if y>0 else bb(-9,9,-20,0,-3,9))) for y in(7.05,-7.05)]; D2=[Pos(0,y,.2)*dome(8.05,3.,.12) for y in(7.05,-7.05)]; pads=[one(base+D[0]+D[1])]; M=put(seat(3),pads[0],D2[0],0,7.05)+put(seat(1),pads[0],D2[1],0,-7.05); win=[(8.6,-21.3,5.,2.6),(-8.6,-21.3,5.,2.6)]
    elif kind=='ac':
        d,st=34.7,17.3; pl=one(pl-[cy(7.55,-.8,4,0,y) for y in(7.5,-7.5)]); pads=[Pos(0,y,0)*button(7.2,4.6,14.,1.2) for y in(7.5,-7.5)]; D2=[Pos(0,y,0)*button(7.2,4.6,14.,1.2,.12) for y in(7.5,-7.5)]; M=put(flake(),pads[0],D2[0],0,7.5)+put(recirc(),pads[1],D2[1],0,-7.5); win=[(13.5,-12.4,3.6,3.),(-13.7,-12.6,3.6,3.),(10.4,-30.,4.6,3.6)]
    else:
        d,st=24.7,9.; sl=extrude(SlotOverall(30.,16.5),5).moved(Location((0,0,-.7),(0,0,90))); pl=one(pl-sl); p=Pos(0,0,0)*pill(15.5,29.,3.2); pads=[one(p)]; D2=[Pos(0,0,.12)*p]; win=[(9.5,-21.5,4.4,2.4),(-9.5,-21.5,4.4,2.4)]
        M=put(defrost(),pads[0],D2[0],0,.6)+put([cy(1.15,-1,8)],pads[0],D2[0],0,7.6) if kind=='defrost' else put(text('ASC',4.6),pads[0],D2[0],0,0)
    return dict(body=[one(one(body(d,st,win)+pl)-pads)],pad=pads,mark=M,spring=spring(d))
K=('seat_left','ac','defrost','asc','seat_right')
def label(): t=extrude(RectangleRounded(25.5,11.,1.4),.12); return Pos(-10.1,.9,-10.2)*Rot(0,-90,0)*Rot(0,0,90)*t
if __name__=='__main__':
    import sys
    O='work/w/c13/out/'; what=sys.argv[1:] or ['lighter','switch']
    def out(n,L):
        c=L[0] if len(L)==1 else Compound(L); export_step(c,O+n+'.step'); fmesh(c,.04,.2).export(O+n+'.stl'); print(n,len(L),all(q.is_valid for q in L),round(c.volume/1e3,3),flush=True)
    if 'lighter' in what:
        for n,L in lighter().items(): out(n,L)
    if 'switch' in what:
        A={'body':[],'pad':[],'mark':[],'spring':[]}
        for u,k in zip(U5,K):
            for a,L in switch(k).items(): A[a]+=[at(u)*q for q in L]
            say(k)
        out('switch_bodies',A['body']); out('switch_pads',A['pad']); out('switch_symbols',A['mark']); out('switch_springs',A['spring']); out('switch_label',[at(U5[3])*q for q in solids(label())])
    say('saved')
