"""Second draft, throttle, brakes, ABS and hoses at the rear left: shapes and places measured on four photos of a like car, checked against this car's frame rail photo."""
from hlp import *
from preg import *
A2='Air intake';A3='Cooling';A4='Engine and brakes';A6='Wiring and small parts'
SR='photos of a like car, place checked in a photo of this car';SQ='photos of a like car'
Al='#b4b3ac';Bk='#1b1c1e';Zn='#c9cbc8';Rb='#232427'
V3=lambda *a:np.array(a,float)
def torx(p,d,r,h=2.6):
    """pan head screw with a star recess and a washer"""
    d=unit(d);p=V3(*p);b=rev(p,d,[(0,0),(r*1.45,0),(r*1.45,1),(r,1.1),(r,1.1+h*.6),(r*.7,1.1+h),(0,1.1+h)]);x,y,_=frame(d,(0,0,1) if abs(d[2])<.9 else (0,1,0));k=[]
    for i in range(3):a=i*math.pi/3;q=x*math.cos(a)+y*math.sin(a);k.append(cq.Workplane(cq.Plane(origin=tuple(p+d*(1.1+h-1.4)),xDir=tuple(q),normal=tuple(d))).slot2D(r*1.15,r*.34).extrude(5))
    return cut(b,*k)
def ringboot(p,d,pr,n,L0,L1,r0,r1,dp=1.8):
    """rubber boot: smooth start profile pr, then n rounded rings between L0 and L1 tapering r0 to r1"""
    o=[(0,0)]+list(pr);s=(L1-L0)/n
    for i in range(n):
        a=L0+i*s;f=lambda t:r0+(r1-r0)*(t-L0)/(L1-L0);o+=[(f(a)-dp,a),(f(a)-.4*dp,a+s*.16),(f(a+s*.4),a+s*.32),(f(a+s*.4),a+s*.56),(f(a)-.4*dp,a+s*.74)]
    return o,L1
def rods(ps,r):
    """bent wire from straight pieces with ball corners"""
    ps=[V3(*p) for p in ps];b=cyl(ps[0],ps[1]-ps[0],float(np.linalg.norm(ps[1]-ps[0])),r);k=[]
    for i in range(1,len(ps)-1):k+=[cyl(ps[i],ps[i+1]-ps[i],float(np.linalg.norm(ps[i+1]-ps[i])),r),cq.Workplane('XY',origin=tuple(ps[i])).sphere(r*1.001)]
    return fuse(b,*k)
def rel(v,d):v=v.val() if hasattr(v,'val') else v;return cq.Workplane(obj=v.moved(cq.Location(V(*d))))
# ---- boot, clamps, throttle
C=V3(0,99,701)   # throttle bore axis: y,z
@part('intake-boot','Rubber boot from air flow meter to throttle',A2,'#141517','rubber','detailed','front end from the engine bay LiDAR scan, bend and throttle end from photos of a like car and one of this car')
def _():
    y0=-5.5;o=[(38.8,0),(50,0),(50.8,2),(50.8,3.6),(50,5),(50,12),(51,13.5),(51,16),(46.5,17.6)];y=18.4
    for k in range(3):o+=[(46.5,y),(50.8,y+2.2),(52.2,y+4.6),(52.2,y+6.2),(50.8,y+8.6),(46.5,y+10.8)];y+=12.4
    o+=[(46.5,y),(46.5,y+4),(38.8,y+4)];a=rev((334,y0,708),(0,1,0),o)
    f=lambda q,e:fuse(cyl((334,46,708),(0,1,-.12),50,q),cyl((332,96,702),(-1,.04,-.02),22+e,q-.6),cq.Workplane('XY',origin=(332.4,96,702)).sphere(q+.1)).intersect(box(250,420,40-e,132.5-(46.5-q),600,800))
    out=fil(f(46.5,0),4,'>Y');inn=f(41,8)
    r=None
    # two stiffening ribs over the bend and the flat pad beside them
    rb=[cut(rev((334,yy,708-.12*(yy-46)),(0,1,-.12),[(44,0),(48.6,.4),(48.6,3.4),(44,3.8)])) for yy in(58,72)] if 0 else [rev((334,yy,708-.12*(yy-46)),(0,1,-.12),[(44,0),(48.8,.6),(48.8,3.2),(44,3.8)]) for yy in(56,68)]
    r=fuse(a,out,rev((321,96.6,701.6),(-1,0,0),[(42,0),(46.6,0),(47.4,1),(47.4,2.4),(46.4,3.4),(42,3.4)]),*rb);return big(cut(r,inn))
@part('boot-clamp','Hose clamp on the intake boot',A6,Zn,'steel','detailed','engine bay LiDAR scan and photos')
def _():return worm((334,3,708),(0,1,0),51.4,118,w=9)
@part('boot-clamp-rear','Hose clamp of the intake boot on the throttle',A6,Zn,'steel','detailed',SR)
def _():return worm((312.4,97,701.2),(1,0,0),46,149,w=8)
FL=[(-50,34,12),(48,36,12),(-46,-38,12),(47,-40,12)]
def flange(x0,x1,extra=()):
    r=cyl((x0,C[1],C[2]),(1,0,0),x1-x0,49)
    for y,z,q in FL:
        a=V3(x0,C[1]+y,C[2]+z);L=math.hypot(y,z);u=V3(0,y/L,z/L);p=cq.Workplane(cq.Plane(origin=(x0,C[1],C[2]),xDir=tuple(u),normal=(1,0,0)));r=fuse(r,cyl(a,(1,0,0),x1-x0,q),p.polyline([(20,-24),(20,24),(L,q-1),(L,-q+1)]).close().extrude(x1-x0))
    return r
