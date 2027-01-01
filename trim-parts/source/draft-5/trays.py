"""Tool tray with its tools and the jack tray, traced in the owner's straight-down photo 0948 with its solved camera.
Every outline is a list of picture points; straight edges are snapped to true straight lines, corners are true arcs."""
from lib import *
from mc import ray
import numpy as np
SW='stock trunk pieces'; AR='cargo'; D=457.; FZ=436.6; WL=2.4; DM=18.  # deck and foot: between the trunk floor (436) and the floor panel; DM = deepest pocket that fits
SRC="Photo of the owner's car, 30 December 2026 (0948), seen straight from above, solved camera; outlines about 2 mm. Depths estimated"
def q(u,v,z=D,o=(1510,440)):
    a,d=ray('0948',((o[0]+u/1.8)*1400/2576,(o[1]+v/1.8)*1400/2576)); p=a+d*((z-a[2])/d[2]); return p[0],p[1]
OT,OJ=(1510,440),(560,440)
def poly(pts,o,z=D):
    P=[list(q(u,v,z,o)) for u,v in pts]; n=len(P)
    # snap nearly axis-parallel edges
    for _ in range(3):
        for i in range(n):
            a,b=P[i],P[(i+1)%n]
            for k in(0,1):
                if abs(a[k]-b[k])<.045*abs(a[1-k]-b[1-k]): m=(a[k]+b[k])/2; a[k]=b[k]=m
    return [tuple(np.round(p,2)) for p in P]
def grow(p,e):
    from shapely.geometry import Polygon
    if not e: return p
    return list(Polygon(p).buffer(e,join_style=2).exterior.coords)[:-1]
def prism(p,z0,z1,r=0):
    s=xy(p,z0,z1)
    for k in((r,r*.7,r*.4) if r else ()):
        try:
            w=s.edges('|Z').fillet(k)
            if w.val().isValid(): return w
        except Exception: pass
    return s
class Tray:
    def __init__(s,o): s.o=o; s.decks=[]; s.pits=[]; s.isles=[]; s.holes=[]
    def deck(s,pts,h=0,r=3): s.decks.append((poly(pts,s.o),h,r)); return s
    def pit(s,pts,d,r=3): s.pits.append((poly(pts,s.o),min(d,DM),r)); return s
    def rect(s,u0,u1,v0,v1,d,r=3): return s.pit([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],d,r)
    def bowl(s,u,v,r,d,r2=None): x,y=q(u,v,D,s.o); s.pits.append(((x,y,r,r2 or r),min(d,DM),0)); return s
    def isle(s,pts,h,r=2): s.isles.append((poly(pts,s.o),h,r)); return s
    def body(s,e):
        z0=FZ-(6 if e else 0); b=None
        for p,h,r in s.decks:
            w=prism(grow(p,-e),z0,D+h-e,max(r-e,0)); b=w if b is None else b.union(w)
        for p,d,r in s.pits:
            if len(p)==4 and not isinstance(p[0],tuple):
                x,y,R,R2=p; c=cyl((x,y,D-d-e),(0,0,1),R2+e,d+e+.01,R+e).union(cyl((x,y,D),(0,0,1),R+e,30)) if R!=R2 else cyl((x,y,D-d-e),(0,0,1),R+e,d+40)
            else: c=prism(grow(p,e),D-d-e,D+30,r+e)
            b=b.cut(c)
        for p,h,r in s.isles:
            w=prism(grow(p,-e),z0,D+h-e,max(r-e,0)); b=b.union(w)
        return b
    def make(s):
        b=s.body(0)
        for k in(.9,.5):
            try:
                w=b.faces('>Z').edges().chamfer(k) if 0 else b.edges(cq.selectors.BoxSelector((-999,0,D-.01),(999,9999,D+.01))).chamfer(k)
                if w.val().isValid(): b=w; print('rim rounded',k); break
            except Exception as x: pass
        b=b.cut(s.body(WL))
        for h in s.holes: b=b.cut(h)
        return cq.Workplane(max(b.solids().vals(),key=lambda t:t.Volume()))
