"""Tool tray with its tools and the jack tray, traced in the owner's straight-down photo 0948 with its solved camera.
Every outline is a list of picture points; straight edges are snapped to true straight lines, corners are true arcs."""
from lib import *
import numpy as np
import json as _j
_C=_j.load(open('overlay-check/cameras/right-rear-corner-3.json'))['cameras']
def ray(v,p):
    """sight line of a picture point (1400 pixel wide picture) with the settled camera, lens terms taken out"""
    c=_C[v]; k=2576/1400; a0,b0=(p[0]*k-c['cx'])/c['f'],(p[1]*k-c['cy'])/c['f']; a,b=a0,b0
    for _ in range(30): r=a*a+b*b; s=1+c['k']*r+c.get('k4',0)*r*r+c.get('k6',0)*r**3; a,b=a0/s,b0/s
    d=np.array([a,b,1.])@np.array(c['R']); return np.array(c['C']),d/np.linalg.norm(d)
SW='stock trunk pieces'; AR='cargo'; D=457.; FZ=436.6; WL=2.4; DM=18.  # deck and foot: between the trunk floor (436) and the floor panel; DM = deepest pocket that fits
SRC="Photo of the owner's car, 30 December 2026 (0948), seen straight from above, solved camera; outlines about 2 mm. Depths estimated"
def q(u,v,z=D,o=(1510,440)):
    a,d=ray('0948',((o[0]+u/1.8)*1400/2576,(o[1]+v/1.8)*1400/2576)); p=a+d*((z-a[2])/d[2]); return p[0],p[1]
OT,OJ=(1510,440),(560,440); SNAP=.016
def tx(pts): return [((x-1510)*1.8,(y-440)*1.8) for x,y in pts]   # the same for the tool tray
def jx(pts): return [((x-560)*1.8,(y-440)*1.8) for x,y in pts]   # full-size picture points of 0948 for the jack tray
def poly(pts,o,z=D):
    P=[list(q(u,v,z,o)) for u,v in pts]; n=len(P)
    # snap nearly axis-parallel edges
    for _ in range(3):
        for i in range(n):
            a,b=P[i],P[(i+1)%n]
            for k in(0,1):
                if abs(a[k]-b[k])<SNAP*abs(a[1-k]-b[1-k]): m=(a[k]+b[k])/2; a[k]=b[k]=m
    return [tuple(np.round(p,2)) for p in P]
def grow(p,e):
    from shapely.geometry import Polygon
    if not e: return p
    return list(Polygon(p).buffer(e,join_style=2).exterior.coords)[:-1]
def growN(p,e): # like grow, for narrow shapes that fall apart or vanish when they shrink
    from shapely.geometry import Polygon
    if not e: return [p]
    g=Polygon(p).buffer(e,join_style=2); g=[g] if g.geom_type=='Polygon' else list(g.geoms); return [list(q.simplify(.01).exterior.coords)[:-1] for q in g if q.area>4]
def prism(p,z0,z1,r=0):
    s=xy(p,z0,z1)
    for k in((r,r*.7,r*.4) if r else ()):
        try:
            w=s.edges('|Z').fillet(k)
            if w.val().isValid(): return w
        except Exception: pass
    return s
def clean(P): # drop corners that do not turn
    o=[]; n=len(P)
    for i in range(n):
        a,b=np.subtract(P[i],P[i-1]),np.subtract(P[(i+1)%n],P[i]); c=abs(a[0]*b[1]-a[1]*b[0])/(np.linalg.norm(a)*np.linalg.norm(b))
        if c>.012: o.append(P[i])
    return o
def off(P,e,r): # outline moved e outward along its edges, and the corner radii that keep the arcs concentric
    n=len(P); P=[np.array(p,float) for p in P]; A=sum(P[i][0]*P[(i+1)%n][1]-P[(i+1)%n][0]*P[i][1] for i in range(n)); g=1 if A>0 else -1; o=[]; R_=[]
    for i in range(n):
        a,b=P[i]-P[i-1],P[(i+1)%n]-P[i]; a/=np.linalg.norm(a); b/=np.linalg.norm(b); na,nb=g*np.array([a[1],-a[0]]),g*np.array([b[1],-b[0]]); o.append(P[i]+(na+nb)*e/(1+na@nb)); cx=g*(a[0]*b[1]-a[1]*b[0])>0; R_.append(max(r+(e if cx else -e),.15))
    return o,R_