def fholes(x0,x1,r=3.4):return [cyl((x0-1,C[1]+y,C[2]+z),(1,0,0),x1-x0+2,r) for y,z,_ in FL]
@part('throttle-body','Throttle body',A2,Al,'cast aluminum','detailed',SR,pr=True)
def _():
    r=fuse(flange(259,267),cyl((262,99,701),(1,0,0),40,43.4),rev((262,99,701),(1,0,0),[(0,0),(39.6,0),(39.6,56),(40.4,58),(40.4,60),(39.4,62.5),(0,62.5)]))
    r=fuse(r,rev((299,102,701),(0,0,1),[(0,0),(13,0),(13,45),(9,47),(9,68),(0,68)]),fil(box(274,281,80,124,701,771),1.5,'|Z'),fil(box(283,292,74,83,701,771),1.5,'|Z'),fil(box(274,292,74,83,701,752),2,'|Z'),
      cyl((299,102,656),(0,0,1),10,13),cyl((282,40,704),(0,1,0),22,7.5),fil(box(276,288,142,160,692,716),4,'|X'),fil(box(276,300,68,84,712,733),2,'|X'))
    c=[cyl((250,99,701),(1,0,0),90,37),cyl((299,102,600),(0,0,1),220,4.1),cyl((282,38,704),(0,1,0),14,3.4),cyl((270,152,704),(1,0,0),30,3.4)]+fholes(259,267)+[cyl((300,127,760),(0,0,1),20,2),cyl((287,78,760),(0,0,1),20,2)]
    return big(cut(r,*c))
@part('traction-throttle-body','Second throttle body, for traction control',A2,'#a8a69d','cast aluminum','detailed',SR,pr=True)
def _():
    r=fuse(flange(250,258.4),cyl((212,99,701),(1,0,0),42,42.6),fil(box(209.6,217,52,146,654,748),12,'|X'),rev((228,98,701),(0,0,1),[(0,0),(14,0),(14,42),(17,44),(17,47),(0,47)]),fil(box(218,250,88,110,738,747),2,'|Z'),cyl((228,98,654),(0,0,1),10,12))
    for z in(-24,-8,8,24):r=fuse(r,box(217,250,56.5,60,701+z-1.4,701+z+1.4),box(217,250,138,141.5,701+z-1.4,701+z+1.4))
    return big(cut(r,cyl((200,99,701),(1,0,0),70,37),cyl((228,98,600),(0,0,1),220,4.1),*fholes(250,258.4),*[cyl((205,y,z),(1,0,0),20,3.4) for y in(61,137) for z in(663,739)]))
def plateof(x,y,name,title):
    @part(name,title,A2,'#c7a04a','brass','detailed',SQ,note='Shown closed; the plate itself is hidden in the photos, size from the bore.')
    def _():
        a=math.radians(6);n=(math.cos(a),math.sin(a),0);d=cyl(V3(x,y,701)-V3(*n)*1,n,2,45).intersect(cyl((x-20,99,701),(1,0,0),40,36.8));s=cyl((x,y,652),(0,0,1),99,3.9)
        return fuse(d,s,rev((x-3.4,y,691),(-1,0,0),[(0,0),(3.4,0),(3.4,1),(2.4,2.4),(0,2.4)]),rev((x-3.4,y,711),(-1,0,0),[(0,0),(3.4,0),(3.4,1),(2.4,2.4),(0,2.4)]))
plateof(299,102,'throttle-plate','Throttle plate and shaft');plateof(228,98,'traction-throttle-plate','Plate and shaft of the second throttle')
for i,(y,z,q) in enumerate(FL):
    def _m(y=y,z=z,i=i):
        @part(f'throttle-bolt-{i+1}',f'Bolt {i+1} of 4 between the throttle bodies',A6,Zn,'steel','detailed',SR,pr=False)
        def _():
            p=V3(267.2,99+y,701+z);h=rev(p,(1,0,0),[(0,0),(5,0),(5,5),(4.4,5.6),(0,5.6)]);s=cq.Workplane(cq.Plane(origin=tuple(p+V3(2.4,0,0)),xDir=(0,1,0),normal=(1,0,0))).polygon(6,5.6).extrude(5);return fuse(cut(h,s),cyl(p-V3(17.4,0,0),(1,0,0),17.6,3.2))
    _m()
@part('throttle-wheel','Cable wheel of the throttle',A2,'#d8d6cc','plastic','detailed',SR,pr=True)
def _():
    r=rev((299,102,741),(0,0,1),[(4.2,0),(25,0),(25,2),(22.5,3.4),(22.5,6),(25,7.4),(25,9.4),(4.2,9.4)]);return cut(r,polyprism([(290,60),(260,60),(260,112),(291,96)],735,756),*[cyl((299+14*math.cos(a),102+14*math.sin(a),735),(0,0,1),20,3.6) for a in(-.4,.6,1.6)])
@part('throttle-spring','Return spring of the throttle',A2,'#8f9294','spring steel','detailed',SR)
def _():
    n=6.2;h=1.95;w=cq.Workplane(obj=cq.Wire.makeHelix(h,n*h,11.4)).val();s=cq.Workplane('XZ',origin=(11.4,0,0)).circle(.85).sweep(cq.Workplane(obj=w),isFrenet=True);r=rel(s,(299,102,752.4));return r
