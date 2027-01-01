"""Draft 3, right rear: control unit box with its covers, secondary air pump, jump start point. Read from the scan."""
from sc import *
from preg import *
from p3_r import tube as _t,bx,resamp,DK,RB,ZN
from fld import grid
TOPF=VF((0,0,0),(0,0,1),(1,0,0))
SEAL=[(-560,183,771),(-500,187,784),(-470,199,783),(-447,212,782),(-428,226,780),(-411,240,777),(-397,254,776),(-385,269,780),(-378,286,785),(-374,310,799),(-372,335,802),(-370,362,800),(-367,395,780),(-362,430,782),(-354,465,787),(-346,490,793),(-339,517,800),(-339,545,801),(-349,570,794),(-370,590,799),(-410,601,800),(-460,603,794),(-520,603,791),(-580,602,788),(-620,601,776),(-660,599,765),(-684,589,760),(-693,562,760),(-694,500,764),(-695,400,766),(-696,300,758),(-695,215,755),(-688,192,756),(-665,183,759),(-620,181,765),(-566,182.6,770.5)]
def strip(path,prof,n,absz=()):
    """profile (sideways, up) carried along a path with the sides kept upright; heights in absz are absolute"""
    P,Tn=resamp(path,n);ws=[]
    for p,t in zip(P,Tn):
        s=unit(np.cross((0,0,1),(t[0],t[1],0)));q=[p+s*a+np.array([0,0,b]) if i not in absz else np.array([*(p+s*a)[:2],b]) for i,(a,b) in enumerate(prof)];ws.append(cq.Wire.makePolygon([V(*map(float,k)) for k in q],close=True))
    return cq.Workplane(obj=cq.Solid.makeLoft(ws,True))
@part('control-box-seal','Rubber seal round the control unit box',A1,'#4b4749','rubber','detailed',SN,note='Closed with a butt joint at the front.')
def _():return strip(SEAL,[(-9.5,-13),(-9.5,-5),(-7.6,-1.2),(-3.4,0),(-1.6,-1.8),(1.6,-1.8),(3.4,0),(7.6,-1.2),(9.5,-5),(9.5,-13),(3,-13),(3,-9),(-3,-9),(-3,-13)],96)
def flr():return [(a*.985-7.5,391+(b-391)*.97) for a,b,_ in SEAL]
@part('control-box','Box in the body around the control unit',A1,'#cfae22','sheet steel','approximate',SN,note='Rim follows the seal; depth and floor are read only where the scan looks in.')
def _():
    w=strip(SEAL+[SEAL[0]],[(-1.1,-9.6),(1.1,-9.6),(1.1,500),(-1.1,500)],80,(2,3));pl=[(a,b) for a,b,_ in SEAL]
    f=TOPF.poly(pl,498,501);dp=[(-555,340),(-398,340),(-392,400),(-388,520),(-400,548),(-560,548)];f=cut(f,TOPF.poly(dp,400,600,14));pit=cut(TOPF.poly(dp,436,501,14),TOPF.poly([(x*.97-14.3,444+(y-444)*.965) for x,y in dp],438.5,600,12))
    return fuse(f,pit)if 0 else big(fuse(w,f,pit))
@part('control-box-shelf','Rear shelf in the control unit box',A1,'#d8b524','sheet steel','detailed',SN)
def _():
    b=TOPF.poly([(-558,555),(-404,555),(-396,574),(-420,592),(-560,592)],596,602.5,5);b=fuse(b,TOPF.poly([(-512,553),(-438,553),(-440,589),(-510,589)],602,606,4))
    for x in(-528,-419):b=fuse(b,cut(TOPF.cyl(x,562,602,608,12),TOPF.cyl(x,562,604,612,7)))
    return big(b)
def slab(p,z0,gx,gy,x0,y0,t,r=2,rt=1.6):
    """slab whose top is the plane z0+gx(x-x0)+gy(y-y0)"""
    n=unit((-gx,-gy,1));f=VF((x0,y0,z0),n,(1,0,0));q=[f.pl.toLocalCoords(cq.Vector(x,y,z0+gx*(x-x0)+gy*(y-y0))).toTuple()[:2] for x,y in p];b=f.poly(q,-t,0,r);return fil(b,rt,'>Z' if 0 else None) if rt else b
