from lib import *
from chassis import TR,ST,CP,LP,OV
from quilt import quilt
FL=172.      # underside of the cabin floor: photos 165 to 170, the owner's console scan 176 (28 mm lower than before 2026-12-29)
B='Underbody'; HI='plan position from the photos, heights and thickness estimated'
SM='zinc-coated steel sheet'
def hump(d):
    """hollow space under the pan: centre tunnel and the pocket for the front pipes; d grows it by the sheet thickness"""
    import tunnel
    t=tunnel.body(9-d,559-(0 if d else 4),1870+(0 if d else 4),160. if d else 150.)          # sloped sides from two scans of the console, d=2 is the outside of the steel
    R_=lambda cx,y,top,w,r=30,zb=105.: rrect(cx,y,(top+d-zb+d)/2+zb-d,w+2*d,top-zb+2*d,r)      # top: underside of the steel
    e=0 if d else 4; lo=lambda *q: loft(list(q))
    # over the front pipes, 12 to 15 mm above them and falling with them (two photos through the open doors: steel near Z 225 to 232 from Y 700 to 1000); flat floor again from Y 1160
    p=lo(R_(-262,558-e,240.1+.05*e,190),R_(-262,1010,217.5,190),R_(-250,1160,181.5,170))
    # recess for the fuel filter, driver's side: level to behind the filter's body, down to the floor by Y 1165 (mat lock at Y 1201 in the same photos)
    f=lo(R_(291,845-e-d,207,80,24,137.),R_(291,1142,207,80,24,137.),R_(291,1165,181.5,80,20,137.))
    p2=p.fuse(f); return [t,p2]