def part_(n,t,c,m,d,rep,bmw,pos): return part(n,t,AR,'one',c,m,d,rep,SRC,pos,'tool-tray' if 'jack' not in n else 'jack-tray',SW,bmw)
T=Tray(OT)
T.deck([(68,30),(890,30),(882,288),(893,290),(891,484),(856,486),(846,860),(852,862),(849,955),(836,958),(826,1262),(492,1262),(492,1158),(106,1158),(48,1095),(48,915),(57,905),(57,765),(118,602),(68,452)],0,4)
T.deck([(68,38),(262,38),(250,905),(57,905),(57,765),(118,602),(68,452)],2.0,3)                 # raised block round the plug wrench
T.rect(163,249,50,906,21.,3)                                                                       # plug wrench
T.rect(154,258,346,372,12.,2).rect(154,258,728,752,12.,2)                                          # finger notches
T.rect(345,437,62,385,20.,9).bowl(378,450,33.,20.)                                                  # tow eye
T.rect(508,556,44,345,16.,4).rect(503,538,300,704,14.,4)                                            # pin
T.pit([(566,94),(690,94),(690,345),(566,345)],12.,4)                                                # field with the two fingers
T.rect(676,763,94,350,19.,6).rect(688,742,330,622,15.,4)                                            # screwdriver
T.pit([(542,536),(700,552),(700,614),(542,614)],8.,4)
T.pit([(548,614),(618,614),(618,706),(690,700),(722,748),(722,850),(640,934),(616,1034),(528,1034),(496,1000),(452,980),(415,905),(470,842),(548,796)],19.,5) # pliers
T.pit([(742,486),(846,486),(842,860),(786,860),(742,830)],6.,4)                                     # field under the spanner
T.pit([(770,62),(884,62),(880,300),(770,300)],11.,3)   # lower field with the spanner's head
T.rect(752,892,290,484,12.,4)                                                                       # spanner frame
T.pit([(742,866),(850,866),(848,954),(748,954),(744,1172),(716,1214),(552,1214),(552,1166),(694,1166),(700,904)],16.,4)   # hexagon key
T.pit([(252,908),(300,960),(336,1046),(392,1072),(440,1160),(140,1160),(56,1080),(56,912)],9.,4)     # lower field at the front
T.bowl(350,655,18.5,22.,13.5).bowl(355,812,16.5,20.,12.5)                                           # two cups with sockets in them
X0,Y0=q(545,478); T.holes.append(cyl((X0,Y0,FZ-9),(0,0,1),5.2,60))
T.isle([(566,204),(596,204),(600,345),(560,345)],-1.).isle([(646,202),(686,202),(688,345),(640,345)],-1.)
T.isle([(604,122),(654,130),(646,164),(600,156)],-5.)
@part_('tool_tray','Tool tray','#202124','ABS','photo','trim_m_coupe_tool_tray','71111096022','left side of the trunk floor, beside the battery')
def ttray():
    b=T.make()
    for (u,v),r,af in(((340,650),12.2,17.),((345,805),11.2,14.)):   # the hexagon plugs standing in the two cups
        x,y=q(u,v); b=b.union(cyl((x,y,D-DM),(0,0,1),r,13).cut(cq.Workplane('XY',origin=(x,y,D-13.5)).polygon(6,af/.866).extrude(30)))
    return b