def tps_cover():
    b=polyprism(rnd([(275,85),(283,72),(318,71),(318.4,132),(291,133),(276,119)],3),771.6,786)
    b=fuse(b,polyprism(rnd([(279,88),(286,76),(314,75),(314.4,128),(292,129),(280,117)],3),786,788),cyl((298,77,772),(0,0,1),17,7),cyl((300,127,772),(0,0,1),17,7))
    k=[polyprism(rnd([(281,88.5),(287,85),(312,85),(312.4,119),(294,119),(281.6,115)],2),785.6,790)];r=[box(279,314,y,y+1.6,785,791.6) for y in(85,96.5,108,118.6)]+[box(x,x+1.6,78,126,785,791.6) for x in(281,291,301,312)]
    b=cut(b,k[0]);b=fuse(b,*r);return cut(b,box(316.9,322,101,128,774,784),cyl((299,102,770),(0,0,1),10,5))
@part('throttle-sensor','Throttle position sensor',A2,Bk,'plastic','detailed',SR,pr=True)
def _():
    r=fuse(tps_cover(),fil(box(316,337,72,98,772.6,793),1.5,'|X'),box(320,334,74,96,792,795));r=cut(r,box(321.5,327,71,79,775,800),box(321.5,327,91,99,775,800),box(337.4-1.2,339,76,94,776,790));return big(r)
@part('throttle-sensor-clip','Wire clip of the throttle sensor plug',A6,Zn,'spring steel','detailed',SR)
def _():return rods([(324.5,71.6,781),(324.5,71.8,790),(325,73,796.4),(326,79,796.6),(329,82,797),(326,85,797.4),(329,88,797),(326,91,796.6),(325,97,796.4),(324.5,98.2,790),(324.5,98.4,781)],.75)
@part('throttle-sensor-plug','Plug and boot of the throttle sensor',A6,Rb,'rubber','detailed',SR)
def _():
    o,L=ringboot(0,0,[(12.6,0),(13,1),(13,9),(12,13),(8.8,21)],5,22,49,9.2,7.6);o+=[(5.6,L),(5.4,L+9),(4.6,L+11),(0,L+11)];return rev((336.6,85,784.6),(64,2.5,-8.5),o)
def wire2(name,title,ps,r,col,src=SR,**k):
    @part(name,title,A6,col,k.pop('mat','plastic'),'detailed',src,**k)
    def _():return tube(ps,r)
@part('throttle-sensor-wires','Two wires of the throttle sensor',A6,'#e9e6dc','plastic','detailed',SR)
def _():
    q=tube([(396,85.6,776.4),(402,87.4,774.6),(409,90.5,770)],1.05);w=tube([(396,88.4,776.4),(402,90.2,774.6),(409,92.6,770)],1.05);return fuse(q,w,cyl((409,91.5,770),unit((7,3.6,-5)),3,2.6))
@part('throttle-sensor-cable','Taped cable of the throttle sensor',A6,Bk,'plastic','detailed',SR)
def _():return tube([(410.5,92.4,768.6),(418,97,762),(426,108,752),(428,122,744),(424,138,741),(414,152,742),(400,161,744),(390,162,745)],2.7)
def asc_cover():
    b=polyprism([(207,64),(248,64),(248,103)]+[(227.5+20.5*math.cos(a),103+15*math.sin(a)) for a in np.linspace(.25,math.pi-.25,9)]+[(207,103)],748.2,758);b=fuse(b,cyl((212.8,104.4,748.2),(0,0,1),12.6,6),cyl((244.6,105,748.2),(0,0,1),12.6,6))
    return fuse(b,*[box(x,x+1.5,68,112,757,763) for x in(214,221.4,228.8,236.2,242)],*[box(210,246,y,y+1.5,757,763) for y in(70,84,97)])
@part('traction-throttle-sensor','Position sensor of the second throttle',A2,Bk,'plastic','detailed',SR,pr=True)
def _():
    r=fuse(asc_cover(),fil(box(215,241,51,66,747,767),1.5,'|Y'),box(217,239,54,64,766,769));return big(cut(r,box(214,222,57,61.5,750,775),box(234,242,57,61.5,750,775)))
@part('traction-throttle-sensor-clip','Wire clip of the second throttle sensor',A6,Zn,'spring steel','detailed',SR)
def _():return rods([(214.6,59,755),(214.8,59,764),(216,59.4,770.4),(222,60.4,770.6),(225,63.4,771),(228,60.4,771.4),(231,63.4,771),(234,60.4,770.6),(240,59.4,770.4),(241.2,59,764),(241.4,59,755)],.75)
@part('traction-throttle-plug','Plug and boot of the second throttle sensor',A6,Rb,'rubber','detailed',SR)
def _():
    o,L=ringboot(0,0,[(12,0),(12.4,1),(12.4,8),(11,12),(8.4,18)],5,18.5,38,8.8,7);o+=[(4.6,L),(4.6,L+4),(0,L+4)];return rev((228,50.6,757),(-2,-30,-3),o)
