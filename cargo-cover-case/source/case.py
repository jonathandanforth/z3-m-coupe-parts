"""Cargo cover roller case, draft 5.4: as 5.3, with the end cover's clip pockets, ribs and tab redrawn from two photos and made stronger inside; clips and their posts moved to the pockets. Left side is +X; right side is its mirror image."""
from lib import *
import sys, cover
SW='stock trunk pieces'; AR='Cargo area'
SRC="camera matched to the owner's photo with the end cover off (pillar, sill and amplifier cover within 5 px, about 4 mm); BMW repair manual photos R51 1195 to 1197"
CUT=[(542,2162),(545,2181),(554,2228),(561.5,2255),(566.5,2268.5),(570,2272),(593.5,2278.2)]          # end of the top skin, plan view, measured
CL=[(571.3,2191.1),(585.6,2235.2)]; CZ=(858.2,846.2); CA=(1.6,1.6); LEAN=6.8; STUD=[(606,2194),(600,2262)]; ZF=821.; TF=3.   # the pockets, and so the clips, stand at an angle on the real cover
def turn(w,i,s=1): c=(CL[i][0],CL[i][1]); return w.rotate((*c,CZ[i]),(c[0]+1,c[1],CZ[i]),LEAN).rotate((*c,0),(*c,1),CA[i]*s)
def skin(m=0,x=700):
    """outline of the main chamber seen from the side; m = offset inward"""
    return (cq.Workplane('YZ',origin=(-x,0,0)).moveTo(2176+m,824+m).lineTo(2222+m,824+m).lineTo(2222+m,809+m).lineTo(2274-m,809+m).lineTo(2277-m,812+m).lineTo(2279-m,823).lineTo(2274-m,837.0-.5*m)
      .threePointArc((2271.9-.8*m,839.6-.8*m),(2268.5-.4*m,841.3-m)).spline([(2249-.2*m,847.0-m),(2225-.1*m,851.9-m),(2199,854.2-m)],includeCurrent=True).lineTo(2176+m,854.6-m).close().extrude(2*x))
def planx(d,z0=790,h=100,far=False):
    """area inboard of the oblique cut, moved outboard by d"""
    p=[(x+d,y) for x,y in CUT]
    w=cq.Workplane('XY',origin=(0,0,z0)).moveTo(0,2100).lineTo(p[0][0],2100).lineTo(*p[0]).spline(p[1:],includeCurrent=True).lineTo(p[-1][0],2300).lineTo(0,2300).close().extrude(h)
    return w
def both(w): return w.union(mir(w))
@part('cargo_cover_case','Cargo cover roller case',AR,'one','#33363a','aluminum, satin','detailed','trim_luggage_cover_cassette',SRC,'on the two brackets, over the top edge of the partition','floor-carpet',SW,'51478400139')
def case(d=0):   # d = how far each end moves in; the bracket below is drawn against d=0 and moved afterwards
    s=skin().cut(skin(2,710))
    s=s.union(box(-700,700,2205,2207,825,850.5).intersect(skin(1)))                 # wall between net roller and cover roller
    s=s.cut(box(-710,710,2268,2290,814.5,823.4)).cut(box(-62,62,2272,2290,810.5,825.5))   # slot the cover leaves by
    half=planx(-d); s=s.intersect(both(half))
    # small step in the cut, seen in the photo at Y 2228
    st=box(549-d,560-d,2229.5,2262,830,870).intersect(planx(-d).cut(planx(-1.4-d))); s=s.cut(st).cut(mir(st))
    # front lip: two upright walls with the net's slot behind them, longer than the top skin
    lip=(cq.Workplane('YZ',origin=(-588+d,10.2,-.6)).moveTo(2150,845).threePointArc((2146.9,844),(2145.4,840.5)).spline([(2145.0,831),(2146,818),(2150.5,806)],includeCurrent=True)
         .lineTo(2152.3,806.8).spline([(2148,818.6),(2146.8,831),(2147.2,840)],includeCurrent=True).threePointArc((2148,843.4),(2150,844)).close().extrude(1176-2*d))
    lip=lip.union(box(-588+d,588-d,2161.2,2163.2,824,844)).union(box(-588+d,588-d,2155.5,2164,824,826)).union(box(-541+d,541-d,2155.5,2179,824,826))
    s=s.cut(box(580-d,700,2222,2300,800,823.5)).cut(box(-700,-580+d,2222,2300,800,823.5)).union(lip)
    for x in(-541.5+d,541.5-d): s=s.cut(cyl((x,2219,840),(0,0,1),1.7,30))
    return s