@part('control-unit-cover','Cover of the engine control unit',A6,DK,'plastic','detailed',SN,note='Lower part hidden and guessed.')
def _():
    b=slab([(-677,342),(-629,342),(-629,297),(-600,297),(-590,305),(-588,440),(-593,462),(-677,462)],771,.1,0,-640,400,46,3,1.4)
    b=cut(b,slab([(-631,343),(-630,343),(-630,461),(-631,461)],771.6,.1,0,-640,400,1.4,0,0))
    b=fuse(b,slab([(-622,454),(-596,454),(-596,457),(-622,457)],772.2,.1,0,-640,400,3,0,0));return big(b)
@part('control-unit-fairing','Side fairing of the control unit cover',A6,'#454a50','plastic','detailed',SN,note='Smooth form taken from the scan surface.')
def _():
    T7=VF((0,0,700),(0,0,1),(1,0,0));P=T7.grid((-612,-540,288,470),step=5,sig=5,use=[(-606,300),(-552,308),(-551,392),(-568,402),(-586,440),(-606,440)],clip=(5,90));return big(T7.sheet(P,rnd([(-587.2,302),(-562,297),(-552,309),(-546,338),(-546,384),(-556,398),(-568,412),(-577,428),(-587.2,438)],3),[],3))
@part('control-unit-bracket','Front bracket of the control unit cover',A6,'#40404a','plastic','detailed',SN)
def _():
    b=slab([(-688,337),(-630.5,341),(-630.5,297.5),(-688,295)],764.5,.21,.05,-660,318,3.4,1.5,0);b=fuse(b,slab([(-674,336),(-655,337),(-632,312),(-632,298),(-646,297.5)],767,.21,.05,-660,318,3,1.2,0));b=fuse(b,slab([(-688,306),(-632,309),(-632,307),(-688,304)],766,.21,.05,-660,318,3,0,0));return big(b)
@part('control-unit-screws','Screws of the control unit cover',A6,ZN,'plated steel','detailed',SN,note='Four pieces in one file.')
def _():
    o=[]
    for x,y,z in((-636.5,333,772.2),(-656.3,323,769),(-675,533,752.5),(-629,473,758.5)):o.append(cut(rev((x,y,z),(0,0,1),[(0,-6),(2,-6),(2,0),(5,0),(5,1.4),(3.8,2.6),(0,2.8)]),plane((x,y,z+1),(0,0,1)).polygon(6,3.4).extrude(5)))
    return compound(o)
@part('control-unit-plug-left','Left plug of the control unit',A6,'#46484b','plastic','detailed',SN)
def _():
    b=slab([(-677,463),(-634,463),(-634,524),(-677,524)],755,-.1,-.17,-655,492,30,2,1.6);b=fuse(b,slab([(-637,466),(-634,466),(-634,524),(-637,524)],757,-.1,-.17,-655,492,6,.5,0),tube([(-652,520,730),(-651.5,535,729),(-650.5,550,727)],14.6),bx((-675,533,752),(1,0,0),(0,0,1),13,13,4,1.5),bx((-671,526,751),(1,0,0),(0,0,1),18,10,8,1));return big(cut(b,cyl((-675,533,740),(0,0,1),14,2.2)))
@part('control-unit-plug-right','Right plug of the control unit',A6,'#46484b','plastic','detailed',SN)
def _():
    b=slab([(-626,463),(-592,463),(-588,489),(-624,489)],757,.05,-.18,-608,470,32,2,1.5);b=fuse(b,tube([(-607,484,737),(-607,496,735.5)],15.6,spline=False),bx((-629,473,757.8),(1,0,0),(0,0,1),15,13,5,1.5));return big(cut(b,cyl((-629,473,745),(0,0,1),14,2.2)))