@part('traction-throttle-cable','Corrugated cable sleeve of the second throttle sensor',A6,'#2c2d30','plastic','detailed',SR)
def _():return coilhose([(225.2,9,752.6),(223,-1,749),(221,-9,738),(221,-12,720),(223,-12,700),(228,-10,678)],4.4,3.2,.8)
for nm,ti,p in(('throttle-sensor-screw-1','Front screw of the throttle sensor',(298,77,789)),('throttle-sensor-screw-2','Rear screw of the throttle sensor',(300,127,789)),('traction-sensor-screw-1','Inner screw of the second throttle sensor',(212.8,104.4,760.8)),('traction-sensor-screw-2','Outer screw of the second throttle sensor',(244.6,105,760.8))):
    def _m(p=p,nm=nm,ti=ti):
        @part(nm,ti,A6,'#d6cfae','plated steel','detailed',SR)
        def _():return fuse(torx(p,(0,0,1),4.2),cyl(V3(*p)-V3(0,0,9),(0,0,1),9.4,1.9))
    _m()
@part('throttle-cable-bracket','Bracket of the throttle cable',A2,Zn,'zinc plated steel','detailed',SR,pr=True)
def _():
    y0,y1=109,147;f=fil(box(346,348.4,y0,y1,722,768),6,'|X');r=fuse(f,box(300,348.4,y0+14,y1,722,724.4),polyprism(rnd([(270,136),(308,124),(308,147),(300,168),(281,172),(270,160)],4),722,724.4))
    return big(cut(r,cyl((340,126,746),(1,0,0),12,7.6),box(340,352,123.4,128.6,752,771),cyl((284,160,718),(0,0,1),10,3.6),cyl((309,136,718),(0,0,1),10,3.6)))
for nm,ti,p in(('throttle-bracket-bolt-1','Front bolt of the throttle cable bracket',(309,136,724.6)),('throttle-bracket-bolt-2','Rear bolt of the throttle cable bracket',(284,160,724.6))):
    def _m(p=p,nm=nm,ti=ti):
        @part(nm,ti,A6,Zn,'steel','detailed',SR)
        def _():return fuse(hexb(p,(0,0,1),10,6.4,14,1.8),cyl(V3(*p)-V3(0,0,12),(0,0,1),12.4,3))
    _m()
@part('throttle-cable-grommet','Rubber grommet of the throttle cable',A6,Rb,'rubber','detailed',SR)
def _():return rev((341.6,126,746),(1,0,0),[(3.2,0),(10,0),(11,1.4),(11,3.4),(7.4,4.3),(7.4,7),(13,7),(14.2,8.4),(14.2,10.4),(12.6,12),(7,13),(6.4,16),(3.2,16)])
@part('throttle-cable-washer','Washer of the throttle cable grommet',A6,'#dcdad2','plastic','detailed',SR)
def _():return rev((348.6,126,746),(1,0,0),[(14.6,-.2),(17.6,0),(18,1),(17.6,2.2),(14.6,2.4)])
@part('throttle-cable-end','Knurled end piece of the throttle cable',A6,'#6f7276','plastic','detailed',SR,pr=True)
def _():
    d=unit((40,-3,-7));p=V3(357.8,125.6,745);r=rev(p,d,[(0,0),(6,0),(6.6,1),(6.6,17),(5.2,19),(4.4,26),(3,27),(0,27)]);x,y,_=frame(d);return cut(fuse(r,*[cyl(p+d*2+(x*math.cos(a)+y*math.sin(a))*6.4,d,14,.8) for a in np.arange(0,6.2,math.pi/9)]),cyl(p-d,d,40,1.4))
@part('throttle-cable','Throttle cable',A6,'#17181a','plastic','detailed',SR,note='Runs out of sight below the strut tower; the last part is a guess.')
def _():return tube([(383.6,123.8,740.4),(394,123,737),(410,122.6,727),(426,124,707),(438,128,682),(448,134,655),(452,146,632)],2.7)
@part('throttle-inner-cable','Steel wire of the throttle cable',A6,'#c4c6c6','steel','detailed',SR)
def _():return tube([(299,126.2,745.6),(320,126.2,745.7),(341,126,746),(357,125.7,745.2)],.8)
# ---- brake servo hose
@part('servo-hose','Vacuum hose to the brake booster',A4,'#1a1b1d','braided rubber','detailed',SR)
def _():
    r=vtube([(213,193,744),(226,194,743),(246,197,739),(266,206,730),(281,224,716),(289,248,704),(294,289,694),(299,330,689),(303,362,686.6),(304,386,686)],[10.6]*10);r=fuse(r,rev((213,193,744),(1,0,-.08),[(0,0),(11.4,0),(11.4,16),(10.6,18),(0,18)]));return r
@part('servo-hose-clamp','Hose clamp of the brake booster hose',A6,'#d9d2b4','steel','detailed',SR)
def _():return worm((220,193.2,743.5),(1,0,-.08),11.9,62,w=9,sr=3.4)
@part('servo-hose-tie','Cable tie on the brake booster hose',A6,Bk,'plastic','detailed',SR)
def _():
    d=unit((3,40,-8));p=V3(294.2,291,693.8);r=rev(p,d,[(11,0),(12.6,0),(12.6,5),(11,5)]);return fuse(r,cyl(p+V3(-6,3,11),unit((-.4,0,1)),6,3.4),flat([(-3.4,-4),(3.4,-4),(3.4,4),(-3.4,4)],p+V3(0,2.5,17),(0,0,1),5.6))