@part('cargo_cover_case_screws','Roller case, screws in the top skin (2)',AR,'one','#b9bcc0','steel, zinc plated','approximate','','head seen in the photo at X 541, Y 2219; thread and length estimated','top skin, beside the cut end','',SW,'')
def screws():
    z=852.45; h=cyl((0,0,0),(0,0,1),3.1,1.7,2.2).union(cyl((0,0,-3.6),(0,0,1),1.55,3.8)).cut(box(-2,2,-.45,.45,.8,3)).cut(box(-.45,.45,-2,2,.8,3)).rotate((0,0,0),(1,0,0),-6)
    return many([h.translate((sx*541.5,2219,z)) for sx in(1,-1)])
def rib(x0,x1,y,t,z1,z0=ZF): return box(x0,x1,y-t/2,y+t/2,z0,z1)
@part('cargo_cover_case_bracket','Roller case, end bracket with two feet',AR,'left with a mirrored right','#8d9095','ABS, gray','detailed','trim_luggage_cover_bracket trim_luggage_cover_cassette_ends',SRC+'; what lies behind the visible faces is approximate','closes the case end; its two feet sit on the studs of the side trim','roller-blind-support',SW,'')
def brk():
    foot=xy([(549,2173),(612,2173),(620,2179),(620,2210),(611,2229),(604,2236),(609,2241),(609,2250),(609,2264),(604,2270),(596,2272),(585,2270),(549,2270)],ZF,ZF+TF).edges('|Z').fillet(2.5)
    s=foot.cut(planx(-.6))                                       # the case stops at the feet
    wall=planx(3.1).cut(planx(.5)).intersect(box(500,640,2174.5,2275,ZF,900)).intersect(skin(2.7))       # wall that follows the cut
    s=s.union(wall)
    s=s.union(rib(543.5,590,2173.4,2.4,850).edges('|Y and >X and >Z').fillet(2)).union(box(549,590,2172.2,2178,ZF,ZF+TF)).union(box(587.6,590,2172.2,2180,ZF,834))
    s=s.union(box(560,598,2174,2183,ZF,829).union(box(573,598,2174,2180,828,834)))                         # steps
    s=s.union(turn(rib(566,586,CL[0][1],2.4,CZ[0]),0)).union(box(566,568.4,2182,CL[0][1],ZF,838))                            # front clip's upstand
    s=s.union(turn(rib(562,600,CL[1][1],2.4,CZ[1]).edges('|Y and >X and >Z').fillet(1.5),1)).union(turn(rib(540,562,CL[1][1],2.4,832),1).cut(planx(1)))                             # rear clip's upstand
    a,b=(597,2235.4),(586,2262)
    s=s.union(xy([(a[0]-1.1,a[1]-.6),(a[0]+1.1,a[1]+.6),(b[0]+1.1,b[1]+.6),(b[0]-1.1,b[1]-.6)],ZF,834).cut(cq.Workplane('XZ',origin=(0,2300,0)).polyline([(540,836),(586,836),(604,841),(640,841),(640,900),(540,900)]).close().extrude(120)))
    for i,(x,y) in enumerate(CL): s=s.cut(turn(box(x-7,x+7,y-5.6,y-1.25,CZ[i]-9.5,870).union(box(x-7,x+7,y+1.25,y+5.6,CZ[i]-9.5,870)),i))
    s=s.cut(planx(-.6)) .cut(skin(2.7).cut(skin(-5)).intersect(planx(.2)))
    for (y,z,r) in((2240,829.5,4.6),(2189,838,4.6)): s=s.cut(cyl((500,y,z),(1,0,0),r,75 if y>2200 else 52))
    s=s.cut(box(540,562,2207.2,2223,844.8,870)).cut(cq.Workplane('XY').add(case()))
    for x,y in STUD: s=s.union(cyl((x,y,ZF),(0,0,1),8.6,TF)).cut(cyl((x,y,ZF+TF),(0,0,1),7.6,12)).cut(cyl((x,y,800),(0,0,1),3.4,40))
    return s