TOPH=[(460,2200,4.8,1),(460,2260,5.2,1),(460,2330,7.2,1),(404,2470,12.1,.6),(404,2560,14.5,1.1667),(340,2520,10.5,2.154)]
HOLES=[(512,1161,26),(546,819,34),(398,1735,21),(474,1822,12),(326,1768,16)]   # drain and paint holes seen in the lift photos, with their plugs in small.py
@part('floor_pan','Floor pan with transmission tunnel',B,False,'#b5a44c',SM,'detailed',TR+' for the outline; tunnel height at the shifter from a phone scan of this car; jack points and rear axle mounts from '+CP+'; '+HI,'floor')
def fl():
    z=FL; k=2; h=10.      # h: the strip beside the tunnel, where the lines and heat shields run, lies higher
    pr=[(700,z),(358,z),(350,z+h),(-350,z+h),(-358,z),(-700,z)]; s=[poly(pr+[(x,q+k) for x,q in pr[::-1]],690,1826,0,'XZ')]
    s+=[poly([(560,410),(563,411),(694,z+2),(691,z+.2)],-600,600,0,'YZ')]
    s+=[poly([(1824,z),(1826,z),(1838,z+24),(1844,436),(1842,436),(1836,z+24.4)],-690,690,0,'YZ').intersect(box(-560,1800,100,560,1900,500)),box(-560,1842,434,560,2400,436),box(-545,2399,434,545,3000,436),box(-470,2998,434,470,3102,436),poly([(3100,434),(3152,448),(3164,538),(3162,538),(3150.2,449.6),(3100,436)],-440,440,0,'YZ')]
    t0,p0=hump(0); t2,p2=hump(k); low=box(-900,0,0,900,3100,z+h+.6)
    front=box(-335,300,100,335,560.5,600); back=box(-320,1845.5,100,320,1890,433.6)
    import tunnel; t2s=tunnel.body(8,1290,1780,160.); tm=tunnel.body(8,555,1874,160.);      # middle of the sheet: pieces that join the tunnel end inside it, never on one of its faces
    sh=[t2.cut(t0).cut(p0).cut(low).cut(front).cut(box(-320,1845.5,100,320,1890,600)),p2.cut(p0).cut(t0).cut(low).cut(front)]
    flat=[q.cut(t0).cut(p0).cut(back) if q.BoundingBox().ymin<1850 and q.BoundingBox().zmin<430 else q for q in s]
    o=flat[0]
    tun=sh.pop(0); TC[:]=[p0,low,front,box(-320,1845.5,100,320,1890,600)]; TA[:]=[]      # the tunnel's own sheet joins at the end: its many-pointed surface makes every step slow
    for q in flat[1:]+sh: o=o.fuse(q)
    # floor beside the tank halves: the left half of the tank is narrower (lift photos)
    for q in(box(470,1824,z,690,1912,z+k),box(470,1826,z,472,1912,435),box(470,1910,z,690,1912,435),box(-690,1824,z,-556,1912,z+k),box(-558,1826,z,-556,1912,435),box(-690,1910,z,-556,1912,435)): o=o.fuse(q)
    o=o.cut(box(472.01,1820,z+k,560,1909.9,433.9),box(-556,1820,z+k,-558.01,1909.9,433.9) if 0 else box(-560.1,1820,z+k,-558.01,1909.9,433.9),box(472.01,1820,z+k,690,1900,z+40),box(-690,1820,z+k,-558.01,1900,z+40))
    c_=[box(-252,1826.1,100,252,1845,212)]; o=o.cut(*c_); tun=tun.cut(*c_); TC.extend(c_)   # room for the exhaust shields where they flare at the tank
    # recess in the cargo floor so the console's storage box clears it: top at Z 411 back to Y 1960 (box depth from the phone scan)
    c_=[box(-131,1815,407,131,1960,440)]; o=o.cut(*c_); tun=tun.cut(*c_); TC.extend(c_)
    # behind the seats one sloped wall runs from the floor up to the front edge of the cargo shelf (Z 622, Y 2090 in photos of this car); the tank stands behind it
    KW=.6477; YW=lambda z:1842+(z-232)*KW; TOPW=604.
    ws=lambda x0,x1,z0=232:poly([(YW(z0),z0),(YW(z0)+2.4,z0),(YW(TOPW)+2.4,TOPW),(YW(TOPW),TOPW)] if z0>232 else [(1836.4,230),(1844.4,230),(1845,232),(YW(TOPW)+2.4,TOPW),(YW(TOPW),TOPW),(1842,232.6),(1836.4,232.6)],x0,x1,0,'YZ')
    behind=poly([(1846,232),(YW(700)+2.4,700),(2160,700),(2160,232)],-560,560,0,'YZ')      # open space for the tank
    cab=poly([(1700,232),(YW(232),232),(YW(700),700),(1700,700)],-560,560,0,'YZ').cut(box(-133,1700,200,133,2100,407))
    old=lambda x0,x1:poly([(1839.3,320),(1841.3,319.5),(2013.4,434),(2012,436)],x0,x1,0,'YZ').intersect(box(-900,1910,0,900,2100,600))      # outer corners over the axle carrier mounts, lower
    keep=box(-560,2010,400,-540,2160,437).fuse(box(540,2010,400,560,2160,437))
    out=o.intersect(box(-560,1825,433,560,2160,437)).intersect(keep)
    o=o.cut(poly([(1780,330),(1840.05,322),(2012,436),(2012,520),(1780,520)],560,700,0,'YZ'),poly([(1780,330),(1840.05,322),(2012,436),(2012,520),(1780,520)],-700,-560,0,'YZ'))
    c_=[box(-558,1830,233,-131,2160,700),box(131,1830,233,472.5,2160,700),box(472,1830,335.5,558,2160,700),box(-134,1962,234,134,2160,700)]; o=o.cut(*c_); tun=tun.cut(*c_); TC.extend(c_)
    xz=lambda P,y0,y1:poly(P,y0,y1,0,'XZ'); fr=poly([(1700,100),(YW(100)+1.2,100),(YW(700)+1.2,700),(1700,700)],-300,300,0,'YZ')      # end of the tunnel: roof at Z 407, shoulders slanted so the seat backs clear them
    c_=[box(-133.5,1836,407.01,133.5,2160,700),*[xz([(q*134.5,350),(q*134.5,409),(q*108,409)],1836,2160) for q in(1,-1)]]; o=o.cut(*c_); tun=tun.cut(*c_); TC.extend(c_)
    end=xz([(-133,231),(-133,351),(-108,407),(108,407),(133,351),(133,231)],1838,2060).cut(xz([(-131,200),(-131,350.6),(-106.7,405),(106.7,405),(131,350.6),(131,200)],1800,2100)).intersect(fr)
    o=o.fuse(ws(-560,-131)).fuse(ws(131,472)).fuse(ws(471,560,334)).fuse(ws(-133.5,133.5,340).cut(xz([(-132,300),(-132,350.8),(-107.4,406),(107.4,406),(132,350.8),(132,300)],1800,2100))).fuse(poly([(1840,220),(1910.6,220),(1910.6,336),(1908.4,336),(1842.5,232)],470,472,0,'YZ')).fuse(poly([(1840,220),(1910.6,220),(1910.6,336),(1908.4,336),(1842.5,232)],-558,-556,0,'YZ'))
    tun=tun.fuse(end); TA.append((end,0))
    for q in((558,690),(-690,-558)): o=o.fuse(old(*q))
    for q in(558.9,-560.9): o=o.fuse(poly([(1910.7,336.4),(1910.7,366.7),(1944.2,388.7)],q,q+2,0,'YZ')).fuse(poly([(1943.2,388),(2012.3,433.9),(2012.4,434.9),(2159.3,434.9),(2159.3,480),(2209.3,480),(2209.3,603.2),(2083.6,603.2)],q,q+2,0,'YZ'))
    o=o.fuse(poly([(-544,435),(544,435),(544,475),(560.2,475),(560.2,602.6),(-560.2,602.6),(-560.2,475),(-544,475)],2207.2,2209.2,0,'XZ'))      # upright sheet behind the tank, up to the shelf (estimated)
    n=(0,-1/math.hypot(1,KW),KW/math.hypot(1,KW)); zc=425.; hole=W(cq.Plane((-300,YW(zc),zc),(1,0,0),n)).ellipse(88,104).extrude(20,both=True).val()
    o=o.cut(hole)      # oval opening to the fuel pump behind the passenger seat (BMW repair manual, group 16)
    for k in(1,-1): e_=box(min(k*160,k*240),1000,245.3,max(k*160,k*240),1040,247.8).cut(cyl((k*182,1022,240),(k*182,1022,250),5)); tun=tun.fuse(e_.intersect(t2)); TA.append((e_,1))       # welded ears the gearbox crossmember bolts to
    # pressed step in the foot of the tunnel for the seat's inner rail and its front foot (rail X 149 to 195, Y 1302 to 1766 in the interior set; shape estimated)
    for q in(1,-1):
        X=lambda u,w:(min(q*u,q*w),max(q*u,q*w)); bx=lambda u,w,y0,y1,z0,z1:box(X(u,w)[0],y0,z0,X(u,w)[1],y1,z1)
        c_=bx(146.5,206,1296,1772,184.35,250); o=o.cut(c_); tun=tun.cut(c_); TC.append(c_); e_=bx(144.3,206.7,1293.8,1774.2,181.4,251).cut(bx(146.6,215,1296.1,1771.9,184.3,260)); tun=tun.fuse(e_.intersect(t2s)); TA.append((e_,1))
    c_=[cyl((-1,1308,380),(-1,1308,490),62.5)]; o=o.cut(*c_); tun=tun.cut(*c_); TC.extend(c_)   # round opening for the shifter, 125 mm in the console scan
    # pressed panels and beads as in the lift photos, plug holes, seam flange under the sills
    r=[]
    for q in(1,-1):
        X=lambda a,b:(min(q*a,q*b),max(q*a,q*b)); M=lambda P:[(q*x,y) for x,y in P]
        a,b=X(697.6,700); r.append(box(a,694,z-14,b,1812,z+1))                                                        # pinch flange
        for y in range(720,1800,30): r.append(cyl((q*692,y,z-.7),(q*692,y,z+1),3))                                      # spot welds
        # pressings traced from photo u79 (right half) and lift photo 129, 3 mm deep
        r.append(tryfil(poly(M([(440,1700),(575,1718),(585,1584),(418,1580)]),z-3,z+1,10),2.4,lambda w:w.faces('<Z').edges()))       # field ahead of the rear plug
        r.append(tryfil(poly(M([(488,1190),(598,1166),(626,896),(502,934)]),z-3,z+1,10),2.4,lambda w:w.faces('<Z').edges()))          # field round the middle plug
        r.append(tryfil(poly(M([(500,868),(592,862),(634,716),(520,690)]),z-3,z+1,10),2.4,lambda w:w.faces('<Z').edges()))            # field round the front plug
        for (x0,y0),(x1,y1),w in(((552,1517),(629,1441),9),((500,1463),(622,1342),9),((506,1395),(630,1267),9),((640,1755),(652,1308),10),((632,1215),(652,857),7),((430,1562),(600,1550),9),((444,1741),(626,1755),8)):
            d=np.array((x1-x0,y1-y0),float); L=np.hypot(*d); r.append(tryfil(W('XY',origin=(q*(x0+x1)/2,(y0+y1)/2,z-3.4)).transformed(rotate=(0,0,math.degrees(math.atan2(d[1],q*d[0])))).slot2D(L,w).extrude(4.4).val(),2.2,lambda e:e.faces('<Z').edges()))
        r.append(tryfil(poly(M([(424,1824),(486,1822),(508,1748),(434,1748)]),z-4,z+1,8),2.6,lambda w:w.faces('<Z').edges()))         # raised pad by the tank
    for x,y in((-304,1742),(-312,1662)): r.append(cyl((x,y,z+h-3),(x,y,z+h+1),17,19))                                                 # two dimples on the right
    for q in(1,-1): r+=[box(min(q*540,q*668),1956,433,max(q*540,q*668),2062,436),ring((q*612,2009,335),(q*612,2009,435),38,14)]   # rear axle carrier mounts
    r+=[box(-560,2160,429.3,560,2190,435,2),box(-440,3026,398,440,3092,435,6,'|X')]   # cross member at the tail, underside at Z 398 in both scans
    o=o.cut(box(-104,2669,425,108,3008,445))   # opening for the battery well; size from the cargo area redrawn in the car model, 31 December
    for q in r: o=o.fuse(q)
    for q in(1,-1): o=o.cut(*[cyl((q*x,y,z-12),(q*x,y,z+14),d/2) for x,y,d in HOLES],*[cyl((q*x,y,430),(q*x,y,440),r) if a==1 else cq.Solid.extrudeLinear(Wire.makeEllipse(max(r,r*a),min(r,r*a),V(q*x,y,430),V(0,0,1),V(1,0,0) if a<1 else V(0,1,0)),[],V(0,0,10)) for x,y,r,a in TOPH])
    o=o.cut(cyl((-230,2440,430),(-230,2440,440),53))
    for q in(1,-1): o=o.cut(cyl((q*531.3,2488.3,400),(q*531.3,2488.3,470),36),box(min(q*545,q*620),2110,400,max(q*545,q*620),2399,470))
    o=o.cut(box(-64.5,1650,345,64.5,1850,420))      # a strip of the old end wall that would cross the handbrake's tray
    FLOOR[:]=[o,tun,list(TC),list(TA)]; return group(*sorted(o.Solids(),key=lambda q:-q.Volume()),(lambda q:q if q.isValid() else q.fix())(under_console(tun)))      # floor and tunnel are two sheets welded together; the mesh file joins them
