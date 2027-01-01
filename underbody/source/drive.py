from lib import *
import numpy as np, math
from cadquery import Vector as V, Edge, Wire
from chassis import TR,ST,LP
D='Driveline'; X='Exhaust'; F='Fuel system'
@part('gearbox_crossmember','Gearbox crossmember',D,False,'#9b9ea2','cast aluminum','detailed','outline, open pockets and ribs traced from a lift photo of a 1999 M Coupe laid over the model; height from the gearbox')
def gx():
    from shapely.geometry import Polygon, LineString
    from shapely.ops import unary_union
    F=[(-196,872),(-180,846),(-142,862),(-100,880),(-65,889),(-12,896),(42,888),(95,876),(125,887),(150,906),(177,934),(204,934),(230,916)]
    R=[(233,990),(229,1083),(200,1077),(182,1050),(165,1012),(147,976),(130,948),(99,927),(66,932),(33,943),(-11,946),(-59,944),(-102,922),(-140,920),(-166,934),(-196,930)]
    sm=lambda L:[(p.x,p.y) for p in cq.Workplane('XY').spline(L).val().positions(np.linspace(0,1,40))]
    O=Polygon(sm(F)+sm(R)).buffer(0)
    from tunnel import W as TW
    ys=np.linspace(840,1090,12); O=O.intersection(Polygon([(-TW(y,237)+8,y) for y in ys]+[(TW(y,237)-8,y) for y in ys[::-1]])).buffer(-1).buffer(1); I=O.buffer(-4.2)
    bars=[LineString([(-150,700),(-120,1000)]),LineString([(-95,880),(-60,944)]),LineString([(-60,889),(-95,925)]),LineString([(-52,945),(-25,893),(5,893),(30,944)]),LineString([(38,880),(70,935)]),LineString([(105,870),(70,935)]),LineString([(118,884),(118,940)]),LineString([(150,900),(140,990)]),LineString([(177,930),(168,1025)]),LineString([(177,1000),(240,985)]),LineString([(204,925),(200,1085)])]
    keep=unary_union([b_.buffer(2.) for b_ in bars]+[cq_.buffer(13) for cq_ in map(lambda p:LineString([p,(p[0]+.1,p[1])]),((210,955),(200,1040),(-172,896)))])
    prof=[(-200,224),(-145,222),(-95,200),(-40,194),(40,194),(95,200),(150,222),(240,222),(240,236.5),(160,236.5),(105,232),(40,230),(-40,230),(-105,232),(-160,236.5),(-200,236.5)]
    ex=lambda g,z0,z1: poly(list(g.exterior.coords)[:-1],z0,z1)
    s=ex(O.simplify(.25),190,255).intersect(poly(prof,800,1100,0,'XZ'))
    up=poly([(x,z-60 if i>7 else z) for i,(x,z) in enumerate([(-200,130),(240,130)]+[(240,304),(160,304),(105,290),(40,284),(-40,284),(-105,290),(-160,304),(-200,304)])] ,800,1100,0,'XZ') if 0 else poly([(-200,150),(240,150),(240,232),(160,232),(105,227),(40,224),(-40,224),(-105,227),(-160,232),(-200,232)],800,1100,0,'XZ')
    G=I.difference(keep); G=[g.simplify(.3) for g in getattr(G,'geoms',[G]) if g.area>60]
    for g in G:
        g=g.buffer(-1).buffer(1); g=max(getattr(g,'geoms',[g]),key=lambda q:q.area)
        if g.area<60: continue
        c=ex(g.simplify(.3),180,250)
        for r in g.interiors: c=c.cut(poly(list(r.coords)[:-1],170,260))
        s=s.cut(c.intersect(up))
    # raised seats for the two rubber mounts, bolts to the floor
    s=fuse(s,*[cyl((k*62+3,900,206),(k*62+3,900,212),25).fuse(cyl((k*62+3,900,205),(k*62+3,900,209),25)) for k in()] or [s])
    s=s.cut(*[cyl(p+(180,),p+(260,),5.2) for p in((210,955),(200,1040),(-172,896))])
    s=max(s.Solids(),key=lambda q:q.Volume())
    return fuse(s,*[x for p in((210,955),(200,1040),(-172,896)) for x in bolt(p+(225.5,),(0,0,-1),13,8.5)]).cut(*[cyl((k*62,886.7,209.1),(k*62,886.7,262),21.4) for k in(1,-1)])