@part('cargo_cover_case_rollers','Roller case, cover roller and net roller',AR,'one','#1f2124','fabric on steel tube','approximate','trim_luggage_cover_rollers','rolled cover and rolled net inside the case, sizes estimated','inside the case','floor-carpet',SW,'51478400139')
def rolls(): return many([cyl((-536,2240,829.5),(1,0,0),14.5,1072).union(cyl((-566,2240,829.5),(1,0,0),4,1132)),cyl((-536,2189,838),(1,0,0),10,1072).union(cyl((-549,2189,838),(1,0,0),4,1098))])
# end cover: rebuilt from the five pieces of the owner's broken right one, see cover.py
SRC2="the owner's broken right end cover (marked 51.47 8 399 606, RH, ABS+PC): photo and scan of its five pieces on the sizing sheet, put back together along the breaks; wall, rib and pocket by caliper"
@part('cargo_cover_case_end','Roller case, end cover',AR,'left with a mirrored right','#2b2d30','ABS+PC, black, fine grain','detailed','trim_luggage_cover_end',SRC2,'over the case end, bracket and nuts; two pockets snap onto the clips','roller-blind-end-cover',SW,'51478400135 51478400136')
def endc(): return cover.place(cover.build(),DX)
@part('cargo_cover_case_end_test','Fit test piece: both clip pockets of the right end cover',AR,'one','#c98a2b','ASA','detailed','',SRC2,'snaps onto the two clips, to try the pockets before a full print; notch points forward','',SW,'')
def testp(): return mir(cover.place(cover.test(),DX))
@part('cargo_cover_case_clips','Spring clips of the roller case end covers (4)',AR,'one','#b9bcc0','spring steel','detailed','trim_luggage_cover_clips',"the owner's loose clip: 9.9 mm wide, 15 mm long; bent shape from R51 1196",'on the upstands of the bracket; they grip the ribs of the end cover','roller-blind-clamp',SW,'51478410040')
def clamps():
    # strip 0.6 mm, 11 wide along the car's width: folded over the upstand, a square window in each leg, ends flared
    pts=[(-3.9,-5.6),(-3.0,-7.2),(-1.75,-3.0),(-3.4,4.2),(-2.3,6.6),(2.3,6.6),(3.4,4.2),(1.75,-3.0),(3.0,-7.2),(3.9,-5.6)]
    c=cq.Workplane('YZ',origin=(-4.95,0,0)).polyline(pts).offset2D(.35).extrude(9.9).cut(box(-2.4,2.4,-12,12,-1.8,3.0))
    o=[]
    for (x,y),z,a in zip(CL,CZ,CA):
        for sx in(1,-1): o.append(c.rotate((0,0,0),(1,0,0),LEAN).rotate((0,0,0),(0,0,1),a*sx).translate((sx*x,y,z)))
    return many(o)
@part('cargo_cover_case_spacers','Roller case, spacers under the feet (4)',AR,'one','#111214','rubber','detailed','trim_luggage_cover_spacers','4.5 mm high per BMW\'s catalog; 16 mm across estimated','on the studs, under the feet','roller-blind-spacer',SW,'11742241414')
def spc(): return many([cyl((sx*x,y,ZF-4.5),(0,0,1),8,4.5).edges().chamfer(.5).cut(cyl((sx*x,y,810),(0,0,1),3.2,30)) for x,y in STUD for sx in(1,-1)])
@part('cargo_cover_case_nuts','Roller case, M6 lock nuts (4)',AR,'one','#c9ccd0','steel, zinc plated','detailed','trim_luggage_cover_nuts','M6 self-locking flange nut per BMW\'s catalog (64509123157), standard sizes; places from the photo','on the studs','',SW,'64509123157')
def nuts():
    n=cyl((0,0,0),(0,0,1),7.1,1.6,6.2).union(cq.Workplane('XY',origin=(0,0,1)).polygon(6,11.55).extrude(6.6).faces('>Z').edges().chamfer(.5)).cut(cyl((0,0,-1),(0,0,1),3,12))
    return many([n.translate((sx*x,y,ZF+TF)) for x,y in STUD for sx in(1,-1)])
if __name__=='__main__': save(sys.argv[1:])