many('floor_pan',2)
FLOOR=[]; TC=[]; TA=[]      # floor and bare tunnel, kept for the mesh
def rpoly(P,r,d,z0,z1):
    w=cq.Wire.makePolygon([V(x,y,0) for x,y in P],close=True); w=w.fillet2D(r,w.Vertices())
    return (w.offset2D(d,'intersection')[0] if d else w).translate(V(0,0,z0))
def under_console(o,A=lambda s:s):
    """airbag unit's pad, sunk tray of the handbrake, pockets for the console's side walls: shapes taken over from the car model (tunnelsteel.py, 1 January)"""
    import tunnel
    B_=getattr(A,'body',tunnel.body); t7,t9=B_(6.8,960,1846.,200.),B_(9.2,958,1848.,198.)      # 0.2 mm proud of the sheet, so no two faces coincide
   
    # level pad for the airbag unit, top at Z 457.5
    a,b,c,d=-87.4,85.4,1011.6,1147.4; w=A(box(a,c,420,b,d,505)).cut(box(a+1.4,c+1.4,410,b-1.4,d-1.4,510))
    o=o.cut(box(a+.7,c+.7,440,b-.7,d-.7,505)).fuse(box(a,c,456,b,d,457.5),w.intersect(t7).cut(box(-300,900,300,300,1200,456.01)),w.cut(t9).cut(box(-300,900,457.49,300,1200,520)))
    # sunk tray: floor falls from Z 359 to 340, walls lean 7 mm
    T=[(-66,1655),(66,1655),(69,1760),(69,1800),(62,1874),(-58,1874),(-66,1800)]; from scipy.interpolate import PchipInterpolator as P_; f_=P_([1600,1670,1690,1740,1790,1870,1900],[358.6,358.6,357.5,345,340,340,340]); F=[(float(y),float(f_(y)+tunnel.rise([(0.,y,f_(y))])[0])) for y in(1600,1640,1670,1680,1690,1700,1710,1720,1730,1740,1750,1760,1775,1790,1810,1840,1870,1900)]
    def well(g):
        k=7/95.; lo=rpoly(T,22,g-7-15*k,330,0); hi=rpoly(T,22,g+25*k,465,0)
        q=cq.Solid.makeLoft([lo,hi],True); q=q if q.Volume()>0 else Solid(q.wrapped.Reversed())
        e=[cq.Edge.makeSpline([V(-100,y,z-g) for y,z in F],tangents=[V(0,1,0),V(0,1,0)]),cq.Edge.makeLine(V(-100,1900,340-g),V(-100,1900,300)),cq.Edge.makeLine(V(-100,1900,300),V(-100,1600,300)),cq.Edge.makeLine(V(-100,1600,300),V(-100,1600,358.6-g))]
        return q.cut(cq.Solid.extrudeLinear(cq.Wire.assembleEdges(e),[],V(200,0,0)))
    cav,tub,mid=well(0),well(1.5),well(.75); roof=poly([(-120,231),(-120,350),(-107,407.2),(107,407.2),(120,350),(120,231)],1845.5,1890,0,'XZ')
    bowl=A(tub).cut(cav); o=o.cut(mid).fuse(bowl.intersect(t7),bowl.intersect(roof))
    # narrow pockets where the lower edges of the console's side walls pass the crossmember behind the seats (estimated)
    for x0,x1 in((-94.,-80.),(91.,102.)): o=o.cut(box(x0-1.3,1834.7,361,x1+1.3,1954.3,420)).fuse(A(box(x0-1.3,1834.7,361,x1+1.3,1954.3,407)).cut(box(x0,1836,362.3,x1,1953,420)))
    for h in TRAYH: o=o.cut(h)
    return max(o.Solids(),key=lambda q:q.Volume())