@part('differential_cover','Finned differential cover',D,False,'#7f807a','cast aluminum','detailed','shape and places from lift photos of two 1999 M Coupes laid over the model; height from two phone scans of this car, good to about 15 mm')
def dc():
    hx=lambda p,d,af,h,r: [cyl(p,tuple(p[i]+d[i]*5 for i in range(3)),r),cq.Workplane(cq.Plane(origin=tuple(p[i]+d[i]*5 for i in range(3)),xDir=(1,0,0),normal=d)).polygon(6,af/.866).extrude(h).val()]
    D1=(0,.62,-.785); D2=(0,.28,-.96)
    sec=lambda o:[(2517.5,160+o),(2552,158+o),(2578,196+o),(2588,207+o),(2628,244+o),(2640,262+o),(2640,385-o),(2620,392-o),(2586,408-o),(2560,422-o),(2517.5,422-o)]
    s=[poly(sec(0),-99,99,0,'YZ').cut(poly([(2500,140),(2576,140),(2576,197),(2500,197)],-120,-80,0,'YZ'),poly([(2500,140),(2576,140),(2576,197),(2500,197)],80,120,0,'YZ'))]
    # pale plate under the housing, its rear lip notched below the drain bolt, corners cut
    pl=poly([(2484,128),(2546,134),(2549,140),(2546,142),(2484,135)],-138,138,0,'YZ').intersect(poly([(-138,2484),(138,2484),(138,2538),(128,2549),(9,2549),(0,2543),(-9,2549),(-128,2549),(-138,2538)],100,300)); s.append(pl)
    # upright fins; the outer ones are lower and tied by a curved web
    for i in range(16):
        x=-134+i*268/15; e=abs(x)>100; q=[(2490,130),(2545,137),(2566,152),(2570,162),(2566,172),(2540,184),(2518,184)] if not e else [(2490,130),(2545,137),(2562,148),(2562,160),(2540,172),(2518,172)]
        if abs(x)<14: q=[(2490,130),(2542,137),(2552,160),(2518,170)]
        s.append(poly(q,x-2.3,x+2.3,0,'YZ'))
    for k in(1,-1): s.append(poly([(k*78,2517.5),(k*137,2517.5),(k*137,2540),(k*118,2560),(k*98,2572),(k*78,2574)],166,172))
    s.append(box(-99,2517.5,160,99,2535,215,6,'|Y'))
    # ridge between the corner bolts, lower ledge, three ribs on the left half, one upright rib
    n=lambda y,z,t=0:(y+.68*t,z-.735*t)
    rib=lambda x0,x1,y,z,h=9,w=5: poly([n(y-w*.735,z-w*.68,-5),n(y-w*.735,z-w*.68,h),n(y,z,h),n(y,z,-5)],x0,x1,0,'YZ')
    s+=[rib(-92,92,2590,209,7),rib(-76,76,2580,199,7),rib(-12,96,2602,220,9),rib(-12,96,2613,230,9),rib(-20,96,2625,241,11),rib(3,8,2632,248,6,56),rib(-99,-90,2632,248,5,58)]
    for x in(-93,93): s+=hx((x,2586,203),D1,16,10,14)+hx((x,2631,247),D1,16,10,13)
    s+=hx((0,2585,204),D1,17,5,17)+hx((0,2560,170),D2,17,6,17)+[cyl((0,2556,180),(0,2562,164),17)]
    for x in(-47,47): s+=hx((x,2570,178),D1,16,9,11)
    s+=[cyl((-52,2606,226),(-52,2616,214),22),cyl((-52,2612,219),(-52,2630,198),13.5),box(-64,2618,200,-40,2640,222,4)]   # speed sensor and its plug
    # arm and ring for the rubber mount
    s+=[ring((100,2660,352),(100,2660,402),27,22),box(60,2590,362,118,2640,392,8)]
    for x in(-86,0,86): s+=hx((x,2520,408),(0,1,0),16,16,10) if 0 else []
    return fuse(*s)