J=Tray(OJ)
J.deck([(30,62),(744,62),(744,1132),(560,1146),(300,1146),(172,1092),(72,1040),(62,1000)],0,5)
J.pit([(104,66),(150,66),(182,1056),(300,1118),(498,1136),(498,1160),(296,1160),(160,1102),(128,1050)],13.,3)       # groove along the rail
J.pit([(346,72),(418,110),(430,178),(386,250),(322,330),(290,362),(236,386),(176,346)],26.,4)                       # three-cornered pit for the jack's foot
J.pit([(418,180),(434,178),(490,300),(498,396),(452,404),(440,480),(418,270)],9.,3)
J.rect(504,533,82,398,16.,5)
J.pit([(196,366),(234,392),(246,492),(212,478)],8.,3)
J.pit([(240,392),(268,392),(300,756),(352,940),(384,960),(384,972),(334,972),(262,820),(246,500)],12.,3)             # first long groove
J.pit([(300,366),(330,352),(374,742),(384,796),(404,1110),(366,1116),(356,800),(322,790),(322,756),(336,742)],22.,3) # jack body
J.pit([(386,262),(404,254),(440,480),(470,668),(502,1120),(414,1112),(392,796),(376,560),(350,352)],24.,4)
J.rect(484,549,676,1138,14.,5)
for c,a in(((603,222),-19.),((622,597),72.),((638,1014),-12.)):
    x,y=q(*c,D,OJ); k=[(-17,-12.5),(17,-12.5),(17,12.5),(-17,12.5)]; t=math.radians(a); J.pits.append(([(x+m*math.cos(t)-n_*math.sin(t),y+m*math.sin(t)+n_*math.cos(t)) for m,n_ in k],DM,3)); 
SOCK=[(q(*c,D,OJ),a) for c,a in(((603,222),-19.),((622,597),72.),((638,1014),-12.))]
def slit(a,b,w=1.1):
    a,b=np.array(q(*a,D,OJ)),np.array(q(*b,D,OJ)); c=(a+b)/2; L=np.linalg.norm(b-a); g=math.degrees(math.atan2(*(b-a)[::-1])); return box(-L/2,L/2,-w/2,w/2,FZ-9,D+9).rotate((0,0,0),(0,0,1),g).translate((c[0],c[1],0))
J.holes+=[slit((558,517),(530,612)),slit((710,572),(681,662)),slit((208,514),(220,610))]
SX,SY=q(523,935,D,OJ); J.holes+=[cyl((SX,SY,FZ-9),(0,0,1),5.5,30)]
@part_('jack_tray','Jack tray','#202124','ABS','photo','trim_jack_tray','71111096023','right side of the trunk floor, beside the battery')
def jtray():
    b=J.make(); b=b.union(cyl((SX,SY,FZ+6),(0,0,1),9.5,10).cut(cyl((SX,SY,FZ),(0,0,1),5.5,40)))
    return b
@part_('jack_tray_pads','Jack tray, three rubber pads','#17181a','Rubber','photo','trim_jack_tray_pads','','in the three sockets of the jack tray')
def pads():
    p=box(-16.6,16.6,-12,12,0,17).edges('|Z').fillet(2.4)
    p=p.cut(cyl((-20,0,17.5),(1,0,0),7.2,40)).cut(box(-14,14,-9.6,9.6,-1,3))
    p=p.union(box(-16.6,16.6,-12,-8.6,10,19).edges('>Z and |X').fillet(1.5)).union(box(-16.6,16.6,8.6,12,10,19).edges('>Z and |X').fillet(1.5))
    return many([p.rotate((0,0,0),(0,0,1),a).translate((x,y,D-DM+.1)) for (x,y),a in SOCK])
@part_('jack_tray_clip','Jack tray, black clip at the front corner','#141416','Plastic','photo; what it holds is not seen','','','front outer corner of the jack tray')
def jclip():
    p=poly([(82,1130),(246,1134),(244,1206),(190,1206),(188,1226),(92,1222)],OJ); return prism(p,D-16,D-1,2).cut(box(*[v for a in zip(*[q(182,1160,D,OJ),q(212,1206,D,OJ)]) for v in sorted(a)],D-8,D+5))