@part('control-loom-bellows-left','Ribbed boot on the left plug',A6,'#6f767d','rubber','detailed',SN)
def _():return coilhose([(-650.5,548,726),(-649,558,724.5),(-643,568,723),(-631,575,722.5),(-618,580,722.5),(-606,585,724)],14.4,5.2,2.2)
@part('control-loom-bellows-right','Ribbed boot on the right plug',A6,'#8f8a80','rubber','detailed',SN)
def _():return coilhose([(-607,494,735),(-605.5,512,731.5),(-604.5,535,725),(-602.5,555,722),(-596,571,723.5),(-586,580,727)],17.2,7.4,2.6)
@part('control-loom','Wrapped wiring along the rear of the box',A6,'#9aa0a6','wrapped wiring','detailed',SN)
def _():return tube([(-590,577.5,726),(-576,585,728),(-550,588,729),(-515,589,726),(-480,589,727),(-450,588,742),(-425,583,756),(-400,574,757),(-383,560,754),(-371,543,749),(-364,524,744)],13)
@part('relay-cover','Lid of the relay box',A6,'#52555a','plastic','detailed',SN)
def _():
    b=slab([(-652,214),(-567,217),(-566.5,283),(-604,282.5),(-651,283)],762,.0,.075,-608,248,14,3,2.4);return b
@part('relay-box','Frame of the relay box',A6,'#2c2a2c','plastic','detailed',SN,note='Depth is guessed.')
def _():
    b=slab([(-684,206),(-559,206),(-558,288),(-562,293),(-684,293)],758,0,.05,-620,248,52,3,0);b=cut(b,slab([(-656,211),(-563,211),(-563,286),(-656,286)],780,0,.05,-620,248,60,2,0),slab([(-681,211),(-664,211),(-664,288),(-681,288)],780,0,.05,-620,248,34,2,0))
    b=fuse(b,slab([(-663,212),(-660,212),(-660,288),(-663,288)],760,0,.05,-620,248,8,.6,0),slab([(-671,225),(-668.6,225),(-670,276),(-672.4,276)],753,0,.05,-620,248,40,.5,0));return big(b)
@part('relay-latch','Latch of the relay box lid',A6,'#6b6a68','plastic','detailed',SN)
def _():
    d=unit((26,14,0));b=fuse(bx((-586,283.5,765),d,(0,0,1),30,6.5,9,1.5),bx((-573,290,764),(0,1,0),(0,0,1),14,7,9,2),bx((-566,284,763.4),(1,0,0),(0,0,1),14,5,8,1));return big(b)
# --- secondary air pump
PC=(-490,478)
PO=[(-543,478),(-541,492),(-536,499),(-520,501.5),(-471,509),(-459,508),(-455,500),(-447.5,463),(-450,455),(-470,446),(-505,436.5),(-518,436.5),(-528,443),(-537,456)]
@part('secondary-air-pump','Secondary air pump',A4,'#c4c6c5','cast aluminum','detailed',SN,note='The motor below the mount is hidden and guessed.')
def _():
    b=TOPF.poly(PO,684,722,7);b=fil(b,4.5,None);b=fuse(b,vtube([(-524,466,703),(-530,448,706),(-533,428,709),(-534,408,710),(-534,390,710)],[17,16.5,15.5,15,15]));b=fuse(b,rev((*PC,600),(0,0,1),[(0,0),(40,0),(52,6),(54,14),(54,86),(0,86)]));b=fuse(b,TOPF.cyl(-484,484.5,720,723,6.4));b=cut(b,TOPF.cyl(-484,484.5,717,730,4))
    a=np.radians(np.linspace(60,250,14));c=(-487,474);r=28;q=[(c[0]+r*math.cos(t),c[1]+r*math.sin(t)) for t in a];q2=[(c[0]+(r-1.1)*math.cos(t),c[1]+(r-1.1)*math.sin(t)) for t in a[::-1]];b=fuse(b,TOPF.poly(q+q2,721,722.7))
    return big(b)
@part('secondary-air-pump-print','Raised letters on the air pump',A4,'#aeb1b1','cast aluminum','detailed',SN,note='GERMANY and PIERBURG are the best reading of worn letters.')
def _():
    o=[]
    for s,x,y,h in(('GERMANY',-490,467.5,5.4),('PIERBURG',-489,457.5,5.4)):
        w=cq.Workplane(cq.Plane(origin=(x,y,721.7),xDir=(1,.09,0),normal=(0,0,1))).text(s,h,1.1,combine=False,font='Liberation Sans',kind='bold');o+=list(w.solids().vals())
    return compound([cq.Workplane(obj=s) for s in o])