@part('servo-check-valve','Check valve on the brake booster',A4,'#222326','plastic','detailed',SQ,pr=True)
def _():return rev((304,382,686),(0,1,0),[(0,0),(7,0),(8,2),(8,16),(11.4,19),(11.4,30),(9,32),(9,44),(12.6,46),(12.6,50),(8,52),(8,60),(0,60)])
# ---- brakes
BC=V3(375,556,668)
@part('brake-booster','Brake booster',A4,'#1c1d1f','sheet steel','detailed',SQ,note='Shape of the front from photos; the back is out of sight behind the cowl.')
def _():
    o=[(0,0),(98,0),(117,14),(119,34),(121,38),(125,40),(125.6,46),(122,50),(116.6,53),(116.6,72),(114.6,80),(110,86),(104,89.6),(84,98),(78,101),(70,102.6),(66,106),(46,108),(42,110),(38,116),(0,116)]
    r=rev(BC,(0,-1,0),o)
    for a in(38,218):q=math.radians(a);r=fuse(r,cyl(BC+V3(30*math.cos(q),-112,30*math.sin(q)),(0,-1,0),16,4))
    return cut(r,rev((304,442,686),(0,1,0),[(0,0),(9.4,0),(9.4,18),(0,18)]))

def LBF():
    t=math.radians(77.3);ra=V3(math.cos(t),0,math.sin(t));ta=V3(math.sin(t),0,-math.cos(t));sl=unit(ra*20-V3(0,-8.4,0));n=unit(np.cross(ta,sl));n=n if n[1]<0 else -n;c=BC+ra*107+V3(0,-86.8,0);return c,ta,np.cross(n,ta),n
def lpl(c,ta,n,h=0):return cq.Plane(origin=tuple(c+n*h),xDir=tuple(ta),normal=tuple(n))
@part('booster-label','Type label of the brake booster',A6,'#ecebe6','printed foil','detailed',SQ)
def _():
    c,ta,up,n=LBF();return fil(cq.Workplane(lpl(c,ta,n,2.2)).rect(68,20).extrude(.6),2,'(not #Z)') if 0 else cq.Workplane(lpl(c,ta,n,2.2)).rect(68,19).extrude(.6)
@part('booster-label-print','Print of the brake booster label',A6,'#17181a','printed foil','detailed',SQ+'; wording from a close-up')
def _():
    c,ta,up,n=LBF();P=lpl(c,ta,n,2.6);f=lambda s,x,y,h,k='regular',fo='DejaVu Sans Mono':cq.Workplane(P).center(x,y).text(s,h,.45,halign='left',valign='center',font=fo,kind=k,combine=False)
    T=[f('Lucas',-32,5.8,5.6,'bold','DejaVu Sans'),f('LSC 80',10,6,4.2),f('3433-',10,1.4,3.6),f('2228216',10,-2.8,3.6),f('4.5',10,-7,3.6),f('f12K',-4.6,-7.2,3)];x=-32
    for i,w in enumerate((.9,.4,.6,1.2,.4,.8,.4,1.1,.6,.4,.9,.5,1.1,.4,.7)):T.append(cq.Workplane(P).center(x+w/2,-3.4).rect(w,9.4).extrude(.45));x+=w+.7
    w=cq.Workplane(P).center(1.4,2.6);T+=[w.circle(6).circle(5.7).extrude(.45),w.circle(3.4).circle(3.1).extrude(.45)]
    for a in(0,180):T.append(cq.Workplane(P).center(1.4,2.6).transformed(rotate=(0,0,a)).moveTo(.06,.06).lineTo(3.2,.06).threePointArc((3.2*.7071,3.2*.7071),(.06,3.2)).close().extrude(.45))
    return relief(lpl(c,ta,n,0),[(-33,-8.8),(33,-8.8),(33,8.8),(-33,8.8)],T,2.35,2.71,3.05)
MC=V3(389,306,688);MD=unit((-14,134,-3))
@part('brake-master-cylinder','Brake master cylinder',A4,'#bdbbb2','cast aluminum','detailed',SR,pr=True)
def _():
    r=rev(MC,MD,[(0,2.5),(13.4,2.5),(14,0),(17.6,0),(18.6,1.4),(18.6,22),(16,26),(16,58),(18,60),(18,72),(16,74),(16,98),(19,100),(19,134),(0,134)])
    for s,x in((44,1),(92,1)):
        p=MC+MD*s;r=fuse(r,cyl(p,(0,0,1),30,11.6),cyl(p,(1,-.05,.1),31,7.6),hexb(p+unit((1,-.05,.1))*30,(1,-.05,.1),14,9))
    q=MC+MD*127;pl=cq.Plane(origin=tuple(q),xDir=(1,0,0),normal=tuple(MD));r=fuse(r,cq.Workplane(pl).polyline(rnd([(-46,-13),(-16,-24),(16,-24),(46,-13),(46,13),(16,24),(-16,24),(-46,13)],6)).close().extrude(7));return big(cut(r,*[cq.Workplane(pl).center(x,0).circle(4.4).extrude(12,both=True) for x in(-37,37)],rev(MC-MD*.1,MD,[(0,0),(8,0),(8,4),(0,4)])))
RP=[(331.5,370),(412,322),(420,325),(446,425),(441,433),(352,458),(345,454)]
RPI=[(331.5,370),(414,321),(446,430),(352,458)]   # same outline with its four main corners only, for the deep insets inside
def rprof(i):
    P=[np.array(q,float) for q in (RP if i<3 else RPI)];n=len(P);o=[]
    ar=sum(P[k-1][0]*P[k][1]-P[k][0]*P[k-1][1] for k in range(n));sg=1 if ar>0 else -1
    L=[]
    for k in range(n):
        a,b=P[k],P[(k+1)%n];d=(b-a)/np.linalg.norm(b-a);m=np.array([-d[1],d[0]])*sg;L.append((a+m*i,d))
    for k in range(n):
        (a,d),(c,e)=L[k-1],L[k];t=np.linalg.solve(np.array([d,-e]).T,c-a);o.append(tuple(map(float,a+d*t[0])))
    return o