# ---------------------------------------------------------------- tools, each lying in its pocket
def dirv(a,b,o=OT,z=D): a,b=np.array(q(*a,z,o)),np.array(q(*b,z,o)); L=float(np.linalg.norm(b-a)); return a,(b-a)/L,L
def along(w,a,b,z): # w drawn along +X from 0
    p,d_,L=dirv(a,b,z=z); return w.rotate((0,0,0),(0,0,1),math.degrees(math.atan2(d_[1],d_[0]))).translate((p[0],p[1],z))
@part_('tool_plug_wrench','Spark plug wrench','#c3c6ca','Steel, zinc plated','photo','trim_tool_plug_wrench','71111180680','tool tray, next to the battery')
def wrench():
    z=D-DM+10.7; _,_,L=dirv((201,64),(201,885),z=z); r=10.5
    w=cyl((0,0,0),(1,0,0),r,L).cut(cyl((-1,0,0),(1,0,0),r-1.8,L+2)); hx=cq.Workplane('YZ',origin=(L-26,0,0)).polygon(6,19.8).extrude(27)
    w=w.union(cyl((L-26,0,0),(1,0,0),r+.6,26).edges().chamfer(.5)).cut(hx.translate((.5,0,0))).cut(cyl((L-17,0,-20),(0,0,1),3.1,40))
    return along(w,(201,64),(201,885),z)
@part_('tool_tow_eye','Tow eye, for show only','#b0aa97','Steel, zinc plated','photo; never print or use a copy, the real one carries the car','trim_tool_tow_eye','72157203519','tool tray')
def toweye():
    z=D-DM+8.3; a,d_,L=dirv((380,492+52),(378,78),z=z); R0,w=21.5,6.6   # start at the far end of the loop
    c=w+R0; s=cq.Workplane(cq.Solid.makeTorus(R0,w,V(c,0,0),V(0,0,1)))
    sh=cyl((c+R0-1,0,0),(1,0,0),8.2,30,7.2).union(cyl((c+R0+28,0,0),(1,0,0),7.6,L-c-R0-28-34)).union(cyl((L-35,0,0),(1,0,0),6.9,35))
    for i in range(8): sh=sh.union(cyl((L-32+i*3.8,0,0),(1,0,0),6.9,1.5,8.1).union(cyl((L-30.5+i*3.8,0,0),(1,0,0),8.1,1.5,6.9)))
    nb=cyl((c+R0-4,0,0),(1,0,0),10.5,10,8.2); s=s.union(sh).union(nb)
    return along(s,(380,544),(378,78),z)
@part_('tool_wheel_pin','Wheel centering pin','#a4a69a','Plastic grip on a steel rod','photo','trim_tool_pin','71111093774','tool tray')
def wpin():
    A,B=(529,58),(515,684); z=D-14+6.; _,_,L=dirv(A,B,z=z); f=L/626.
    w=cyl((0,0,0),(1,0,0),4.3,104*f).union(cyl((103*f,0,0),(1,0,0),5.7,78*f).edges('%CIRCLE').fillet(.8)).union(cyl((180*f,0,0),(1,0,0),5.7,62*f,3.4)).union(cyl((241*f,0,0),(1,0,0),2.9,L-241*f-9)).union(cyl((L-9.1,0,0),(1,0,0),2.9,9,.7))
    return along(w,A,B,z)
@part_('tool_screwdriver','Screwdriver','#8d8f84','Plastic handle, steel blade','photo','trim_tool_screwdriver','71111179629','tool tray')
def sdr():
    A,B=(716,104),(704,612); z=D-DM+10.4; _,_,L=dirv(A,B,z=z); H=68.
    h=cyl((0,0,0),(1,0,0),10.2,H).faces('<X').edges().fillet(5)
    h=h.faces('>X').edges().chamfer(1.6)
    for a in range(6): h=h.cut(cyl((9,12.6*math.cos(a*math.pi/3),12.6*math.sin(a*math.pi/3)),(1,0,0),4.2,H-14).edges().fillet(2))
    b=cyl((H-2,0,0),(1,0,0),3.,L-H+2); b=b.cut(box(L-9,L+1,-5,5,.8,5).union(box(L-9,L+1,-5,5,-5,-.8)).rotate((L,0,0),(L+1,0,0),0))
    return along(h.union(b),A,B,z)