@part('air-pump-mount','Rubber mount of the air pump',A4,'#34353a','rubber','detailed',SN)
def _():
    b=rev((*PC,0),(0,0,1),[(54.6,612),(62,612),(66,620),(66,652),(70,656),(70,664),(66,668),(62,671),(62,676),(54.6,676)])
    k=TOPF.poly([(-556,488),(-548,512),(-530,532),(-506,543),(-478,545),(-455,540),(-436,526),(-430,510),(-446,500),(-452,512),(-462,515),(-520,507),(-540,505),(-547,497)],664,690,5);b=fuse(b,k,TOPF.poly([(-466,516),(-461,517),(-470,536),(-475,535)],688,692),TOPF.poly([(-527,508),(-522,509),(-516,530),(-521,532)],688,692))
    b=cut(b,TOPF.poly(PO,600,760,7).translate((0,0,0)),cyl((*PC,560),(0,0,1),126.4,54.4),TOPF.poly([(-556,470),(-512,470),(-512,380),(-556,380)],676,740),TOPF.poly([(-444,492),(-414,500),(-414,520),(-434,514)],600,700));return big(b)
@part('air-pump-screws','Screws of the air pump mount',A4,ZN,'plated steel','detailed',SN,note='Two pieces in one file.')
def _():return compound([hexb((-531,531,689.5),(0,0,1),7,4,fl=11,flh=1.2),hexb((-440,433,663.5),(.5,-.6,.6),7,4,fl=11,flh=1.2)])
@part('air-pump-hose-clamp','Clamp on the air pump inlet',A4,'#d3d6d9','steel','detailed',SN)
def _():
    b=rev((-534,391,710),(0,1,0),[(15.3,0),(17.6,0),(18.2,2),(18.2,6),(17.2,7),(17.2,16),(18.2,17),(18.2,21),(17.6,23),(15.3,23)]);b=fuse(b,bx((-534,404,729.4),(0,1,0),(0,0,1),28,10,3.4,.8),bx((-516,404,722),(0,1,0),(.8,0,.6),20,9,5,1.5));return big(cut(b,cyl((-534,380,710),(0,1,0),40,15.2)))
@part('air-pump-hose','Inlet snorkel of the air pump',A4,'#a9a9a2','plastic','detailed',SN)
def _():return vtube([(-534,392,710),(-534,378,708),(-535,362,704),(-537,346,700),(-541,331,697),(-545,318,694)],[15,15.4,16,18,21.5,23])
@part('air-pump-filter','End cap of the inlet snorkel',A4,'#4f4a40','plastic','detailed',SN)
def _():
    p=np.array([-545,318,694.]);d=unit((-4,-13,-3));b=rev(p,d,[(0,0),(22.6,0),(23.4,1.5),(23.4,6),(21,9),(0,10)]);return big(cut(fuse(b,rev(p+d*9.6,d,[(0,0),(4,0),(3.4,1.8),(0,2)])),cyl(p+d*10,d,4,1.4)))
@part('control-box-hose','Hose at the front of the box',A4,'#8f835f','rubber','detailed',SN,note='Both ends run out of sight.')
def _():return tube([(-512,372,622),(-499,358,629),(-483,340,630),(-467,320,628),(-455,302,622),(-448,286,608),(-446,274,590)],13.4,10.8)
# --- jump start point
JN=unit((-.15,.45,1));JF=VF((-445,252,768),JN,(50,32,0))
def jl(p):
    o=[]
    for x,y in p:
        z=768-(JN[0]*(x+445)+JN[1]*(y-252))/JN[2];o.append(JF.pl.toLocalCoords(cq.Vector(x,y,float(z))).toTuple()[:2])
    return o
@part('jump-start-base','Housing below the jump start cover',A6,'#38353a','plastic','detailed',SN,note='Depth is guessed.')
def _():
    b=JF.poly(jl([(-505,240),(-470,268),(-440,290),(-392,299),(-386,286),(-388,264),(-404,248),(-424,234),(-470,211),(-496,211),(-514,222)]),-26,-7,4);b=fil(b,2,None);return big(cut(b,JF.poly(jl([(-478,214),(-424,241),(-421,247),(-476,220)]),-14,0)))