@part('brake-reservoir','Brake fluid reservoir',A4,'#e6dfb8','plastic','detailed',SR,pr=True)
def _():
    a,c=respieces();return big(cut(fuse(a[0],*a[1:]),*c))
def respieces():
    lo=lambda a,b,z0,z1:cq.Workplane('XY',origin=(0,0,z0)).polyline(rprof(a)).close().workplane(offset=z1-z0).polyline(rprof(b)).close().loft(ruled=True)
    def sec(i,r):
        P=rprof(i) if i<3 else [tuple(np.array(q)) for q in rprof(i)];P=[P[k] for k in(0,2,3,5)] if len(P)==7 else P;P=[np.array(q) for q in P];o=[]
        for k in range(4):
            a,b,c=P[k-1],P[k],P[(k+1)%4];u,v=(a-b)/np.linalg.norm(a-b),(c-b)/np.linalg.norm(c-b);h=math.acos(float(u@v))/2;m=(u+v)/np.linalg.norm(u+v);C=b+m*r/math.sin(h);s=b+u*r/math.tan(h)-C;e=b+v*r/math.tan(h)-C
            for t in np.linspace(0,1,8):
                q=s*(1-t)+e*t;q=C+q/np.linalg.norm(q)*r;o.append(tuple(map(float,q)))
        return o
    def stack(S):
        w=cq.Workplane('XY',origin=(0,0,S[0][0])).polyline(sec(*S[0][1:])).close()
        for (z0,*_),(z1,i,r) in zip(S,S[1:]):w=w.workplane(offset=z1-z0).polyline(sec(i,r)).close()
        return w.loft(ruled=True)
    u=stack([(741,3,15),(764,4.4,14),(768,5.3,13.5),(770.6,7.2,12.5),(772.2,9.6,11.5),(773,13,9)])
    m=lambda s:tuple(MC+MD*s-V3(0,0,-22))
    a=[u,stack([(718,9,10),(722,6.4,13),(741.4,2.6,15)]),stack([(739.2,-.8,17),(740.6,-1.2,17)]),stack([(740.4,1.6,16),(741.2,1.6,16)]),stack([(741,-1.2,17),(742.8,-.8,17)]),cyl((356.5,413.6,771),(0,0,1),19,16.4),cyl(m(44),(0,0,1),16,9.4),cyl(m(92),(0,0,1),16,9.4)]
    f=lambda s,x,y,h,d=(0,1,0),al='left',k='regular':cq.Workplane(cq.Plane(origin=(x,y,772.6),xDir=d,normal=(0,0,1))).text(s,h,.95,font='DejaVu Sans',kind=k,halign=al,combine=False)
    T=[f('Lucas',402,428,6,tuple(unit((94,-28,0))),'center','bold')]
    for i,L in enumerate(('WARNING','CLEAN FILLER CAP','BEFORE REMOVING','USE ONLY DOT 4','FLUID FROM A','SEALED CONTAINER')):T.append(f(L,369+i*4.5,383,3.7))
    w=cq.Workplane('XY',origin=(391,372,772.6));T+=[w.circle(6.4).circle(5.8).extrude(1),w.circle(3.6).circle(3.1).extrude(1),w.moveTo(.08,.08).lineTo(3.3,.08).threePointArc((2.33,2.33),(.08,3.3)).close().extrude(1),w.moveTo(-.08,-.08).lineTo(-3.3,-.08).threePointArc((-2.33,-2.33),(-.08,-3.3)).close().extrude(1)]
    return a+T,[stack([(744,5.4,12.6),(764,6.8,11.6),(767,8.2,11),(769.4,11,9),(770.2,14,7)]),stack([(720.4,11.6,8),(724,9.2,10),(744.2,5.6,12.6)]),cyl((356.5,413.6,762),(0,0,1),40,14.4)]
preg_pieces['brake-reservoir']=lambda:tuple(vals(q) for q in respieces())
@part('brake-reservoir-ring','Screw ring of the brake fluid reservoir',A4,'#e9e0b4','plastic','detailed',SR,pr=True)
def _():
    p=(356.5,413.6,775);r=rev(p,(0,0,1),[(16.6,0),(21.4,0),(21.4,13),(19,15),(15.4,15.6),(15.4,24.4),(11,24.4),(11,13),(16.6,12)]);return fuse(r,*[cyl((356.5+21*math.cos(a),413.6+21*math.sin(a),776),(0,0,1),11,1.4) for a in np.arange(.1,6.3,math.pi/10)],cyl((369.6,412.7,793.6),(1,0,0),8,3.6))
@part('brake-reservoir-cap','Float cap of the brake fluid reservoir',A4,'#141517','plastic','detailed',SR,pr=True)
def _():
    r=rev((356.5,413.6,799.6),(0,0,1),[(0,0),(16,0),(17,1),(17,6.4),(15.8,7.6),(13.2,7.6),(12.8,6.4),(0,6.4)]);return r