TRAYH=[cyl((-4,1686,345),(-4,1686,372),7),cyl((-15,1849,330),(-15,1849,350),7.4)]      # drain and cable holes of the tray
RC=[(377.5,-530),(377.5,-500),(395,-100),(395,200),(404,600),(408,1000),(400,1534)]   # rail centre: BMW points A, O and P, then the photos
def plan(w,w2=None): return poly([(x-w,y) for x,y in RC]+[(x+(w2 or w),y) for x,y in RC[::-1]],100,360)
@part('frame_rail_front','Front frame rail, part under the floor',B,True,'#b3a552',SM+', painted, dusty','detailed','widths from '+CP+'; '+OV)
def fr():
    s=poly([(560,176),(560,142),(900,142),(985,143.5),(985,FL-.2),(690,FL-.2),(640,214),(560,300)],330,470,0,'YZ').intersect(plan(37)); s=tryfil(s,6,lambda w:w.edges('|Y').edges('<Z'))
    s=fuse(s,poly([(695,FL-2.6),(985,FL-2.6),(985,FL-.2),(695,FL-.2)],330,480,0,'YZ').intersect(plan(39,50)))      # welded side flanges
    h=[cyl((404,y,120),(404,y,143.2+q),r) for y,r,q in((620,10.6,6),(720,7,6),(820,9,6))]
    return max(s.cut(*h,box(300,-600,50,500,575.4,400)).Solids(),key=lambda q:q.Volume())      # ahead of Y 575 the engine bay set has the rail
@part('floor_rail','Floor rail',B,True,'#b3a552',SM+', painted, dusty','detailed',OV)
def fl2():
    # runs on straight behind the front rail and ends in an open step at Y 1534
    s=poly([(985.4,FL-.2),(985.4,143.5),(1150,146),(1534,157),(1534,FL-.2)],330,470,0,'YZ').intersect(plan(37)); s=tryfil(s,5,lambda w:w.edges('|Y').edges('<Z') if 0 else w.edges('<Z').edges('not |X') if 0 else w.faces('<Z').edges('not |X'))
    s=fuse(s,poly([(985.4,FL-2.6),(1530,FL-2.6),(1530,FL-.2),(985.4,FL-.2)],330,480,0,'YZ').intersect(plan(39,50)))
    s=s.cut(poly([(1440,FL-2.8),(1440,154.5),(1540,157.8),(1540,FL-2.8)],330,480,0,'YZ').intersect(plan(34.5)))      # hollow, open at the end
    return s.cut(*[cyl((x,y,130),(x,y,FL-3),r) for x,y,r in((420,1155,5),(420,1403,5),(400,1070,6),(394,1496,4.5))])