@part_('tool_spanner','Open spanner, 8 and 10 mm','#c9ccd0','Steel, chrome plated','photo','trim_tool_spanner','71111112893','tool tray')
def spanner():
    A,B=(842,212),(813,566); z=D-12; _,_,L=dirv(A,B,z=z); t=4.6
    w=xy([(6,-4.1),(L-6,-3.3),(L-6,3.3),(6,4.1)],0,t).faces('>Z or <Z').edges().chamfer(.5)
    for x,r,j,s_ in((0,11.2,10.,-1),(L,9.2,8.,1)):
        h=cyl((x,0,0),(0,0,1),r,t).edges().chamfer(.6); k=box(-3.5 if s_>0 else -30,30 if s_>0 else 3.5,-j/2,j/2,-3,t+3).rotate((0,0,0),(0,0,1),15).translate((x,0,0)); w=w.union(h).cut(k)
    w=w.cut(box(L*.3,L*.7,-1.9,1.9,t-.4,t+2)).cut(box(L*.3,L*.7,-1.9,1.9,-2,.4))
    return along(w,A,B,z+.1)
@part_('tool_hex_key','Hexagon key','#8e8f90','Steel','photo','','','tool tray, outer front corner')
def hexkey():
    z=D-16+3.2; P=[q(858,908,z),q(728,908,z),q(712,1186,z),q(562,1188,z)]; P=[V(x,y,z) for x,y in P]
    def round_(P,r):
        e=[]; s=P[0]
        for i in range(1,len(P)-1):
            a=(P[i-1]-P[i]).normalized(); b=(P[i+1]-P[i]).normalized(); th=math.acos(max(-1,min(1,a.dot(b)))); t=r/math.tan(th/2); p,q_=P[i]+a*t,P[i]+b*t; m=P[i]+(a+b).normalized()*(r/math.sin(th/2)-r)
            e+=[cq.Edge.makeLine(s,p),cq.Edge.makeThreePointArc(p,m,q_)]; s=q_
        return cq.Wire.assembleEdges(e+[cq.Edge.makeLine(s,P[-1])])
    w=round_(P,10.); d_=(P[1]-P[0]).normalized(); return cq.Workplane(cq.Plane(origin=P[0].toTuple(),xDir=(0,0,1),normal=d_.toTuple())).polygon(6,6.0/.866).sweep(cq.Workplane(w),transition='round')
@part_('tool_pliers','Water pump pliers','#bfc1c3','Steel, chrome plated','photo','','71111093713','strapped across the front of the tool tray')
def pliers():
    z=D-19+3; f=lambda p:[q(u,v,D-8) for u,v in p]
    def blade(p,t0,t1,r=1.2):
        s=xy(f(p),t0,t1)
        for k in(r,r*.5):
            try:
                w=s.edges('#Z').fillet(k)
                if w.val().isValid(): return w
            except Exception: pass
        return s
    a=blade([(655,724),(678,728),(694,764),(694,824),(676,866),(640,882),(606,922),(560,972),(470,1046),(378,1096),(212,1192),(204,1180),(290,1118),(380,1060),(462,988),(540,918),(584,858),(600,796),(622,746)],D+.2,D+5.2)
    b=blade([(694,800),(694,838),(668,866),(618,870),(560,872),(510,876),(462,886),(410,920),(330,990),(230,1062),(136,1112),(128,1100),(214,1046),(310,972),(392,900),(440,846),(486,812),(540,804),(600,806),(650,812)],D-5.,D)
    x,y=q(620,842,D-8); sl=prism(poly([(502,834),(592,834),(592,858),(502,858)],OT,D-8),D-20,D+.1,3.)
    b=b.cut(sl)
    for i in range(5):
        xx,yy=q(516+i*17,832,D-8); b=b.cut(cyl((xx,yy,D-20),(0,0,1),2.1,20))
    pv=cyl((x,y,D-5.8),(0,0,1),4.4,11.9).faces('>Z').edges().chamfer(.8)
    w=a.union(b).union(pv)
    for i in range(6): # teeth in the jaw
        xx,yy=q(655+i*1.5,742+i*9,D-8); w=w.cut(box(-2.2,2.2,-.45,.45,-.5+D,9+D).rotate((0,0,0),(0,0,1),-20).translate((xx,yy,0)))
    return w.translate((0,0,.9))                     # the handle's tip rests on the yellow bracket (458)