@part('brake-reservoir-cap-disc','Yellow disc with the brake sign',A4,'#d9b92c','plastic','detailed',SQ,pr=True)
def _():
    p=(356.5,413.6,806.05);r=cyl(p,(0,0,1),.8,12.4);w=cq.Workplane('XY',origin=(p[0],p[1],p[2]+.6));t=[w.circle(4.6).circle(3.5).extrude(.7)]
    for s in(1,-1):t.append(w.moveTo(s*6.4*math.cos(1),6.4*math.sin(1)).threePointArc((s*6.4,0),(s*6.4*math.cos(1),-6.4*math.sin(1))).lineTo(s*7.6*math.cos(1),-7.6*math.sin(1)).threePointArc((s*7.6,0),(s*7.6*math.cos(1),7.6*math.sin(1))).close().extrude(.7))
    return fuse(r,*t)
@part('brake-level-plug','Plug of the brake fluid level switch',A6,'#1a1b1d','plastic','detailed',SR,pr=True)
def _():
    d=unit((64,8,2.4));p=V3(376,413,793.4);x,y,z=d,unit(np.cross((0,0,1),d)),None;P=cq.Plane(origin=tuple(p),xDir=tuple(y),normal=tuple(d));r=fil(cq.Workplane(P).rect(10.4,11).extrude(56),1.4,'not(#Y or #X)') if 0 else cq.Workplane(P).rect(10.4,11).extrude(56)
    r=fuse(r,cq.Workplane(cq.Plane(origin=tuple(p+d*50),xDir=tuple(y),normal=tuple(d))).rect(12.6,13).extrude(15));k=[]
    for s in(4,18,32,44):r=fuse(r,cq.Workplane(cq.Plane(origin=tuple(p+d*s),xDir=tuple(y),normal=tuple(d))).rect(12.4,12.6).extrude(3))
    for s in(9,23):k.append(cq.Workplane(cq.Plane(origin=tuple(p+d*s+V3(0,0,4.6)),xDir=tuple(d),normal=(0,0,1))).center(3.4,0).rect(6.6,2.2).extrude(4))
    return cut(r,*k,cq.Workplane(cq.Plane(origin=tuple(p+d*66),xDir=tuple(y),normal=tuple(-d))).rect(9.6,9.8).extrude(5))
wire2('brake-level-wire-brown','Brown wire of the brake fluid level switch',[(438,419,796),(446,421,794),(450,424,785),(450,427,768),(449,430,745),(449,432,722)],1.1,'#6e4630',SQ)
wire2('brake-level-wire-violet','Violet wire of the brake fluid level switch',[(438,422.6,796),(447,424.6,795),(452.6,427,786),(452.6,430,768),(451.6,433,745),(451.6,435,722)],1.1,'#6b3f7c',SQ)
# ---- ABS
@part('abs-unit','ABS valve block',A4,'#9c9a92','aluminum','detailed',SQ,note='Top and engine side from photos; lower half is out of sight.')
def _():
    r=polyprism([(331,238),(331,277),(442,275),(449,232),(430,228),(345,231)],566,640);r=fuse(r,box(392,440,214,232,590,634),box(346,386,220,234,600,632))
    c=[cyl((345.9,238,620),(0,0,1),30,2.6),cyl((387.3,240,620),(0,0,1),30,2.6),cyl((425,238,620),(0,0,1),30,2.6)]
    for i in range(6):c.append(cyl((352+i*15,281,625),(0,-1,0),10,2.8))
    P=lambda s,x,y,h:cq.Workplane(cq.Plane(origin=(x,y,640.4),xDir=(1,0,0),normal=(0,0,1))).text(s,h,-1,font='DejaVu Sans',combine=False)
    return big(cut(r,*c,P('HR',404,262,7),P('HL',404,250,7),P('0265 214',352,258,5)))
@part('abs-motor','ABS pump motor',A4,'#2a2b2d','steel','detailed',SQ,note='Lower part is a guess.')
def _():return rev((386,252,565.6),(0,0,-1),[(0,0),(36,0),(38,2),(38,52),(35,57),(14,59),(12,63),(0,63)])
@part('abs-solenoid-cover','Black valve cover of the ABS unit',A4,'#1d1e20','plastic','detailed',SQ,pr=True)
def _():
    r=fil(box(336,440,277.6,318,574,628),4,'|Y');return fuse(r,*[box(350+i*18,352+i*18,318,320,580,622) for i in range(5)],fil(box(404,436,296,318,628,644),2,'|Z'))
PR=[('front-left',[(424,214,626),(424,196,626),(424,172,624),(430,150,612),(446,128,590)]),('front-right',[(406,214,626),(406,192,626),(400,168,632),(380,150,636),(330,140,620),(300,138,590)]),
 ('rear-left',[(361,220,622),(361,204,628),(356,196,640),(354,205,652),(358,240,655),(361,300,654),(362,345,650),(366,400,640),(368,452,630)]),('rear-right',[(376,220,622),(376,202,628),(378,192,642),(383,202,654),(388,240,656),(392,300,654),(393,345,650),(392,400,640),(390,452,628)]),
 ('master-front',[(429.4,347.6,691),(446,346,692),(462,336,688),(468,312,678),(466,290,662),(458,270,652),(446,258,650),(436,252,646),(432,250,638)]),('master-rear',[(424.4,395.6,690.6),(440,396,692),(458,386,688),(474,350,672),(476,312,656),(470,284,640),(462,262,632),(452,252,628),(446,250,626)])]