RD='outline, edges, screws and holes measured in a photo of a dark red 1999 M Coupe from below, good to about 15 mm; '
@part('undertray_front','Front undertray',B,False,'#1f2124','plastic','detailed',RD+'rear edge and tabs also in a photo of a 1999 M roadster')
def ut():
    t=3; pr=[(-228,158),(-262,152),(-335,152),(-430,158),(-520,166),(-555,170),(-604,177)]; F=[(-330,-262),(-318,-240),(-300,-228),(300,-228),(318,-240),(352,-252),(366,-286),(372,-330),(384,-428),(356,-452),(352,-500),(368,-520),(364,-552),(327,-580),(322,-604),(-322,-604),(-327,-580),(-364,-552),(-368,-520),(-352,-500),(-356,-452),(-384,-428),(-372,-330),(-366,-286)]
    sh=lambda a,b:poly([(y,z+a) for y,z in pr]+[(y+.4,z+b) for y,z in pr[::-1]],-400,400,0,'YZ')
    out=lambda d:poly([(-274+d,-200),(274-d,-200),(292-d,-347),(312-d,-560),(316-d,-640),(-316+d,-640),(-312+d,-560),(-292+d,-347)],60,300)
    # side flanges 7 mm above the long middle field, joined by its edge
    s=[sh(7,7+t).intersect(poly(F,60,300)).cut(out(t)),sh(0,7+t).intersect(out(0)).cut(sh(t,40).intersect(out(t)))]
    s=[q.intersect(box(-400,-604,60,400,-228,300)) for q in s]
    for x in(-303,-8,222): s.append(box(x-20,-240,162.4,x+20,-215,165.4)); s.append(box(x-20,-240,158,x+20,-236.5,165))
    # clearance pressed upward near the right rear corner
    d=Solid.makeCone(62,30,20,V(-205,-262,150),V(0,0,1)); e=Solid.makeCone(59,27.5,18.4,V(-205,-262,148.6),V(0,0,1)); w=box(-300,-400,60,0,-228,300)
    s=fuse(*s).cut(d.intersect(w)).fuse(d.cut(e).intersect(w).intersect(box(-300,-400,152.2,0,-228,300)))
    for k in(1,-1): s=s.fuse(box(k*334-9,-476,167,k*334+9,-458,173,1.5))                     # small square clips
    s=s.cut(*[cyl((x,-231,150),(x,-231,175),5) for x in(-303,-8,222)],*[cyl((k*209,-503,150),(k*209,-503,215),6) for k in(1,-1)],*[cyl((k*x,y,140),(k*x,y,215),3.2) for k in(1,-1) for x,y in UTS])
    return max(s.Solids(),key=lambda q:q.Volume())
UTS=[(356,-296),(374,-422),(338,-488)]
def shell(xi,xo,r,ro,t,lip):
    """pressed wheel arch about the axle: inner wall, rounded into the tread cover, with a turned lip at the outer edge; ro is the corner radius"""
    c=ro*(1-math.sqrt(.5))
    w=W('XZ').moveTo(xi,r-120).lineTo(xi,r-ro).threePointArc((xi+c,r-c),(xi+ro,r)).lineTo(xo,r).lineTo(xo,r+lip).lineTo(xo-t,r+lip).lineTo(xo-t,r+t).lineTo(xi+ro,r+t).threePointArc((xi+c-t*.7071,r-c+t*.7071),(xi-t,r-ro)).lineTo(xi-t,r-120).close()
    return w.revolve(360,(0,0,0),(1,0,0)).val()
def ribs(xi,xo,r,A,w=26,h=3.4,t=2.4):
    """hollow swages running across the tread cover"""
    o,c=[],[]
    for a in A:
        k=lambda x0,x1,r0,r1,b:box(x0,-b,r0,x1,b,r1,min(3,b*.4)).rotate(V(0,0,0),V(1,0,0),a)
        o.append(k(xi,xo,r-5,r+t+h,w/2)); c.append(k(xi+3,xo-3,r-20,r+h,w/2-t))
    return o,c
def arch(y,z,xi,xo,r,ro,t,lip,A,cuts,add=()):
    s=shell(xi,xo,r,ro,t,lip); o,c=ribs(xi+ro+6,xo-14,r,A,t=t); s=fuse(s,*o).cut(*c).cut(cyl((xi-9,0,0),(xo+9,0,0),r-119.9)).translate(V(0,y,z))
    s=s.cut(*cuts); return max(s.Solids(),key=lambda q:q.Volume())