@part('differential_mount','Differential rear rubber mount',D,False,'#17181a','rubber and steel','detailed',TR+'; sits in the cover')
def dmt(): return ring((100,2660,350),(100,2660,404),21.95,6.1)
# ---- exhaust, 63.5 mm pipe
E1='stainless steel'; R=31.75
PF='lift photos of two 1999 M Coupes laid over the model (camera matched, 5 photos), good to about 5 mm'
def flg(c,d,B):   # triangular manifold flange on the engine set's three studs B, with nuts
    pl=cq.Plane(origin=c,xDir=(d[1],-d[0],0),normal=d); w=cq.Workplane(pl); P=[pl.toLocalCoords(V(*p)) for p in B]; P=[(p.x,p.y) for p in P]; g=lambda r:[w.center(*p).circle(r).extrude(40,both=True).val() for p in P]
    m=np.mean(P,axis=0); P=sorted(P,key=lambda p:math.atan2(p[1]-m[1],p[0]-m[0]))
    o=w.polyline(P).close().offset2D(12).extrude(10).val()
    return fuse(o,w.circle(37).extrude(10).val(),*[w.center(*p).polygon(6,15).extrude(18).val() for p in P]).cut(*g(5.2))
def big(*s): return type('F',(),{'cut':lambda q,*a:max(fuse(*s).cut(*a).Solids(),key=lambda k:k.Volume())})()
def weld(a,b,r): return cyl(a,b,r)
@part('exhaust_front_inner','Exhaust front pipe, inner',X,False,'#8f8273',E1,'detailed',PF+'; 63.5 mm pipe')
def ei(): return fuse(tube([(-158.3,204.3,283.2),(-168.7,260,242),(-183,440,209),(-230,560,197),(-238,880,178),(-192,1000,167),(-64,1068,166),(9,1107,168)],R,[60,120,140,200,130,90]),flg((-157.9,202.8,284.3),(-.154,.7837,-.6012),[(-148.4,220.9,318.2),(-193.6,185,283.1),(-128.4,184.1,265.2)]),weld((-124,1036.1,166.5),(-116,1040.4,166.5),33.6)).cut(cl())
@part('exhaust_front_outer','Exhaust front pipe, outer',X,False,'#8f8273',E1,'detailed',PF+'; 63.5 mm pipe')
def eo(): return big(tube([(-221.2,262.7,355.6),(-229.4,325.7,319),(-245,400,273),(-292,485,205),(-300,608,182),(-319,901,179),(-280,1069,160),(-166,1137,161),(-72,1180,169)],R,[60,80,80,140,200,130,90]),flg((-221,261.3,356.4),(-.105,.8537,-.51),[(-212.7,275.1,392.7),(-256.9,245,351.5),(-191,244.2,336.6)])).cut(cr())
def can(cx,y0,y1,w,h,z,ribs,box_=0):
    s=[loft([rrect(cx,y0,z,w,h,h*.42),rrect(cx,y1,z,w,h,h*.42)])] if not box_ else [loft([rrect(cx,y0,z,w,h,18),rrect(cx,1190,z,w,h,18)]),loft([rrect(cx,1180,z,w+1.6,h+1.6,h*.36),rrect(cx,y1,z,w,h,h*.42)])]
    for y in ribs: s.append(loft([rrect(cx,y,z,w+3,h+3,h*.43),rrect(cx,y+7,z,w+3,h+3,h*.43)]))
    return s
def neck(cx,z):   # 66 mm at the ends, 55 mm between
    return lathe([(0,1430),(33,1430),(33,1510),(27.5,1530),(27.5,1610),(33,1620),(33,1625.8),(0,1625.8)],(cx,0,z-6),'y')