def rwire(P,r,z):
    n=len(P); T=[]
    for i in range(n):
        a,b=P[i-1]-P[i],P[(i+1)%n]-P[i]; la,lb=np.linalg.norm(a),np.linalg.norm(b); a/=la; b/=lb; th=math.acos(max(-1,min(1,a@b))); t=min(r[i]/math.tan(th/2),.45*la,.45*lb); R=t*math.tan(th/2); bi=(a+b)/np.linalg.norm(a+b); c=P[i]+bi*(R/math.sin(th/2)); T.append((P[i]+a*t,c-bi*R,P[i]+b*t))
    v=lambda p:V(p[0],p[1],z); E=[]
    for i in range(n): E+=[cq.Edge.makeThreePointArc(v(T[i][0]),v(T[i][1]),v(T[i][2])),cq.Edge.makeLine(v(T[i][2]),v(T[(i+1)%n][0]))]
    return cq.Wire.assembleEdges(E)
RIM=((0.,-1.5),(.45,-.45),(1.5,0.))          # rounded rim, 1.5 mm, in two steps
def stack(p,r,lv): # upright body through outlines at several heights
    P=clean(p); w=[]
    try:
        for e,z in lv: o,R_=off(P,e,r); w.append(rwire(o,R_,z))
    except Exception: return None
    try: k=cq.Solid.makeLoft(w,True); return cq.Workplane(k) if k.isValid() and k.Volume()>0 else None
    except Exception as x: return None
def rimpit(p,r,z0,zt,m): # pocket that widens at its rim zt
    return stack(p,r,[(0.,z0)]+[(e*m,zt+z*m) for e,z in RIM]+[(1.5*m,zt+.01)])
def rimdeck(p,r,z0,zt,m): # raised block with a rounded top edge
    return stack(p,r,[(0.,z0)]+[(-e*m,zt+z*m) for e,z in RIM])
MS=(1.,.8,.5)
def sub(b,*c): # first tool of the list that leaves a sound solid
    for k in c:
        k=k() if callable(k) else k
        if k is None: continue
        w=b.cut(k,clean=False)
        if w.val().isValid(): return w
    print('unsound cut'); return w
def add(b,*c):
    for k in c:
        k=k() if callable(k) else k
        if k is None: continue
        w=b.union(k,clean=False)
        if w.val().isValid(): return w
    print('unsound union'); return w