@part('arch_liner_front','Front wheel arch liner',B,True,'#26282b','plastic','detailed','fitted around the published tire size; ribs, corner radius and the closing panel behind the wheel from the lift photos','wheel_well_front')
def alf():
    y,z=0,318; xi,xo,r=472,735,345
    c=[box(0,-700,-200,1000,700,205),box(xi-10,-190,100,xi+34,190,560),box(xi-10,-62,540,618,140,700),box(xi-10,-400,100,xi+20,-190,300),box(xi-10,-300,512,546,-90,700),box(xi-10,-402,295,xi+27,-283,462)]   # the last one clears the horn
    c.append(box(0,-700,204,1000,-240,302))                        # the lower front wall is its own shape, below
    s=arch(y,z,xi,xo,r,34,2.5,12,range(-75,80,25),c)
    # lower front wall: opens forward and inward down to the bumper's inner edge and ends in an eye beside the frame rail (dark red 1999 M Coupe from below)
    A_=[(474,-196),(474,-246),(475,-316),(484,-334),(506,-344.8),(554,-344.8),(602,-344.8),(735,-344.8)]; B2=[(392,-212),(394,-284),(413,-314),(446,-358),(497,-394),(550,-418),(600,-425),(735,-425)]
    def ring_(P,z0,d=2.6):
        P=np.array(P,float); o=[]
        for n in range(len(P)):
            a=P[max(n-1,0)]; b=P[min(n+1,len(P)-1)]; u=(b-a)/np.linalg.norm(b-a); o.append(P[n]+np.array([u[1],-u[0]])*d)
        return Wire.makePolygon([V(x,yy,z0) for x,yy in list(P)+o[::-1]],close=True)
    def fine(A,B,n=30):     # evenly spaced pairs of points on two smooth curves that share one parameter, so that the wall does not twist into facets
        from scipy.interpolate import PchipInterpolator as Pc
        A,B=np.array(A,float),np.array(B,float); t=np.r_[0,np.cumsum((np.hypot(*np.diff(A,axis=0).T)+np.hypot(*np.diff(B,axis=0).T))/2)]; u=np.linspace(0,t[-1],n)
        return [np.c_[Pc(t,P[:,0])(u),Pc(t,P[:,1])(u)] for P in(A,B)]
    A_,B2=fine(A_,B2)
    fw=Solid.makeLoft([ring_(A_,304),ring_(B2,201)],True); fw=fw if fw.Volume()>0 else Solid(fw.wrapped.Reversed())
    fw=fuse(fw,ring((392,-291,199),(392,-291,203.5),15,8.2),box(392,-300,200,416,-284,203,1)).cut(box(483,-460,228,514,-300,316,3))   # rectangular slot, about 31 by 88 mm
    # closing panel from the back of the arch to the front edge of the floor, with the two dents of the photos
    yb=math.sqrt(345**2-(318-206)**2); P=[(yb-1,206),(yb+30,196),(yb+120,180),(690,168.4),(690,171),(yb+120,182.6),(yb+31,198.6),(yb+.8,208.4)]
    q=poly(P,452,694,0,'YZ')
    d=[]
    for x0,x1,y0,y1 in((478,556,430,520),(590,668,430,520)): d.append(((x0+x1)/2,(y0+y1)/2,(x1-x0)/2,(y1-y0)/2))
    for cx,cy,a,b in d:
        f=lambda k,z0,z1:Solid.makeLoft([Wire.makeEllipse(a*k,b*k,V(cx,cy,z0),V(0,0,1),V(1,0,0)) if a>=b else Wire.makeEllipse(b*k,a*k,V(cx,cy,z0),V(0,0,1),V(0,1,0)),(Wire.makeEllipse(a*k*.7,b*k*.7,V(cx,cy,z1),V(0,0,1),V(1,0,0)) if a>=b else Wire.makeEllipse(b*k*.7,a*k*.7,V(cx,cy,z1),V(0,0,1),V(0,1,0)))],True)
        q=q.cut(f(.97,190,206) if 0 else Solid.makeLoft([Wire.makeEllipse(max(a,b),min(a,b),V(cx,cy,z0),V(0,0,1),V(1,0,0) if a>=b else V(0,1,0)) for z0 in(170,195)],True)).fuse(Solid.makeLoft([Wire.makeEllipse(max(a,b)*m+1.2,min(a,b)*m+1.2,V(cx,cy,z0),V(0,0,1),V(1,0,0) if a>=b else V(0,1,0)) for z0,m in((180.6,1),(199,.72))],True).cut(Solid.makeLoft([Wire.makeEllipse(max(a,b)*m-1.2,min(a,b)*m-1.2,V(cx,cy,z0),V(0,0,1),V(1,0,0) if a>=b else V(0,1,0)) for z0,m in((178,1.02),(196.6,.72))],True)))
    # crowned outer band over the tire, seen with the hood open in two photos of the car: lower lip X 812 r 345; the upper edge follows the inner
    # fender sheet, an arc round Y 3.9 Z 207.4 with radius 485.4 at X 717 to 729 (engine bay set, from two solved photos), 2 mm under it
    cr=lambda r,yy:318+math.sqrt(r*r-yy*yy); ar=lambda yy:207.4+math.sqrt(483.2**2-(yy-3.9)**2)
    def sec(yy,web=0):
        a5,a2,u=cr(343.5,yy),cr(352,yy),ar(yy); T=[(814,a5),(811,a5+5),(803,a2+2),(785,.62*a2+.38*u+4),(762,.3*a2+.7*u+3),(738,.08*a2+.92*u+1),(716,u),(702,u)]
        k=2.4/math.cos(math.atan(yy/math.sqrt(352**2-yy*yy))*.8); B_=[(x-(1.6 if n<2 else 0),z-k) for n,(x,z) in enumerate(T)]
        P=T+B_[::-1] if not web else [(732.4,cr(343.6,yy)),(735,cr(343.6,yy)),(735,.08*a2+.92*u-k*.4),(732.4,.08*a2+.92*u-k*.4)]
        return Wire.makePolygon([V(x,yy,z) for x,z in P],close=True)
    YS=[-285,-265,-235,-195,-150,-100,-50,0,50,100,150,195,235,265,285]
    B_=[Solid.makeLoft([sec(v,w) for v in YS],True) for w in(0,1)]; B_=[b if b.Volume()>0 else Solid(b.wrapped.Reversed()) for b in B_]
    # outer closing pieces: from the tread cover out to the painted arch edge, all the way down behind the wheel (black 1999 M Coupe on a lift, dark red one from below)
    cy=lambda z:math.sqrt(346.2**2-(z-318)**2)
    def side(zz,ex,ey,sg):
        w=[]
        for z in zz:
            a=np.array((731.,cy(z))); b=np.array((np.interp(z,*ex),np.interp(z,*ey))); m=(a+b)/2+np.array((0,3.)); T=[a,(a*2+m*2)/4,m,(m*2+b*2)/4,b]; d=np.array((0,2.4))
            w.append(Wire.makePolygon([V(float(x),sg*float(y),float(z)) for x,y in T+[t+d for t in T[::-1]]],close=True))
        o=[Solid.makeLoft([w[i],w[i+1]],True) for i in range(len(w)-1)]; return [k if k.Volume()>0 else Solid(k.wrapped.Reversed()) for k in o]
    zr=[205,235,265,295,325,355,385,415,445,475,500,512]; zf_=[304,325,355,385,415,445,475,500,512]
    rear=side(zr,([190,270,310,350,390,430,470,510],[810,802,786,781.6,782.6,788.2,797,795.5]),([190,230,270,310,350,390,430,470,510],[379,378.5,376.5,372,363.5,349.3,331,310.5,286.5]),1)
    front=side(zf_,([310,350,390,430,470,510],[773,785,793,796,797,797]),([310,350,390,430,470,510],[343.2,342.2,337.4,326.6,310,287]),-1)
    def endwall(yy):     # closes the band's end down to the closing piece below it
        a5,a2,u=cr(343.5,yy),cr(352,yy),ar(yy); T=[(812,a5),(803,a2+1),(785,.62*a2+.38*u+3),(762,.3*a2+.7*u+2),(738,.08*a2+.92*u),(716,u-1),(716,500),(795,500)]
        return poly(T,yy-(2.4 if yy>0 else 0),yy+(0 if yy>0 else 2.4),0,'XZ')
    s=fuse(s,q,*B_,fw,*rear,*front,*[endwall(v) for v in(285,-285)])
    cc=cq.importers.importStep('ref_cable_cover.step').val().translate(V(0,0,-10)).mirror('YZ')      # relief under the engine set's front cable cover
    s=s.cut(cc.translate(V(0,0,-1.2)),cc); return max(s.Solids(),key=lambda k:k.Volume())