def cat(cx,y0,z=172):
    w,h=100,92; s=can(cx,y0,1372,w,h,z,(1215,1258,1301,1344),y0<1050)
    return fuse(*s,loft([rrect(cx,1370,z,w,h,38),rrect(cx,1440,z-6,67,67,32)]),neck(cx,z),box(cx-w/2-4,y0+4,z-1.5,cx+w/2+4,1368,z+1.5),box(cx-41,1366,z-7.5,cx+41,1504,z-4.5))
@part('catalyst_left','Catalytic converter, left',X,False,'#a39a8a',E1,'detailed',PF)
def cl():
    s=cat(56,1024); return s.cut(poly([(-30,1000),(60,1000),(-30,1058)],100,260,0,'XY'),poly([(140,1000),(86,1000),(140,1050)],100,260,0,'XY'))
@part('catalyst_right','Catalytic converter, right',X,False,'#a39a8a',E1,'detailed',PF)
def cr(): return cat(-58,1105).cut(poly([(-116,1080),(-116,1097),(8,1221),(40,1080)],100,260,0,'XY'))
def reso(k):
    cx=55*k; z=169; s=can(cx,1660,1847,102,86,z,(1690,1735,1780,1822))+[loft([rrect(cx,1626,z-2,67,67,32.5),rrect(cx,1661,z,102,86,36)]),loft([rrect(cx,1846,z,102,86,36),rrect(47*k,1893,z,65,65,32)]),cyl((47*k,1892,z),(47*k,1909,z),R)]
    return fuse(*s,rflange(k,1902,1910))
def rflange(k,y0,y1):   # slanted two-bolt flange: inner bolt ahead, outer bolt behind
    c=cq.Workplane(cq.Plane(origin=(47*k,(y0+y1)/2,170),xDir=(math.cos(.33),k*math.sin(.33),0) if k>0 else (math.cos(.33),-math.sin(.33),0),normal=(-k*math.sin(.33),math.cos(.33),0)))
    d=c.moveTo(0,0).circle(39).extrude((y1-y0)/2,both=True).union(c.polyline([(-45,-13),(-45,13),(-16,36),(16,36),(45,13),(45,-13),(16,-36),(-16,-36)]).close().extrude((y1-y0)/2,both=True))
    for x in(-38.5,38.5): d=d.cut(c.center(x,0).circle(4.3).extrude(30,both=True))
    return d.val().cut(cyl((47*k,y0-20,170),(47*k,y1+20,170),30))
part('resonator','Exhaust resonator',X,True,'#a39a8a',E1,'detailed',PF)(lambda:reso(1))
@part('exhaust_crossover','Bracket plate joining the two exhaust pipes',X,False,'#7f7568','steel sheet','detailed',PF+'; earlier drafts showed a pipe here')
def xo():
    return box(-52,1575,133,52,1611,136.5,8,'|Z').cut(cyl((56,1500,166),(56,1760,166),33.05),cyl((-58,1500,166),(-58,1760,166),33.05))
@part('exhaust_hanger','Hanger plate on the rear exhaust pipe',X,True,'#6d5b50','steel','detailed',LP)
def xh():
    a=poly([(204,136),(188,160),(174,186),(161,190),(154,197),(157,208),(168,210),(180,202),(198,186),(230,160),(226,136)],2205,2210,0,'XZ')
    s=fuse(a,cyl((164,2192,200),(164,2226,200),4.5),cyl((164,2196,200),(164,2210,200),8)).cut(tube([(128,2132,134),(210,2206,126),(250,2300,126)],R,110),tube([(128,2132,134),(210,2206,126),(250,2300,126)],R,60)); return max(s.Solids(),key=lambda x:x.Volume())
EXD='https://www.bmwpartsdeal.com/parts-list/1999-bmw-z3_m-coupe_e36/exhaust_system/exhaust_system_with_catalytic_converter.html'
@part('exhaust_hanger_rubber','Exhaust hanger rubber ring',X,True,'#17181a','rubber with steel band','detailed','round ring with a web across, from the photo in the BMW parts list '+EXD+'; diameter set by the hanger pin below and the holder above')
def xr():
    X,Z=164,190.5; hole=lambda q:poly([(X+19*math.sin(a),Z+q*(4+15*math.cos(a))) for a in np.linspace(-math.pi/2*.9,math.pi/2*.9,15)],2200,2235,0,'XZ')
    s=cyl((X,2211.6,Z),(X,2224,Z),30).cut(hole(1),hole(-1)); return fuse(s,ring((X,2211.2,Z),(X,2212,Z),27,25),ring((X,2223.6,Z),(X,2224.4,Z),27,25))