class Tray:
    def __init__(s,o): s.o=o; s.decks=[]; s.pits=[]; s.isles=[]; s.holes=[]
    def deck(s,pts,h=0,r=3): s.decks.append((poly(pts,s.o,D+h),h,r)); return s
    def pit(s,pts,d,r=3,z=0.): s.pits.append((poly(pts,s.o,D+z),min(d,DM),r,z)); return s   # z: height of its rim
    def rect(s,u0,u1,v0,v1,d,r=3): return s.pit([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],d,r)
    def bowl(s,u,v,r,d,r2=None): x,y=q(u,v,D,s.o); s.pits.append(((x,y,r,r2 or r),min(d,DM),0)); return s
    def isle(s,pts,h,r=2): s.isles.append((poly(pts,s.o),h,r)); return s
    def body(s,e):
        z0=FZ-(6 if e else 0); b=None
        for p,h,r in s.decks:
            for g in growN(p,-e):
                if D+h-e<z0+.3: continue
                w=[prism(g,z0,D+h-e,max(r-e,0))] if e or D+h-z0<4 else [(lambda m=m:rimdeck(p,max(r,.5),z0,D+h,m)) for m in MS]+[lambda:prism(p,z0,D+h,r)]; b=(w[0]() if callable(w[0]) else w[0]) if b is None else add(b,*w)
        for q_ in s.pits:
            p,d,r=q_[:3]; zt=D+(q_[3] if len(q_)>3 else 0.)
            if len(p)==4 and isinstance(p[0],float):
                x,y,R,R2=p; c=cyl((x,y,D-d-e),(0,0,1),R2+e,d+e+.01,R+e).union(cyl((x,y,D),(0,0,1),R+e,30)) if R!=R2 else cyl((x,y,D-d-e),(0,0,1),R+e,d+40)
                if not e: c=c.union(cq.Workplane('XZ',origin=(x,y,D)).moveTo(0,.01).lineTo(R+1.5,.01).lineTo(R+1.5,0).lineTo(R+.68,-.24).lineTo(R+.18,-.82).lineTo(R,-1.5).lineTo(0,-1.5).close().revolve(360,(0,0,0),(0,1,0)))
                b=sub(b,c); continue
            for g in growN(p,e): b=sub(b,prism(g,D-d-e,D+30,r+e))
            if not e: b=sub(b,*[(lambda m=m:rimpit(p,max(r,.5),zt-1.6,zt,m)) for m in MS],lambda:prism(p,zt-1,zt,r))
        for p,h,r in s.isles:
            for g in growN(p,-e): b=add(b,*([prism(g,z0,D+h-e,max(r-e,0))] if e else [(lambda m=m:rimdeck(p,max(r,.5),z0,D+h,m)) for m in MS]+[lambda:prism(p,z0,D+h,r)]))
        return b
    def make(s):
        b=sub(s.body(0),s.body(WL))
        for h in s.holes: b=sub(b,h)
        return cq.Workplane(max(b.solids().vals(),key=lambda t:t.Volume()))