@part('wheel_house_rear','Rear wheel housing',B,True,'#3a3c3f',SM,'detailed','fitted around the published tire size and the measured cargo walls; pressed the way such housings are made, corner radius and ribs from the lift photos','wheel_well_rear')
def whr():
    y,z=2459,316; xi,xo,r=600,745,344
    return arch(y,z,xi,xo,r,40,2.,6,(-70,-42,-14,14,42,70),[box(0,y-700,-200,1000,y+700,215),box(xi-10,y-400,100,xi+42,y+300,434)])
@part('trunk_well','Battery well under the cargo floor, between the mufflers',B,False,'#a09a80',SM,'detailed','bottom, width and rear end from two phone scans of this car, good to about 1 cm; plate, ribs and drain from lift photos of two 1999 M Coupes')
def tw():
    b=lambda d,z:W('XY',origin=(0,2862,433.05)).rect(200+2*d,296+2*d).workplane(offset=-(433.05-z)).rect(208+2*d,292+2*d).loft(combine=True).val()
    o=tryfil(b(0,241),9,lambda w:w.edges('not(#Z)')); o=tryfil(o,7,lambda w:w.faces('<Z').edges()); s=o.cut(box(-300,2500,433,300,3200,440),b(-3,244))
    r=[loft([rrect_xy(0,2862,56,74,237.5),rrect_xy(0,2862,46,64,234)]) if 0 else box(-19,2837,235,19,2887,246,4,'|Z')]    # square plate with the hole, proud of the bottom
    for i,j in((-1,-1),(1,-1),(-1,1),(1,1)):      # broad ribs that fade out toward the corners
        c=cq.Workplane(cq.Plane(origin=(i*20,2862+j*30,244),xDir=(j*92,-i*60,0),normal=(i*60,j*92,0)))
        r.append(c.polyline([(-13,0),(-7,6.5),(7,6.5),(13,0)]).close().workplane(offset=106).polyline([(-6,0),(-3,3.4),(3,3.4),(6,0)]).close().loft().val())
    lip=box(-112,2700,430,112,3022,433).cut(box(-98,2716,420,98,3008,440)); return fuse(s,*r,lip).cut(cyl((0,2862,230),(0,2862,250),5.5),cyl((45,2744,230),(45,2744,250),10.2))
@part('battery_well_drain','Drain plug of the battery well',B,False,'#1a1b1c','rubber','detailed','lift photos laid over the model; 26 mm rubber plug with a short split nozzle')
def bwd(): return lathe([(0,225),(4.5,225),(6,231),(6,238.6),(13,238.6),(13.5,240.7),(10,240.7),(10,245),(12,247),(8,250),(0,250)],(45,2744,0),'z').cut(box(43.6,2730,220,46.4,2760,236))
@part('heat_shield_muffler','Heat shield over the muffler',B,True,'#b8bab6','aluminum sheet','approximate','not visible in any photo; drawn as a plain beaded sheet that follows the muffler with an 18 mm gap')
def hm():
    from drive import oval,OV
    def pts(d,a0,a1,n=17):
        q=np.radians(np.linspace(a0,a1,n)); e=2/OV['n']; u=(OV['a']+d)*np.sign(np.cos(q))*abs(np.cos(q))**e; w=(OV['b']+d)*np.sign(np.sin(q))*abs(np.sin(q))**e; c,k=math.cos(OV['t']),math.sin(OV['t']); return [(float(OV['cx']+i*c-j*k),float(OV['cz']+i*k+j*c)) for i,j in zip(u,w)]
    def sheet(d,t,y0,y1,a0,a1):
        A,Q=pts(d,a0,a1),pts(d+t,a0,a1)[::-1]; w=W('XZ',origin=(0,y0,0)).moveTo(*A[0]).spline(A[1:],includeCurrent=True).lineTo(*Q[0]).spline(Q[1:],includeCurrent=True).close().extrude(-(y1-y0)); return w.val()
    a=(12,150); s=[sheet(18,1.2,2640,2992,*a)]+[sheet(18.6,2.6,y,y+9,14,148) for y in range(2664,2980,44)]
    for y in(2690,2940): s.append(cyl((250,y,420),(250,y,429),12))
    return fuse(*s).cut(*[cyl((250,y,402),(250,y,442),3.4) for y in(2690,2940)])
AF='embossed aluminum sheet'; Q=OV+'; the dimples are drawn 14 mm apart, about twice the real spacing'; SH='#c4c5c2'
def disc(x,y,z): return [cyl((x,y,z),(x,y,z-2.4),17,18),cyl((x,y,z-2.3),(x,y,z-6),4),*bolt((x,y,z-2.3),(0,0,-1),10,4)]
def shield(st,nu,screws,k=1,e=1,cell=14.):
    s=quilt([(y,[(k*x,z) for x,z in L]) for y,L in st],nu,cell=cell,t=1.,amp=1.5,side=e*k)
    for x,y,z in screws: s=s.fuse(*disc(k*x,y,z))
    return s
@part('heat_shield_tunnel_left','Heat shield over the fuel filter and the lines',B,False,SH,AF,'detailed',Q)
def ht():
    st=[(545,[(262,174),(252,166),(214,165),(192,178),(184,204)]),(640,[(280,174),(268,164),(216,162),(190,174),(180,204)]),(713,[(312,173),(298,160),(224,157),(190,168),(178,204)]),(800,[(338,170),(322,152),(234,147),(194,162),(180,204)]),(880,[(354,169),(338,148),(244,142),(202,160),(184,204)]),(1026,[(356,169),(340,147),(248,141),(204,160),(184,200)]),(1165,[(352,169),(336,148),(248,142),(204,160),(186,186)])]
    st=[(y,[(x+(8 if y>600 and i>1 else 0),z) for i,(x,z) in enumerate(L)]) for y,L in st]
    return shield(st,17,[(322,1008,146.2)],e=-1)