for k,ps in PR:
    def _m(k=k,ps=ps):
        @part('brake-pipe-'+k,'Brake pipe, '+k.replace('-',' '),A4,'#3a3c3f','coated steel','detailed',SQ,note='Ends seen in photos, the run between them is partly a guess.')
        def _():
            r=tube(ps,2.9)
            if k.startswith('front') or k.startswith('rear'):p=V3(*ps[0]);r=fuse(r,hexb(p+V3(0,.2,0),(0,-1,0),12,13))
            return r
    _m()
# ---- purge valve
@part('purge-valve','Fuel vapor valve',A6,'#46474a','plastic','detailed',SR,pr=True)
def _():
    r=rev((389,141,632),(0,0,1),[(0,0),(12,0),(14,4),(19,6),(19,60),(18.4,62),(18.4,86),(19.6,87),(19.6,90),(18,91.4),(0,91.4)]);return fuse(r,fil(box(380,398,133,149,722,738),2,'|Z'),cyl((389,160,714),(0,1,0),14,5),rev((389,158,714),(0,1,0),[(0,0),(5,0),(5,10),(6.2,12),(5,16),(0,16)]))
@part('purge-valve-plug','Plug of the fuel vapor valve',A6,'#5d6063','plastic','detailed',SR,pr=True)
def _():
    r=fil(box(373,401,131,153,738.2,752),2,'|Z');r=fuse(r,*[box(375,396,133+i*2.6,134.3+i*2.6,751,753) for i in range(7)],box(401,406,136,148,734,749),box(366,374,138,146,741,747));return cut(r,box(397.5,399.5,139,145,748,756))
@part('purge-valve-hose','Hose from the fuel vapor valve',A6,'#3b3c3f','rubber','detailed',SQ,note='Its far end is out of sight.')
def _():return tube([(389,166,714),(388,190,715),(380,222,716),(366,256,712),(346,290,700),(326,316,684)],6.6)
@part('purge-valve-bracket','Bracket of the fuel vapor valve',A6,Bk,'plastic','detailed',SR,note='Its foot on the frame rail is a guess.')
def _():
    r=polyprism(rnd([(372,122),(404,122),(424,146),(424,170),(398,176),(372,166)],6),676,679);r=cut(r,cyl((389,141,670),(0,0,1),16,18.9));return fuse(r,rev((389,141,668),(0,0,1),[(19.1,0),(21,0),(21,11),(19.1,11)]),box(396,424,167,169.6,560,679))
# ---- dipstick
@part('dipstick','Oil dipstick handle',A4,'#c3202a','plastic','detailed',SR,pr=True)
def _():
    n=unit((.86,-.1,.5));c=V3(238,227.6,763);u=unit(V3(4,-2.6,-34));r=rev(c-n*2.6,n,[(9.6,0),(14,0),(14.6,1.2),(14.6,4),(14,5.2),(9.6,5.2)]);P=cq.Plane(origin=tuple(c+u*12),xDir=tuple(unit(np.cross(u,n))),normal=tuple(n))
    s=cq.Workplane(P).transformed(offset=(0,0,-2.6)).polyline([(-5.6,22),(5.6,22),(3.4,9),(4,-2),(-4,-2),(-3.4,9)]).close().extrude(5.2);q=c+u*33;r=fuse(r,s,rev(q,u,[(0,-3),(7,-3),(8,-1.4),(8,3),(7,4.4),(0,4.4)]));w=cq.Workplane(P).transformed(offset=(0,0,1.4)).polyline([(-2.4,17),(2.4,17),(1.6,4),(-1.6,4)]).close().extrude(4);return cut(r,w)
@part('dipstick-tube','Tube of the oil dipstick',A4,'#2a2b2d','steel','detailed',SQ,note='Lower part is out of sight.')
def _():
    c=V3(238,227.6,763);u=unit(V3(4,-2.6,-34));q=c+u*38;return fuse(rev(q,u,[(4.4,0),(7.2,0),(7.2,16),(5,18),(4.4,18)]),tube([tuple(q+u*16.6),tuple(q+u*60),tuple(q+u*110),(246,214,560)],4.6))
# ---- solenoid behind the engine
@part('rear-solenoid','Solenoid valve behind the engine',A4,'#9fb0b8','zinc plated steel','detailed',SQ,note='Its job is not confirmed.')
def _():return rev((166,404,670),(0,0,1),[(0,0),(17,0),(17,42),(16,44),(14,44.4),(13.4,47),(10,48),(9.4,51),(0,51)])
@part('rear-solenoid-body','Lower half of the solenoid valve',A4,'#26272a','plastic','detailed',SQ,note='Lower part is a guess.')
def _():return fuse(rev((166,404,630),(0,0,1),[(0,0),(15,0),(19,6),(19,39.6),(0,39.6)]),fil(box(140,152,394,414,664,690),2,'|X'),cyl((178,404,646),(1,0,0),26,6))
@part('rear-solenoid-bracket','Steel bracket behind the engine',A4,'#c0c2be','zinc plated steel','detailed',SQ)
def _():
    pl=cq.Workplane('XZ',origin=(0,425,0)).polyline(rnd([(184,694),(188,712),(204,714),(210,708),(222,706),(226,690),(236,676),(236,664),(214,664),(214,672),(206,672),(206,664),(190,664),(190,672),(184,672)],1.6)).close().extrude(2);return fuse(pl,box(186,222,423,452,702,704.4),box(184,186.4,423,446,672,702))