def part_(n,t,c,m,d,rep,bmw,pos): return part(n,t,AR,'one',c,m,d,rep,SRC,pos,'tool-tray' if 'jack' not in n else 'jack-tray',SW,bmw)
T=Tray(OT)
T.deck(tx([(1548,457),(2004,457),(2000,600),(2006,601),(2005,709),(1985.5,710),(1980,917),(1983.5,919),(1982,970),(1973.5,973),(1968.5,1140),(1768,1140),(1768,1097),(1569,1097),(1537,1048),(1537,949),(1542,940),(1542,865),(1575.5,774),(1548,691)]),0,3)
T.pit(tx([(1520,949),(1640,949),(1648,946),(1676,985),(1690,1020),(1708,1055),(1742,1098),(1744,1130),(1520,1130)]),9.,3)     # lower field at the front
T.pit(tx([(1601,466),(1655,466),(1652,700),(1646,946),(1597,946),(1598,700)]),DM,4)                       # plug wrench
T.pit(tx([(1700,472),(1752,472),(1752,593),(1769,612),(1776,650),(1776,700),(1766,730),(1745,748),(1720,753),(1695,748),(1674,730),(1664,700),(1666,650),(1680,611),(1701,590)]),DM,7)   # tow eye
T.pit(tx([(1770,692),(1800,692),(1800,722),(1772,717)]),10.,2)
T.pit(tx([(1796,464),(1825,464),(1823,530),(1820,632),(1806,700),(1804,790),(1804,838),(1791,833),(1790,600),(1791,540)]),16.,3.5)   # pin
T.pit(tx([(1820,487),(1934,487),(1932,632),(1820,632)]),9.,3)                                             # field behind the strap
T.pit(tx([(1821,554),(1841,554),(1842,632),(1818,632)]),16.,4)
T.pit(tx([(1868,552),(1893,552),(1893,632),(1866,632)]),16.,4)                                            # two finger slots
T.pit(tx([(1886,489),(1933,489),(1931,640),(1926,700),(1925,764),(1920,766),(1919,790),(1896,790),(1896,700),(1888,640)]),DM,3)      # screwdriver
T.pit(tx([(1806,696),(1896,696),(1893,746),(1804,725)]),8.,2.5)
T.pit(tx([(1804,723),(1893,744),(1893,755),(1819,737),(1804,733)]),12.,1.5)
T.pit(tx([(1806,738),(1817,738),(1817,782),(1806,782)]),10.,1.5)
T.pit(tx([(1800,787),(1822,787),(1822,881),(1805,881),(1804,842),(1800,838)]),4.5,1.5)
T.pit(tx([(1814,782),(1853,782),(1853,838),(1882,834),(1900,842),(1911,875),(1912,912),(1903,927),(1857,962),(1854,1015),(1803,1015),(1796,998),(1761,984),(1740,943),(1771,908),(1814,882)]),12.,4)   # pliers
T.pit(tx([(1820,783),(1853,783),(1853,850),(1838,858),(1838,884),(1820,884)]),DM,2)
T.pit(tx([(1797,985),(1853,985),(1852,1014),(1803,1014)]),DM,2)
T.pit(tx([(1938,474),(2001,474),(1998,607),(1936,607)]),12.,3)                                            # spanner, rear
T.pit(tx([(1932,602),(1992,602),(1990,705),(1930,705)]),12.,3)                                            # frame round the strap
T.pit(tx([(1948,702),(1984,702),(1978.5,912),(1947,912)]),12.,2.5)                                        # spanner, front
T.pit(tx([(1922,706),(1949,706),(1948,912),(1922,912)]),4.,1.2)
T.pit(tx([(1922,914),(1982,912),(1982,922),(1922,924)]),10.,2)
T.pit(tx([(1904,930),(1984,930),(1984,957),(1932,957),(1930,1085),(1922,1105),(1905,1118),(1813,1118),(1813,1092),(1893,1090),(1901,1080),(1903,945)]),16.,4)   # hexagon key
T.pit(tx([(1737,1043),(1781,1006),(1796,1019),(1750,1061)]),14.,2)                                        # second strap
BOSS=(((1707.5,805.5),21.1,15.9,(1697.5,802)),((1708,891),17.8,13.3,(1698.,887.5)))
for c,R1_,R2_,c2 in BOSS: x,y=q(*tx([c])[0],D); T.pits.append(((x,y,R1_,R1_-2.5),DM,0))
T.isle(tx([(1712,636),(1728,636),(1738,665),(1740,695),(1733,711),(1720,715.5),(1707,711),(1700,695),(1702,665)]),-2.,5)   # post inside the tow eye
T.isle(tx([(1853,508),(1874,514),(1871,529),(1860,533),(1850,527)]),-4.,1.5)
T.isle(tx([(1843,580),(1866,580),(1865,632),(1843,632)]),-8.3,1.)
for k in([(1596,627),(1602.5,631),(1602.5,641),(1596,645)],[(1656,626),(1646.5,631),(1646.5,640),(1656,645)],[(1698,570),(1703.5,574),(1703.5,580),(1698,584)],[(1754,570),(1746,574),(1746,580),(1754,584)]): T.isle(tx(k),-4.,1.)   # small snap noses
X0,Y0=q(*tx([(1809.3,705)])[0],D-8); T.holes.append(cyl((X0,Y0,FZ-9),(0,0,1),4.2,60)); T.pits.append(((X0,Y0,9.3,9.1),13.2,0))      # the nut sits under the wheel pin
@part_('tool_tray','Tool tray','#202124','ABS','photo','trim_m_coupe_tool_tray','71111096022','left side of the trunk floor, beside the battery')
def ttray():
    b=T.make()
    for (c,_,r,_c),af in zip(BOSS,(19.5,15.5)):                       # two round posts with a hexagon socket, their tops 9 mm under the deck
        x,y=q(*tx([c])[0],D); w=cyl((x,y,D-DM-.5),(0,0,1),r,DM-8.5,r-.8).faces('>Z').edges().fillet(1.)
        w=w.cut(cq.Workplane('XY',origin=(x,y,D-DM+1.)).transformed(rotate=(0,0,30)).polygon(6,af/.866).extrude(30)); b=add(b,w)
    return b