@part('exhaust_hanger_holder','Holder on the axle carrier for the hanger ring',X,True,'#3a3c3f','steel','detailed',LP+': U-shaped holder with its pin, behind the axle carrier; also in the BMW parts drawing '+EXD)
def xhh():
    s=fuse(box(136,2185,170,192,2188,222),box(136,2182.2,214,192,2188,222),box(136,2185,172,139,2228,200),box(189,2185,172,192,2202,198),cyl((164,2187,181),(164,2228,181),4.6),cyl((164,2187.5,181),(164,2207,181),7),W('XZ',origin=(164,2191.5,181)).polygon(6,16).extrude(4).val())
    return s.cut(cyl((150,2180,205),(150,2190,205),4))
@part('exhaust_mount_inner','Muffler rubber mount, inner',X,True,'#17181a','rubber on a steel plate','detailed','shape from the BMW parts drawing '+EXD+'; place between bracket and muffler lug estimated')
def xmi():
    y,x,z=2760,132,383
    s=fuse(box(x-12,y-45,402.4,x+12,y+45,405,2,'|Z'),box(x-10,y-27,399,x+10,y+27,403,1),poly([(y-24,400),(y+24,400),(y+12,z-4),(y-12,z-4)],x-9.5,x+9.5,0,'YZ'),cyl((x-10,y,z),(x+10,y,z),14))
    return s.cut(cyl((x-20,y,z),(x+20,y,z),5.1),poly([(y-9,398),(y+9,398),(y+4,z+10),(y-4,z+10)],x-20,x+20,1.5,'YZ') if 0 else cyl((x-20,y-13,z+11.5),(x+20,y-13,z+11.5),2.6),cyl((x-20,y+13,z+11.5),(x+20,y+13,z+11.5),2.6),*[cyl((x,y+q*34,390),(x,y+q*34,410),4.4) for q in(1,-1)])
@part('exhaust_mount_outer','Muffler rubber mount, outer',X,True,'#17181a','rubber on a steel plate','detailed','shape from the BMW parts drawing '+EXD+'; place between bracket and muffler lug estimated')
def xmo():
    x,y,z=351,3009.5,386
    s=fuse(box(x-41,y-11,408.4,x+41,y+11,411,2,'|Z'),box(x-26,y-10,405,x+26,y+10,409,1),poly([(x-24,406),(x+24,406),(x+12,z-4),(x-12,z-4)],y-9.5,y+9.5,0,'XZ'),cyl((x,y-10,z),(x,y+10,z),13.5))
    return s.cut(cyl((x,y-20,z),(x,y+20,z),5.1),*[cyl((x+q*13,y-20,z+13),(x+q*13,y+20,z+13),2.6) for q in(1,-1)],*[cyl((x+q*29,y,400),(x+q*29,y,420),4.4) for q in(1,-1)])
@part('exhaust_mount_bolts','Bolts and nuts of the muffler mounts',X,True,'#a9adb0','zinc plated steel','detailed','M8 bolts and nuts as in the BMW parts list '+EXD)
def xmb():
    q=[fuse(*bolt((149.6,2760,383),(1,0,0),13,6,30)),fuse(*bolt((121.9,2760,383),(-1,0,0),13,7)),fuse(*bolt((351,2993.5,386),(0,-1,0),13,6,30)),fuse(*bolt((351,3019.6,386),(0,1,0),13,6))]
    q[1]=q[1].cut(cyl((100,2760,383),(200,2760,383),4.65)); q[3]=q[3].cut(cyl((351,2980,386),(351,3040,386),4.65))
    q+=[fuse(*bolt((132,y,402.3),(0,0,-1),13,6)) for y in(2726,2794)]+[fuse(*bolt((x,3009.5,408.3),(0,0,-1),13,6)).cut(cyl((x,3009.5,390),(x,3009.5,412),4.05)) for x in(322,380)]
    return group(*q)