def ST_(y):      # follows the tunnel's sloped side, 8 to 11 mm inside the steel
    from tunnel import WS as TW
    c=lambda x,m:min(x,m) if y>1280 else x      # beside the step for the seat rail
    return [(c(TW(y,182)-9-10,150),170),(c(TW(y,190)-9-10,140),184),(c(TW(y,214)-9-11,140),214),(TW(y,300)-9-10,300),(TW(y,322)-9-10,322)]
def rear(k,xf,xt,xe): return [(1500,[(xf,170),*ST_(1500)]),(1790,[(xf-2,170),*ST_(1790)]),(1840,[(xf+2,168),*ST_(1800)]),(1880,[(xt-22,166),(xt-46,172),(xe+34,214),(xe+4,300),(xe-10,336)]),(1960,[(xt-4,160),(xt-30,168),(xe+32,214),(xe,300),(xe-12,340)]),(2048,[(xt,158),(xt-26,166),(xe+30,214),(xe,300),(xe-14,344)])]
@part('heat_shield_exhaust_left','Heat shield beside the resonators, left',B,False,SH,AF,'detailed',Q)
def he(): return shield(rear(1,208,250,134),17,[(181,1757,169.6)])
@part('heat_shield_exhaust_right','Heat shield beside the resonators, right',B,False,SH,AF,'detailed',Q)
def hr(): return shield(rear(-1,204,190,132),16,[(181,1757,169.6)],-1)
@part('heat_shield_exhaust_top','Heat shield over the resonator pipes',B,False,SH,AF,'detailed',Q+'; seen between the two pipes')
def het(): return quilt([(y,[(-116,331),(-60,346),(60,346),(116,331)]) for y in(1880,2048)],16,cell=14.,t=1.,amp=1.5,side=1)
def mid(y0): return [(y,[(208+8*(y-y0)/(1484-y0),170),*ST_(y)[:-1],(ST_(y)[-2][0]-1,302)]) for y in sorted({*map(float,np.linspace(y0,1484,6)),1262.,1284.})]
@part('heat_shield_exhaust_mid_left','Heat shield beside the catalysts, left',B,False,SH,AF,'detailed',Q)
def hml(): return shield(mid(1200),14,[(186,1430,169.6)])
@part('heat_shield_exhaust_mid_right','Heat shield beside the catalysts, right',B,False,SH,AF,'detailed',Q)
def hmr(): return shield(mid(1262),14,[(186,1430,169.6)],-1)
@part('heat_shield_front_right','Heat shield round the front exhaust pipes',B,False,SH,AF,'detailed',Q+'; upper part behind the pipes partly hidden')
def hfr():
    f=lambda a,b,zt:[(a,170),(a-10,169),(a-11,min(192,zt-22)),(a-17,zt-14),(a-38,zt),(b+10,zt),(b,zt-5)]      # between the pipes and the steel, about 5 mm under it
    return shield([(585,f(366,214,233.2)),(900,f(366,214,217.6)),(1005,f(366,212,212.2)),(1060,f(360,206,200.6))],22,[(361,640,168.6),(361,960,168.6)] if 0 else [],-1)
@part('heat_shield_battery_well','Heat shield between muffler and battery well',B,True,SH,AF,'detailed',Q)
def hbw(): return quilt([(2716,[(111,425),(110.5,300),(110.5,262),(112.5,238)]),(3000,[(111,425),(110.5,300),(110.5,262),(112.5,238)])],14,cell=14.,amp=1.3,side=-1,t=1)
@part('brake_fuel_lines','Brake and fuel lines with clips',B,False,'#4a4c4e','coated steel tube','detailed',OV)
def ln():
    # X at the clip by the tank, at the middle clip, and ahead of it beside the fuel filter
    s=[]; R=(4.2,3.2,4.2,3.2,4.2)
    for i,(a,b,c) in enumerate(((246,268,None),(261,285,None),(276,300,None),(306,322,334),(324,338,345))):
        P=[(b,1200 if c is None else 1190,171),(b,1372,171),((a+b)/2+(i-2),1580,171),(a,1764,170),(a,1806,170)]
        if c: P=[(c,575,166),(c,1130,167)]+P[1:]
        s.append(tube(P,R[i],140))
    s+=[box(228,1786,163,340,1808,180,3),box(228,1783,161,340,1811,164.5,1.2),*bolt((284,1797,161.2),(0,0,-1),12,5)]                     # clamp block by the tank with its plate
    s+=[box(258,1368,164,350,1392,178,3),box(256,1366,162.5,352,1394,165,1)]                                                             # flat middle clip
    for y in(700,1000): s+=[box(328,y-9,160,352,y+9,FL,2)]
    return fuse(*s)
@part('tunnel_insulation','Insulation mat in the tunnel beside the gearbox',B,False,'#17181a','felt','detailed','black mat on the tunnel walls in the photos from below; thickness estimated')
def tin():
    import tunnel
    s=tunnel.shell(11.2,17.,559,1100,200.).cut(box(-400,500,100,400,600,500)).cut(box(-92,1007,455.4,90,1152,520)).cut(box(-300,500,100,300,1200,238),box(-300,500,300,300,700,310) if 0 else box(-400,590,100,-150,700,262))
    return max(s.Solids(),key=lambda q:q.Volume()).cut(*[cyl((k*120,y,300),(k*260,y,300-0),5) for k in(1,-1) for y in(700,960)])