@part_('tray_nuts','Tool tray and jack tray, two flange nuts','#141416','Plastic','photo','','','on the two body-colored studs that hold the trays')
def tnuts():
    l=[]
    for x,y,z,r,rb,af,h in((X0,Y0,D-13.2+.1,8.4,4.2,6.3,8.5),(SX,SY,D-14+.1,8.4,7.2,10.,6.)):     # flange, body, hexagon socket; heights estimated
        w=cyl((x,y,z),(0,0,1),r,1.8).faces('>Z').edges().fillet(.6).union(cyl((x,y,z),(0,0,1),rb,h).faces('>Z').edges().fillet(.5)); w=w.cut(cq.Workplane('XY',origin=(x,y,z+3.)).polygon(6,af/.866).extrude(20)).cut(cyl((x,y,z-3),(0,0,1),3.1,20)); l.append(w)
    return many(l)
@part_('tool_small_sleeve','Small steel sleeve in the front cup of the tool tray','#c9ccd0','Steel','photo; what it is for is not known','','','in the hexagon socket of the front post')
def sleeve():
    x,y=q(*tx([(1710,892.5)])[0],D-3); z=D-DM+1.1; return cyl((x,y,z),(0,0,1),6.6,D-3-z).faces('>Z').edges().fillet(.5).cut(cyl((x,y,z+2),(0,0,1),3.9,40))
J=Tray(OJ); LD=-5.                                                                                 # LD: the right-hand deck lies lower than the jack's area
J.deck(jx([(577,466),(975,466),(992,1097),(860,1106),(800,1105),(736,1087),(654,1059),(634,1049),(606,1026),(600,1000),(591,800),(584,690),(578,540)]),LD-.01,4)
J.deck(jx([(577,466),(975,466),(972,508),(850,485),(790,474),(786,490),(793,507),(799,530),(790,545),(796,595),(808,665),(816,740),(822,812),(827,870),(837,945),(843,1010),(846,1064),(860,1091),(985,1091),(990,1097),(860,1106),(800,1105),(736,1087),(654,1059),(634,1049),(606,1026),(600,1000),(591,800),(584,690),(578,540)]),0.,1.5)
J.deck(jx([(803,535),(828,605),(833,661),(812,664),(798,600),(792,548)]),-2.6,1.5)                       # middle step beside the jack's foot
J.deck(jx([(866,489),(957,509),(971,1066),(882,1066),(878,900),(872,700)]),LD+.8,1.5)                    # right field, a little prouder
J.deck(jx([(541,470),(541,492),(545,540),(553,700),(560,860),(567,1001),(600,992),(606,1026),(634,1049),(620,1000),(606,700),(600,470)]),-15.5,1.5)   # outer flange on the sheet
J.deck(jx([(960,466),(976,466),(992,1092),(968,1092)]),-16.,1.5)                                          # foot along the battery
J.deck(jx([(608,1030),(607,1110),(613,1119),(659,1119),(661,1087),(692,1087),(694,1111),(701,1118),(788,1114),(800,1098),(736,1080),(660,1052)]),-15.5,2.)     # front lip with its notch
J.deck(jx([(561,1016),(602,1008),(640,1008),(650,1046),(612,1057),(570,1064),(561,1053)]),-12.5,2.5)        # tab with a lens-shaped opening
J.pit(jx([(617,462),(619,560),(621,640),(628,790),(637,880),(644,1010),(650,1030),(662,1043),(740,1072),(800,1088),(860,1091),(987,1090),(987,1067),(875,1067),(790,1067),(765,1061),(677,1031),(669,1020),(665,1000),(658,860),(655,790),(648,640),(645,560),(643,462)]),14.,2.2)     # channel round the outside
J.pit(jx([(746,480),(655,635),(675,648),(698,656),(714,652),(717,644),(697,632),(773,496),(764,481)]),DM,2.)        # slanting groove for the jack's foot
J.pit(jx([(690,654),(692,700),(694,790),(700,850),(706,880),(718,915),(742,972),(757,968),(737,915),(726,880),(722,850),(718,790),(713,720),(708,654)]),12.,2.)   # long groove
J.pit(jx([(743,974),(752,968),(768,969),(776,975),(768,981),(750,981)]),DM,2.)
J.pit(jx([(757,984),(762,1010),(768,1040),(771,1064),(786,1066),(783,1040),(778,1000),(775,984)]),14.,2.)
J.pit(jx([(728,642),(735,700),(740,740),(749,800),(755,850),(768,850),(760,790),(753,735),(747,640),(738,632)]),3.5,1.2)    # ledge beside the jack's channel
J.pit(jx([(762,885),(769,930),(777,982),(788,982),(781,930),(774,885)]),3.5,1.2)
J.pit(jx([(747,630),(753,735),(760,800),(768,848),(772,886),(779,950),(786,1010),(790,1068),(838,1068),(834,1010),(826,940),(814,860),(803,800),(791,735),(781,650),(775,592),(768,588),(760,596)]),DM,3.)   # the jack's channel
J.pit(jx([(783,594),(791,650),(800,735),(812,800),(818,808),(811,735),(798,650),(790,598)]),2.,1.)
J.pit(jx([(737,848),(767,848),(771,886),(741,886)]),10.,2.)                                                # snap hook that holds the jack
J.pit(jx([(840,481),(838,640),(841,658),(849,662),(857,655),(857,600),(854,484)]),14.,3.,LD)               # short upright groove
J.pit(jx([(823,812),(860,811),(865,818),(867,935),(869,1070),(846,1070),(841,1000),(835,930),(828,870)]),14.,3.,LD)
for (x,y),a,l,w in(((894.5,564.),-19.,39.,27.),((907.8,771.5),69.,44.,28.),((920.,1007.5),-27.,39.,26.)): # pockets
    (x,y),t=q((x-560)*1.8,(y-440)*1.8,D+LD,OJ),math.radians(a); J.pits.append(([(x+m*l*math.cos(t)-n_*w*math.sin(t),y+m*l*math.sin(t)+n_*w*math.cos(t)) for m,n_ in((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5))],DM,3,LD))