many('exhaust_mount_bolts',8)
SC="shape and place from two phone scans of this car, good to about 1 cm"
@part('exhaust_rear_pipe','Exhaust rear pipe',X,True,'#8b8983',E1,'detailed','path past the axle from two phone scans of this car, good to about 2 cm; front end '+TR)
def rp():
    P=[(47,1920.5,170),(56,2050,156),(128,2132,134),(208,2206,126),(247,2300,126),(252,2400,140),(244,2480,167),(230,2550,205),(224,2618,238)]
    return fuse(tube(P,R,[90,80,110,140,200,200,200]),weld((244.2,2478,166.2),(242.4,2487,171.1),34.4),rflange(1,1912,1920)).cut(reso(1),mu())
# muffler section: an oval leaning outboard side down, fitted to the scans' cross-sections between Y 2720 and 2990
OV=dict(cx=268.,cz=289.,a=151.,b=109.,t=-.35,n=1.9)
low=lambda z:z-5*math.log1p(math.exp((z-392)/5))      # the hidden top stays under the cross member at Z 398
def oval(y,d=0):
    q=np.linspace(0,2*np.pi,36,endpoint=False); e=2/OV['n']; u=(OV['a']+d)*np.sign(np.cos(q))*np.abs(np.cos(q))**e; w=(OV['b']+d)*np.sign(np.sin(q))*np.abs(np.sin(q))**e; c,s=math.cos(OV['t']),math.sin(OV['t'])
    return Wire.assembleEdges([Edge.makeSpline([V(OV['cx']+i*c-j*s,y,low(OV['cz']+i*s+j*c)) for i,j in zip(u,w)],periodic=True)])
TP=((280,'inner'),(354,'outer')); TZ=265.  # with the body: side and rear photos of a 1999 M Coupe put the tips level with the bumper's lower edge, about 25 mm above the scans of a lowered car
@part('muffler','Rear muffler',X,True,'#8d8b87',E1,'detailed',SC+'; the top is hidden and assumed to mirror the bottom')
def mu():
    L=lambda *p:loft([oval(y,d) for y,d in p])
    s=[L((2642,0),(3034,0)),L((2636,4),(2646,4)),L((3030,4),(3050,4)),L((2629,-24),(2637,-5))]
    o=fuse(*s).cut(L((3038,-9),(3051,-5)))                                   # dished end cap inside its rim
    rib=loft([Wire.makePolygon([V(*p) for p in q],close=True) for q in([(150,3037,344),(226,3037,322),(196,3037,218)],[(166,3045,332),(210,3045,318),(192,3045,254)])])   # pressed rib, inboard side
    s=[o,rib]
    s+=[cyl((x,3020,TZ),(x,3066,TZ),30.6) for x,_ in TP]+[cyl((x,3036,TZ),(x,3049,TZ),36.4) for x,_ in TP]+[cyl((224,2612,234),(223,2634,244),36)]
    s+=[poly([(2744,367),(2776,367),(2772,398),(2748,398)],145.5,149.5,0,'YZ').cut(cyl((140,2760,383),(155,2760,383),5.2)),poly([(332,367),(370,367),(366,401),(336,401)],2993.6,2997.6,0,'XZ').cut(cyl((351,2990,386),(351,3000,386),5.2))]   # lugs for the two rubber mounts
    return fuse(*s)
for _x,_n in TP:
    part('exhaust_tip_'+_n,f'Exhaust tip, {_n}',X,True,'#b8bcc2',E1,'detailed',SC,'exhaust_tips' if _n=='inner' else 'exhaust_tips_outer')(lambda x=_x: lathe([(31.,3049),(34.,3049),(34.,3190),(35.2,3192.5),(35.6,3196),(34.6,3199),(32.8,3200),(31.,3198.5)],(x,0,TZ),'y'))