def band(p,z0,z1): return prism(p,z0,z1,0)
STR=(((266,412),(880,402),30.5,2.75,.835,0.),((330,930),(470,1040),33.,6.35,.93,14.))   # from, to, width, height over the tray, place of the ring, extra length behind it
def strapset(a,b,wid,z,ex=0.):
    pa,d_,L=dirv(a,b,z=D); g=math.degrees(math.atan2(d_[1],d_[0])); return lambda w:w.rotate((0,0,0),(0,0,1),g).translate((pa[0],pa[1],D+z)),L,L+ex
def ribbon(p,w,t=1.1): # strap 1.1 mm thick along the line p (x,z), bends rounded
    n=[]; 
    for i in range(len(p)): # mitred offset of the centre line
        d=[(p[j+1][0]-p[j][0],p[j+1][1]-p[j][1]) for j in(i-1,i) if 0<=j<len(p)-1]; u=[(x/math.hypot(x,y),y/math.hypot(x,y)) for x,y in d]; m=(sum(-y for x,y in u)/len(u),sum(x for x,y in u)/len(u)); k=m[0]**2+m[1]**2; n.append((m[0]/k*t/2,m[1]/k*t/2))
    o=[(a+c,b+d) for (a,b),(c,d) in zip(p,n)]+[(a-c,b-d) for (a,b),(c,d) in list(zip(p,n))[::-1]]; s=cq.Workplane('XZ',origin=(0,w/2,0)).polyline(o).close().extrude(w)
    try:
        f=s.edges(cq.selectors.BoxSelector((p[0][0]+1,-99,-9),(p[-1][0]-1,99,99))).edges('|Y').fillet(.45); return f if f.val().isValid() else s
    except Exception: return s
@part_('tool_tray_straps','Tool tray, two straps','#1a1b1d','Nylon with hook and loop','photo','trim_tool_tray_strap','','across the tool tray and round the pliers')
def straps():
    l=[]
    for a,b,w_,h,at_,ex in STR:
        m,L,Le=strapset(a,b,w_,h,ex); x=L*at_; lo=box(0,Le,-w_/2,w_/2,0,1.1); A=ribbon([(L*.36,1.7),(x-11.5,1.7),(x-8.6,4.05),(x-3.5,4.05),(x-2.3,1.75)],w_).edges('|Z and <X').chamfer(w_*.22,4.); B=ribbon([(x+2.3,1.75),(x+3.5,4.05),(x+8.6,4.05),(x+11.5,1.7),(Le,1.7)],w_); l+=[m(lo),m(A),m(B)]
    return many(l)
@part_('tool_tray_strap_rings','Tool tray, two strap rings','#cfcdb8','Plastic','photo','trim_tool_tray_strap_ring','','on the two straps')
def rings():
    l=[]
    for a,b,w_,h,at_,ex in STR:
        m,L,Le=strapset(a,b,w_,h,ex); x=L*at_; r=rbox(x-7.5,x+7.5,-w_/2-5.,w_/2+5.,1.16,3.36,7.,'|Z').edges('#Z').fillet(.7).cut(rbox(x-4.,x+4.,-w_/2-1.2,w_/2+1.2,-5,9,2,'|Z')); l.append(m(r))
    return many(l)
if __name__=='__main__': save(set(sys.argv[1:]) if len(sys.argv)>1 else None)