SOCKJ=[(q((x-560)*1.8,(y-440)*1.8,D+1.,OJ),a) for (x,y),a in(((888.1,562.2),-20.5),((893.1,776.9),66.),((903.2,1015.6),-12.))]   # the rubber blocks, seen by their ribs
SOCK=SOCKJ
J.isle(jx([(741,860),(752,860),(754,879),(743,879)]),-1.,1.)
def slit(a,b,z,w=1.1):
    a,b=np.array(q(*a,z,OJ)),np.array(q(*b,z,OJ)); c=(a+b)/2; L=np.linalg.norm(b-a); g=math.degrees(math.atan2(*(b-a)[::-1])); return box(-L/2,L/2,-w/2,w/2,FZ-9,D+9).rotate((0,0,0),(0,0,1),g).translate((c[0],c[1],0))
J.holes+=[slit((558,517),(530,612),D+LD),slit((710,572),(681,662),D+LD),slit((208,514),(220,610),D)]
SX,SY=q(*jx([(853,956)])[0],D+LD-9,OJ); J.pits.append(((SX,SY,9.,8.9),14.,0)); J.holes+=[cyl((SX,SY,FZ-9),(0,0,1),4.2,30)]
J.holes+=[prism(poly(jx([(564,1040),(642,1037),(626,1050),(592,1059),(567,1058)]),OJ,D-12.5),FZ-9,D,1.5),prism(poly(jx([(793,1068),(830,1061),(832,1073),(806,1073)]),OJ,FZ+2),FZ-9,FZ+6,0)]
for c_ in((919,525),(889.4,604),(920,716)):   # round marks of the ejector pins
    x_,y_=q(*jx([c_])[0],D+LD+.8,OJ); J.holes.append(cyl((x_,y_,D+LD+.45),(0,0,1),5.4,2).cut(cyl((x_,y_,D+LD),(0,0,1),4.9,5)))
@part_('jack_tray','Jack tray','#202124','ABS','photo','trim_jack_tray','71111096023','right side of the trunk floor, beside the battery')
def jtray():
    b=J.make(); return b