@part('jump-start-cover','Cover of the jump start point',A6,'#5d5c57','plastic','detailed',SN)
def _():
    b=JF.poly(jl([(-486,242),(-438,279.5),(-426,277),(-419,262),(-424,243),(-478,215)]),-7.2,0,3);b=fil(b,1.8,None);x,y=jl([(-461.5,247)])[0]
    return big(cut(b,JF.poly([(x-8.4,y-2.4),(x+8.4,y-2.4),(x+8.4,y+2.4),(x-8.4,y+2.4)],-.9,2),JF.poly([(x-2.4,y-8.4),(x+2.4,y-8.4),(x+2.4,y+8.4),(x-2.4,y+8.4)],-.9,2)))
@part('jump-start-plus','Red plus on the jump start cover',A6,'#d8674f','paint','detailed',SN)
def _():x,y=jl([(-461.5,247)])[0];return big(fuse(JF.poly([(x-8,y-2),(x+8,y-2),(x+8,y+2),(x-8,y+2)],-.9,.3),JF.poly([(x-2,y-8),(x+2,y-8),(x+2,y+8),(x-2,y+8)],-.9,.3)))
@part('jump-start-clip','Black clip on the jump start cover',A6,'#1f2023','plastic','detailed',SN)
def _():return big(fuse(bx((-420.5,251,776),(.1,1,-.4),(-.1,.4,1),25,8,8,1.2),bx((-414.5,262,770),(1,.35,0),(-.1,.4,1),14,6,8,1)))
@part('jump-start-latches','Red latches of the jump start cover',A6,'#e8432f','plastic','detailed',SN,note='Two pieces in one file.')
def _():return compound([big(fuse(bx((-426,287,762),(28,11,1),JN,31,12,9,3),bx((-441,281.5,761),(28,11,1),JN,10,7,7,1.5))),bx((-503.5,233,752.5),(14,11,4),(-.2,.2,1),19,7,7,1.5)])
@part('jump-start-cable','Battery cable at the jump start point',A6,'#33363f','cable','detailed',SN)
def _():return tube([(-566,262,664),(-553,268,669),(-538,270,673),(-520,270,676),(-503,275,680),(-488,281,686),(-472,282,696),(-458,281,708)],8.4)
@part('jump-start-cable-branch','Thin branch of the battery cable',A6,'#2c3040','cable','detailed',SN)
def _():return tube([(-516,266,672),(-523,257,660),(-531,248,642),(-538,240,618),(-541,234,594)],3.4)
@part('control-box-liner','Black liner on the engine side of the box',A1,'#2b2a29','plastic','detailed',SN,note='Slope read from the scan; the lower edge is hidden.')
def _():
    b=cq.Workplane('XZ',origin=(0,545,0)).polyline([(-375,734),(-383,612),(-424,502),(-420.6,502),(-379.6,611.4),(-371.6,734)]).close().extrude(212);return b
@part('control-box-connectors','Connector strip on the liner',A6,'#353430','plastic','detailed',SN,note='The layout follows the scan; small lettering is not readable.')
def _():
    n=unit((-1,0,.16));f=VF((-379,396,750),n,(0,-1,0));b=f.poly([(-56,-17),(54,-17),(54,16),(-46,16),(-56,8)],-7,2,2)
    b=cut(b,f.poly([(-42,-12),(-4,-12),(-4,11),(-42,11)],0,5,1.5),f.poly([(1,-13),(14,-13),(14,12),(1,12)],-.5,5,1),f.poly([(18,-12),(50,-12),(50,11),(18,11)],0,5,4))
    b=fuse(b,f.cyl(-34,-1,-1,3,7.5),f.cyl(-15,-1,-1,3,7.5),f.poly([(3,-11),(12,-11),(12,10),(3,10)],-1,2.6,.8),f.poly([(22,-9),(46,-9),(46,8),(22,8)],-1,2.4,3),f.poly([(-56,-20),(54,-20),(54,-17),(-56,-17)],-7,4,0));b=cut(b,f.cyl(-34,-1,1.4,6,5),f.cyl(-15,-1,1.4,6,5),f.poly([(5.5,-3),(9.5,-3),(9.5,1),(5.5,1)],1.4,5,0));return big(b)