@part_('jack_tray_pads','Jack tray, three rubber pads','#17181a','Rubber','photo','trim_jack_tray_pads','','in the three sockets of the jack tray')
def pads():
    p=box(-16.6,16.6,-12,12,0,17).edges('|Z').fillet(2.4)
    p=p.cut(cyl((-20,0,17.5),(1,0,0),7.2,40)).cut(box(-14,14,-9.6,9.6,-1,3))
    p=p.union(box(-16.6,16.6,-12,-8.6,10,19).edges('>Z and |X').fillet(1.5)).union(box(-16.6,16.6,8.6,12,10,19).edges('>Z and |X').fillet(1.5))
    return many([p.rotate((0,0,0),(0,0,1),a).translate((x,y,D-DM+.1)) for (x,y),a in SOCK])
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
    z=D-DM+7.; w=5.6; c=1719.5; k=lambda px_,py_:V(*q(*tx([(px_,py_)])[0],z),z)
    def half(g): return cq.Edge.makeSpline([k(c+g*a,b) for a,b in((0,732.3),(18.5,727),(31.2,714),(36.3,696),(35.,672),(26.,636),(13.,618),(0,612.5))],tangents=[k(c+g*10,732.3)-k(c,732.3),k(c,612.5)-k(c+g*10,612.5)])
    h=half(1); m=[(0,732.3),(18.5,727),(31.2,714),(36.3,696),(35.,672),(26.,636),(13.,618),(0,612.5)]; ring=cq.Edge.makeSpline([k(c+a,b) for a,b in m]+[k(c-a,b) for a,b in m[-2:0:-1]],periodic=True)
    sw=lambda e:cq.Workplane(cq.Plane(origin=e.positionAt(0).toTuple(),xDir=(0,0,1),normal=e.tangentAt(0).toTuple())).circle(w).sweep(cq.Workplane(cq.Wire.assembleEdges([e])),isFrenet=False)
    from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeEdge as ME; from OCP.BRep import BRep_Tool; g=BRep_Tool.Curve_s(ring.wrapped,0.,1.); u0,u1=ring._bounds(); um=(u0+u1)/2
    s=sw(cq.Edge(ME(g,u0,um).Edge())).union(sw(cq.Edge(ME(g,um,u1).Edge())),clean=False); print('ring',s.val().isValid(),round(s.val().Volume()/1000,1))     # two halves: a closed sweep came out of the STEP file inside out
    a,b=k(c,613),k(c+1,482); d=(b-a).normalized(); L=(b-a).Length; A=a.toTuple(); at=lambda t:(a+d*t).toTuple(); D_=d.toTuple()
    t1=(613-590)/1.93; s=s.union(cyl(at(-1),D_,8.6,t1+1.,7.6),clean=False).union(cyl(at(t1-.01),D_,7.6,L-t1-27.,7.5),clean=False)
    n=int(27/3.); r0,r1=6.7,8.2                                                                      # trapezoid thread, pitch 3
    p=[(0,L-27.5),(7.5,L-27.5),(r0,L-26.5)]
    for i in range(n-1): y=L-26.5+i*3.; p+=[(r0,y+.5),(r1,y+1.),(r1,y+1.9),(r0,y+2.4)]
    p+=[(r0,L-1.),(r0-1.,L),(0,L)]
    th=cq.Workplane(cq.Plane(origin=A,xDir=(0,0,1),normal=V(0,0,1).cross(d).toTuple() if 0 else d.cross(V(0,0,1)).toTuple())); yd=th.plane.yDir; sg=1 if yd.dot(d)>0 else -1
    th=th.polyline([(x,sg*y) for x,y in p]).close().revolve(360,(0,0,0),(0,1,0)); return s.union(th,clean=False)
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
    zb,zf=D-4.1,D+1.1; T_=5.2
    def outline(segs,z): # each run of points is one smooth curve, runs meet in corners
        E=[]; n=len(segs); P=[[V(*q(*a,z),z) for a in tx(g)] for g in segs]
        for g in P: E.append(cq.Edge.makeLine(g[0],g[1]) if len(g)==2 else cq.Edge.makeSpline(g))
        return cq.Wire.assembleEdges(E)
    def plate(segs,z0,zr):
        w=outline(segs,zr); o=cq.Workplane(cq.Solid.extrudeLinear(w.translate(V(0,0,z0-zr)),[],V(0,0,T_)))
        for k in(1.1,.7,.4):
            try:
                c=o.faces('<Z or >Z').edges().fillet(k)
                if c.val().isValid(): return c
            except Exception: pass
        for k in(.7,.4):
            try:
                c=o.faces('<Z or >Z').edges().chamfer(k)
                if c.val().isValid(): return c
            except Exception: pass
        print('pliers: sharp edge'); return o
    f=plate([[(1876.5,839.5),(1876.8,845),(1876,852)],[(1876,852),(1874.5,872),(1870,884)],[(1870,884),(1872.5,900),(1873.5,913),(1866,926),(1847,946),(1815,968),(1783,991),(1727,1037),(1690,1062),(1631,1102)],[(1631,1102),(1624,1095)],[(1624,1095),(1680,1054),(1719,1029),(1768,986),(1804,951),(1825,925),(1837,901),(1844,884),(1851,866),(1858,854),(1868,844.5),(1876.5,839.5)]],zf,zf+T_)
    b=plate([[(1877.5,839.5),(1886.5,850),(1894.5,870),(1897,889),(1891.5,906),(1880,917),(1867,922)],[(1867,922),(1850,925)],[(1850,925),(1826,925.5),(1800,926),(1780,930),(1756,942),(1692,990),(1650,1018),(1605,1046),(1585,1059.5)],[(1585,1059.5),(1579,1051.5)],[(1579,1051.5),(1620,1029),(1660,1004),(1687,984),(1728,940),(1745,922),(1765,903),(1784,892),(1801,888),(1838,888)],[(1838,888),(1868,884)],[(1868,884),(1873.5,868),(1876.5,852),(1877.5,839.5)]],zb,zb+T_)
    sl=[q(*a,zb+T_) for a in tx([(1795,909.5),(1836,909)])]; (ax,ay),(bx,by)=sl; L_=math.hypot(bx-ax,by-ay); g=math.degrees(math.atan2(by-ay,bx-ax)); k=cq.Workplane('XY').slot2D(L_+8.4,7.4).extrude(40)
    for i_ in range(7): k=k.cut(cyl((-L_/2+2.+i_*3.1,-4.6,0),(0,0,1),1.35,40))                         # adjusting notches
    b=b.cut(k.rotate((0,0,0),(0,0,1),g).translate(((ax+bx)/2,(ay+by)/2,zb-9)))
    c0=cq.Workplane('XY').slot2D(L_+12.,11.).extrude(3); b=b.cut(c0.rotate((0,0,0),(0,0,1),g).translate(((ax+bx)/2,(ay+by)/2,zb+T_-.35)))
    x,y=q(*tx([(1853.5,907)])[0],zf+T_+1.); pv=cq.Workplane('XY',origin=(x,y,zf+T_-.3)).polygon(6,10.2).extrude(1.7).faces('>Z').edges().chamfer(.35).union(cyl((x,y,zf+T_),(0,0,1),2.6,2.2).faces('>Z').edges().fillet(.5)).union(cyl((x,y,zb-.6),(0,0,1),3.1,T_*2+1.5))
    for i_ in range(6): # teeth of the jaws
        xx,yy=q(*tx([(1873.,853.+i_*3.6)])[0],zf+T_); f=f.cut(box(-1.9,1.9,-.5,.5,zf-1,zf+9).rotate((0,0,0),(0,0,1),8).translate((xx,yy,0)))
    (gx,gy),(hx,hy)=[q(*a,zb+T_) for a in tx([(1871,884),(1894,905)])]; L_=math.hypot(hx-gx,hy-gy); b=b.cut(box(-.5,L_+2,-1.,1.,0,5).rotate((0,0,0),(0,0,1),math.degrees(math.atan2(hy-gy,hx-gx))).translate((gx,gy,zb+T_-.8)))
    w=f.union(b,clean=False).union(pv,clean=False); return cq.Workplane(max(w.solids().vals(),key=lambda t:t.Volume())) if len(w.solids().vals())==1 else w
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
