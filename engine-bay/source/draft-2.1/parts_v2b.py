"""Second draft, intake, reservoir, hoses and radiator corner: measured in the scan and in the calibrated photos."""
from hlp import *
from preg import *
A2='Air intake';A3='Cooling';A4='Engine';A5='Charging and belts';A6='Wiring and small parts'
Zn='#c9cbc8';SP='engine bay LiDAR scan and close-up photos of this car'
MC=(336,716)
@part('air-meter','Air flow meter',A2,'#2b2b2c','plastic','detailed',SP+', inlet by calipers',pr=True)
def _():
    b=rev((336,-125,716),(0,1,0),[(37.4,0),(38.6,0),(39.6,.7),(39.88,1.6),(39.88,2.6),(39.2,3.6),(39.2,20),(40.4,20.8),(40.4,22),(43.6,22.6),(44.6,23.6),(44.6,25.6),(43.4,26.6),(42.2,27),(41.2,31),(40,33),(40,99),(40.9,100),(40.9,103),(39.4,104),(39.4,113),(40.2,114),(40.2,118),(39.4,119),(36.5,119),(36.5,31),(37.4,30)])
    # clip flange with two hollow posts for the spring clips
    e=plane((336,-102.8,716),(0,1,0)).polyline([(-55,-7.5),(-55,7.5),(-50,10.5),(-43,17),(-35,25),(-24,37),(24,37),(35,25),(43,17),(50,10.5),(55,7.5),(55,-7.5),(50,-10.5),(43,-17),(35,-25),(24,-37),(-24,-37),(-35,-25),(-43,-17),(-50,-10.5)]).close().extrude(3.4)
    po=[]
    for s in(-1,1):
        q=cq.Workplane('XY',origin=(0,0,707)).polyline([(s*41,-103),(s*55,-103),(s*55,-99),(s*50,-90),(s*41,-76)]).close().extrude(18).translate((336,0,0));k=cq.Workplane('XY',origin=(0,0,709)).polyline([(s*43.5,-101),(s*53,-101),(s*52.6,-99),(s*48,-91),(s*43.5,-83)]).close().extrude(14).translate((336,0,0));po.append(cut(q,k))
    e=cut(fuse(e,*po),cyl((336,-128,716),(0,1,0),120,38.6))
    # electronics box with its raised wall and the plug collar
    base=polyprism(rnd([(317.5,-80),(317.5,-12),(369,-12),(369,-80)],5),738,767.5)
    base=cut(base,cyl((336,-130,716),(0,1,0),200,38.6));col=cyl((362,-59,757),(1,0,0),8,16.5).union(cyl((369,-59,757),(1,0,0),1.6,20))
    sock=cyl((369,-59,757),(1,0,0),13,15.2)
    pad=polyprism(rnd([(317,-80),(319,-86),(325,-89.5),(335,-89.5),(340.5,-95.5),(344,-97),(364,-97),(368.6,-94),(369,-80)],3),748,759).cut(cyl((336,-130,716),(0,1,0),200,38.6))
    ear=polyprism(rnd([(320,-70),(309.5,-64.5),(308,-61),(309.5,-57),(320,-51)],2),746,759).cut(cyl((336,-130,716),(0,1,0),200,38.6))
    r=fuse(b,e,base,pad,ear,col,sock)
    r=cut(r,cyl((372,-59,757),(1,0,0),15,12.6),*[cyl((x,y,749),(0,0,1),12,1.7) for x,y in((345.2,-86.4),(363.2,-91),(312.4,-60.8))])
    pins=[box(371,380,-59-8+i*4-.5,-59-8+i*4+.5,756.4,757.6) for i in range(5)];r=fuse(r,*pins)
    # screw tower that holds the lid corner, ribs beside the box
    r=fuse(r,cyl((345.2,-86.4,759),(0,0,1),5.2,4.4).cut(cyl((345.2,-86.4,749),(0,0,1),20,1.7)),*[box(319+i*0,321.4,y,y+1.6,722,745).cut(cyl((336,-130,716),(0,1,0),200,38.6)) for i,y in enumerate((-30,-24))])
    return big(r)
@part('air-meter-screen','Flow screen of the air flow meter',A2,'#6b6d70','steel wire','detailed',SP,pr=True)
def _():
    c=cyl((336,-110,716),(0,1,0),2.2,37.2);g=[]
    for i in range(-10,11):
        for s in(1,-1):g.append(box(-60,60,-.55,.55,-.42,.42).translate((0,0,i*5.1)).rotate((0,0,0),(0,1,0),45*s).translate((336,-109+.35*s,716)))
    g=fuse(g[0],*g[1:]);ring=rev((336,-110.2,716),(0,1,0),[(35.8,0),(37.2,0),(37.2,2.4),(35.8,2.4)]);return big(fuse(cq.Workplane(obj=g.val().intersect(cyl((336,-120,716),(0,1,0),20,36.6).val())),ring))
@part('air-meter-plate','Metal plate under the air meter lid',A2,'#b6b7b5','aluminum','detailed',SP,pr=True)
def _():
    o=[(317.2,-79),(318.6,-86),(324.6,-90),(334.8,-90),(339.6,-95),(343.4,-97.4),(364,-97.4),(368.6,-94.6),(369,-82),(369,-12),(317.2,-12),(317.2,-50),(309.4,-56.6),(308,-60.8),(309.6,-64.8),(317.2,-70.6)]
    r=polyprism(rnd(o,3),759,761.2);w=polyprism(rnd([(320.5,-86.5),(325.6,-89.2),(334.4,-89.2),(338.4,-93.2),(334,-84),(322,-83)],1.5),761,765.4);w=cut(w,polyprism(rnd([(322.2,-85.6),(326.2,-88),(334,-88),(336.4,-90.4),(333,-85.6),(323,-84.4)],1),762,767));r=fuse(r,w)
    r=fuse(r,rev((357,-92,761),(0,0,1),[(0,0),(3.1,0),(3.1,.7),(2.3,.7),(2.3,.3),(0,.3)]))
    return cut(r,*[cyl((x,y,740),(0,0,1),40,q) for x,y,q in((345.2,-86.4,5.6),(363.2,-91,1.9),(312.4,-60.8,1.9))],polyprism(rnd([(324,-78),(324,-18),(362,-18),(362,-78)],4),750,770))
@part('air-meter-lid','Lid of the air flow meter',A2,'#232426','plastic','detailed',SP,pr=True)
def _():
    o=rnd([(318.4,-80),(318.4,-15),(368.6,-15),(368.6,-80),(362,-84.6),(352,-86),(349.4,-92),(344,-93.6),(338.6,-90.6),(338,-84.6),(330,-83.6),(323,-84.4)],4)
    r=polyprism(o,761.2,764.4);t=fil(polyprism(rnd([(318.8,-82.4),(318.8,-15.4),(368.2,-15.4),(368.2,-82.4)],6),764.2,771.4),1.2,'>Z');r=fuse(r,t)
    r=cut(r,polyprism(rnd([(324,-76.5),(324,-20.5),(361.5,-20.5),(361.5,-76.5)],2.5),770,775),cyl((345.2,-86.4,750),(0,0,1),14.2,2.1),cyl((345.2,-86.4,763.2),(0,0,1),12,4.9))
    r=fuse(r,polyprism(rnd([(325.4,-75.1),(325.4,-21.9),(360.1,-21.9),(360.1,-75.1)],2),769.5,770.5))
    r=cut(r,*[cyl((x,y,763.6),(0,0,1),3,2.1) for x,y in((338.4,-85.6),(353,-86.2))])
    # flow arrow
    ar=fuse(box(342.6,344,-68,-44,770,771).union(plane((343.3,-41,770),(0,0,1)).polyline([(-4,-4),(4,-4),(0,4)]).close().extrude(1)),box(338,349,-66,-64.8,770,771));return fuse(r,ar)
for i,(x,y,z) in enumerate(((345.2,-86.4,763.2),(363.2,-91,761.2),(312.4,-60.8,761.2))):
    @part(f'air-meter-screw-{i+1}',f'Torx screw {i+1} of the air flow meter',A2,'#d3cfb8','zinc plated steel','detailed',SP)
    def _(x=x,y=y,z=z):
        s=rev((x,y,z),(0,0,1),[(0,-9),(1.6,-9),(1.6,0),(4.2,0),(4.5,.6),(4.2,1.9),(3,2.7),(0,2.9)]);k=[cyl((x+1.35*math.cos(a),y+1.35*math.sin(a),z+1.2),(0,0,1),3,.55) for a in np.arange(0,6.2,math.pi/3)];return cut(s,cyl((x,y,z+1.2),(0,0,1),3,1.35),*k)
@part('air-meter-plug','Plug on the air flow meter',A6,'#4c4a49','plastic','detailed',SP,pr=True)
def _():
    r=rev((371,-59,757),(1,0,0),[(16,0),(21.6,0),(22.4,.8),(22.4,10.6),(23,11),(23,26),(22.2,27),(18.4,27),(18.4,29),(12,29),(12,13.6),(16,13.6)])
    g=[]
    for i in range(16):
        a=22.5*i;g.append(box(383.1,397.6,-1.05,1.05,22.35,24).rotate((0,0,0),(1,0,0),a).translate((0,-59,757)))
    r=cut(r,*g);return r
@part('air-meter-elbow','Elbow and bellows on the air meter plug',A6,'#6a6765','rubber','detailed',SP,pr=True)
def _():
    # faceted elbow head
    h=cq.Workplane('XY',origin=(0,0,741)).polyline(rnd([(399.6,-76),(399.6,-43),(411,-43),(417,-48),(424,-60),(423.4,-73),(420,-77)],1.6)).close().extrude(30)
    h=h.intersect(cq.Workplane('XZ',origin=(0,-90,0)).polyline(rnd([(399.6,741),(399.6,771),(413,771),(424,760),(424,747),(420,741)],1.6)).close().extrude(-60))
    lp=cyl((397.2,-59,757),(1,0,0),3.2,15.8)
    e=cq.Edge.makeSpline([V(414,-68,748),V(414.6,-73,738),V(413,-76,728),V(409.6,-75,717),V(406,-71.5,707),V(403.6,-67,697)]);w=[]
    rs=[10.4,10.2,9.8,12,12,9.4,11.4,11.4,9,10.6,10.6,8.6,9.6,9.6,8,7.6]
    for i,q in enumerate(rs):
        s=i/(len(rs)-1);w.append(cq.Wire.makeCircle(q,e.positionAt(s),e.tangentAt(s)))
    b=cq.Workplane(obj=cq.Solid.makeLoft(w,False));return big(fuse(h,lp,b))
@part('air-meter-cable','Taped cable of the air meter plug',A6,'#19191a','tape-wrapped cable','detailed',SP)
def _():
    r=tube([(403.8,-67.4,698),(401,-61,684),(398,-54,670),(394,-44,652),(388,-30,632),(384,-12,618)],5.6)
    t=unit((-3,7,-14));return fuse(r,rev((402.6,-64.6,692),t,[(0,0),(6.3,0),(6.3,9),(0,9)]))
@part('air-meter-tie','Cable tie with its loose end',A6,'#141415','nylon','detailed',SP,pr=True)
def _():
    t=unit((-3,7,-14));p=np.array([400.6,-60,682.5]);r=rev(p,t,[(6.4,0),(7.6,0),(7.6,4.6),(6.4,4.6)]);h=fil(box(-3.2,3.2,-4,4,-3,3.4),.8).translate((407,-66.5,679.5));r=fuse(r,h)
    e=cq.Edge.makeSpline([V(407,-66.5,679.5),V(412,-73,668),V(417.5,-79.5,648),V(422,-84,624),V(426,-87,598)]);w=[]
    for i in range(9):
        s=i/8;c=e.positionAt(s);d=e.tangentAt(s);x=np.cross(np.array(d.toTuple()),[1,0,.2]);k=2.3 if i<8 else 1.3
        w.append(cq.Workplane(cq.Plane(origin=c.toTuple(),xDir=tuple(map(float,x)),normal=d.toTuple())).rect(2*k,1.2).wires().val())
    return big(fuse(r,cq.Workplane(obj=cq.Solid.makeLoft(w,False))))
# ---- idle valve
IN=unit((.12,-.25,.96));IO=np.array([252.5,-33,696.3])
def ip(u,v,h=0):
    a,b,c=frame(IN,(1,0,0));return IO+a*u+b*v+c*h
def iflat(p,h0,h1,r=0):
    a,b,c=frame(IN,(1,0,0));q=rnd(p,r) if r else p;return cq.Workplane(cq.Plane(origin=tuple(IO+c*h0),xDir=tuple(a),normal=tuple(c))).polyline([tuple(map(float,k)) for k in q]).close().extrude(h1-h0)
@part('idle-valve','Idle air valve with its flange',A2,'#4d4a48','plastic','detailed',SP,note='Likely the idle air valve; not confirmed. The underside is a guess.')
def _():
    d=rev(IO,IN,[(0,-12),(23.6,-12),(23.6,-7.6),(20.4,-7),(20.2,-1),(19.4,0),(0,0)])
    fl=[(27.4*math.cos(a),27.4*math.sin(a)) for a in np.arange(-2.5,1.75,.18)]+[(-9,26),(-22,22.5),(-31,19),(-41,15),(-44,8),(-43,0),(-37,-6),(-29,-12)]
    f=iflat(fl,-22,-11.4);r=fuse(d,f,rev(IO,IN,[(0,-44),(17,-44),(19,-42),(19,-30),(22.6,-26),(23.4,-21),(0,-21)]))
    sk=iflat(rnd([(27,-8),(24,-16),(10,-26.5),(-8,-26.5),(-29,-12.4),(-43,0),(-44,7),(-42,8.5),(-28,-8),(-7,-22),(9,-22),(20,-13),(23,-6)],1.2),-44,-18);r=fuse(r,sk)
    r=fuse(r,rev(ip(-10.5,-3.2),IN,[(0,-1),(4,-1),(4,1.4),(2.8,3),(0,3.6)]),rev(ip(2.4,-8.8),IN,[(0,-1),(4,-1),(4,1.4),(2.8,3),(0,3.6)]))
    r=cut(r,iflat(rnd([(-40,2.5),(-40,12),(-32,14),(-31,5)],1.5),-30,-6),cyl(ip(-1.6,6.6,-9),IN,14,2.2),cyl(ip(-1.6,6.6,-1.4),IN,4,4.2))
    # plug base on top
    r=fuse(r,iflat(rnd([(3,12),(12.6,3.6),(20,10),(13.5,24),(2,21)],1.2),-3,8));return big(r)
@part('idle-valve-screw','Hollow rivet of the idle valve',A2,'#c9c7bd','steel','detailed',SP)
def _():return rev(ip(-1.6,6.6,-8.4),IN,[(0,0),(2.1,0),(2.1,6.8),(4.1,7.2),(4.1,8.6),(3.2,9.2),(2.2,8.4),(1.5,6),(0,6)])
@part('idle-valve-plug','Plug of the idle valve',A6,'#2a2a2c','plastic','detailed',SP,pr=True)
def _():
    p=ip(10.6,13.6,7.6);r=cut(iflat(rnd([(1,12),(12.4,1.6),(21.4,10),(14,26),(1,22.6)],1.6),7.6,21),iflat(rnd([(3,13),(8,8),(11,12),(5,18)],1),17,30));r=fuse(r,rev(p,IN,[(0,8),(9.6,8),(9.6,14),(10.6,15),(10.6,20),(9.6,21),(9,25),(0,25)]))
    a,b,c=frame(IN,(1,0,0));g=[]
    for i in range(20):
        k=i*math.pi/10;g.append(cyl(p+a*10.8*math.cos(k)+b*10.8*math.sin(k)+c*15.6,IN,4,.55))
    return cut(r,*g)
@part('idle-valve-boot','Corrugated elbow on the idle valve plug',A6,'#5a5856','rubber','detailed',SP,pr=True)
def _():
    e=cq.Edge.makeSpline([V(*ip(10.6,13.6,30)),V(262,-23,738),V(254,-24,746),V(242,-26,743),V(231,-27.5,732),V(226,-27,721),V(222,-23,712)]);w=[]
    pr=[(0,10.6),(.06,11.4),(.13,11.2)]
    for i in range(11):
        s=.18+.052*i;pr+=[(s,9.2),(s+.018,10.9),(s+.034,10.9)]
    pr+=[(.78,9.4),(.82,11.2),(.93,10.8),(1,7.6)]
    for s,q in pr:w.append(cq.Wire.makeCircle(q,e.positionAt(s),e.tangentAt(s)))
    return cq.Workplane(obj=cq.Solid.makeLoft(w,True))
@part('idle-valve-cable','Cable from the idle valve boot',A6,'#1a1a1b','tape-wrapped cable','detailed',SP)
def _():return tube([(222.4,-23.6,713),(219,-19,704),(216,-14,690),(212,-6,672),(204,6,656)],5)
@part('idle-valve-bracket','Slotted bracket beside the idle valve',A2,'#8b8985','steel','detailed',SP,pr=True)
def _():
    # thin strip that hangs from the flange, seen edge-on from above and face-on from the front
    a=np.array([231,-55,650]);n=unit((.1,-.93,.35));u=unit((.36,.35,.86));u=unit(u-u@n*n);s=np.cross(n,u);pl=cq.Plane(origin=tuple(a),xDir=tuple(u),normal=tuple(n))
    r=cq.Workplane(pl).slot2D(42,12).extrude(1.8);r=cut(r,cq.Workplane(pl).center(-5,0).rect(13,3.6).extrude(5))
    top=a+u*17;b=trapbend(top,n,u,s);return fuse(r,b)
def trapbend(p,n,u,s):
    q=[(-6,0),(3,0),(7,-5),(9,-13),(7.2,-13.6),(5.4,-6),(2.2,-1.8),(-6,-1.8)]
    return cq.Workplane(cq.Plane(origin=tuple(p+n*1.8),xDir=tuple(u),normal=tuple(np.cross(u,n)))).polyline(q).close().extrude(5.6,both=True)
@part('idle-valve-hose','Hose below the idle valve',A2,'#232322','rubber','detailed',SP,note='Its lower half is hidden, so that run is a guess.')
def _():
    p=ip(0,0,-38);return tube([p,ip(0,0,-60),(243,-24,622),(240,-20,598),(232,-8,574),(214,14,560)],16.4,13)
# ---- reservoir under the air meter
@part('steering-reservoir','Fluid reservoir under the air meter',A4,'#151618','plastic','detailed',SP,note='Likely the power steering reservoir; below the two bands is a guess.')
def _():
    return rev((240,4,0),(0,0,1),[(0,352),(40,352),(46,356),(49,364),(50.5,440),(53.5,444),(56.6,446),(56.9,451),(56.6,456),(54.6,457.6),(54.4,462),(56,463.4),(56.2,470),(55.4,474.6),(53.6,476),(53.8,478.4),(52.6,484),(48.6,490),(44,494.4),(41.8,499),(41.8,502.6),(40.6,504.4),(36.6,504.8),(36.6,496),(0,496)])
@part('steering-reservoir-cap','Star-ribbed cap of the reservoir',A4,'#1b1c1e','plastic','detailed',SP,pr=True)
def _():
    r=rev((240,4,0),(0,0,1),[(0,497),(36,497),(36,511),(38.4,511.4),(38.4,514.6),(37,515.6),(0,516.6)])
    b=[]
    for i in range(8):
        a=45*i+90;b.append(polyprism(rnd([(12,-6),(17,-3.4),(22,-2.1),(36.4,-1.9),(36.4,1.9),(22,2.1),(17,3.4),(12,6)],.6),514,525.4).rotate((0,0,0),(0,0,1),a).translate((240,4,0)))
    hub=polyprism([(x,y) for i in range(8) for x,y in((21*math.cos(math.radians(45*i+90)),21*math.sin(math.radians(45*i+90))),(17*math.cos(math.radians(45*i+112.5)),17*math.sin(math.radians(45*i+112.5))))],514,526.4).translate((240,4,0))
    return fuse(r,hub,*b)
@part('steering-reservoir-band','Clamp ring of the reservoir',A4,'#3a3b3d','steel','detailed',SP)
def _():
    r=rev((240,4,445),(0,0,1),[(56.9,1),(58,1),(58,10.4),(56.9,10.4)]);p=np.array([291,-23,449.6]);return fuse(r,box(-3,14,-2,2,-4,5).translate((57,0,451)).rotate((0,0,0),(0,0,1),-30).translate((240,4,0)),cyl(np.array([240+66*math.cos(-.52),4+66*math.sin(-.52),450.6])-np.array([.5,.866,0])*7,(.5,.866,0),14,3))
# ---- hoses
@part('upper-radiator-hose','Upper radiator hose',A3,'#33302e','rubber','detailed',SP)
def _():
    c=[(334,-402,672),(331.5,-385,672),(326,-366,671),(315,-352,669),(302,-345.5,667),(284,-341.5,664),(265,-339,661),(247,-333,657.5),(231,-325,654),(217,-314.5,650),(205,-306,647),(189,-298,643),(170,-294,640),(145,-292.4,638),(120,-292,637),(96,-292,637),(80,-292.2,637.2),(66,-292.4,637.6),(50,-292.6,638),(34,-292.8,638.6),(24,-292.9,639),(8,-293,640)]
    r=[21.4,21.4,21.8,22.2,22,21.6,21.4,21.2,21.2,21.2,21.2,21,20.8,20.6,20.6,20.8,21.6,23.6,24.8,24.8,24.4,24.2]
    q=vtube(c,r);bore=vtube([(334.6,-404,672)]+c[1:-1]+[(5,-293,640.2)],[17]*len(c));return big(cut(q,bore))
@part('upper-hose-clamp-engine','Worm clamp at the engine end of the hose',A3,'#d2d4d2','stainless steel','detailed',SP,pr=False)
def _():return worm((24,-292.9,639),(-1,0,.03),24.7,157,w=12,x=(0,0,1),sl=21)
@part('radiator-hose-clamp','Clamp at the radiator end of the hose',A3,Zn,'stainless steel','detailed',SP)
def _():
    d=unit((-.09,1,0));p=np.array([332.6,-391,672]);r=rev(p,d,[(21.5,0),(22.5,0),(22.5,9),(21.5,9)])
    a=[flat([(-4.5,-4),(4.5,-4),(4.5,4),(-4.5,4)],p+d*4.5+np.array([0,0,24.2]),(0,0,1),2.4,x=d)]
    b=flat([(-2.6,-9),(2.6,-9),(2.6,-7.4),(-2.6,-7.4)],p+d*4.5+np.array([0,0,22.6]),(0,0,1),3.4,x=d);return fuse(r,*a,b)
@part('water-outlet','Coolant outlet at the front of the engine',A4,'#1c1d1f','plastic','detailed',SP,note='Only its top shows between the hose and the engine; the rest is a guess.')
def _():return cut(fuse(tube([(12,-293,640),(-6,-291,642),(-24,-278,648),(-38,-258,652)],20.4),rev((9,-293,640),(-1,0,0),[(0,0),(23.6,0),(23.6,3),(0,3)])),cyl((20,-293,640),(-1,0,0),20,17))
@part('radiator-vent-hose','Small hose at the radiator top',A3,'#3a3b3d','rubber','detailed',SP)
def _():
    c=[(325,-414,702.6),(325,-404,702.6),(325,-394,702.2),(323.6,-385,701.4),(319,-376.6,700.4),(311,-371.6,699.6),(301,-369.4,699.2),(291,-368.6,699.6),(281,-369.8,700.4),(272,-373,701.4),(262,-377.6,702)];r=[9.4,9,8.8,8.8,8.8,8.8,8.6,8.6,8.8,9.2,9.4]
    return big(cut(vtube(c,r),vtube([(325,-416,702.6)]+c[1:-1]+[(260.4,-378.4,702)],[5.4]*len(c))))
@part('radiator-vent-clamp','Clamp of the small radiator hose',A3,'#d9dad8','stainless steel','detailed',SP)
def _():
    p=np.array([325,-410.6,702.6]);r=rev(p,(0,1,0),[(9.2,0),(10,0),(10,7.6),(9.2,7.6)]);return fuse(r,fil(box(327,334,-411.4,-402.4,708.4,713),.8))
@part('radiator-vent-fitting','Fitting for the small radiator hose',A3,'#232427','plastic','detailed',SP)
def _():
    r=fuse(cyl((325,-424,702.6),(0,1,0),22,5.2),rev((325,-419.4,702.6),(0,1,0),[(0,0),(10.6,0),(10.6,3),(0,3)]));return fuse(r,fil(box(304,336.4,-433,-417.6,684,713.6),1.4,'|Z'))
def hclip(y,x,z,tail):
    r=rev((x,y-4,z),(0,1,0),[(15.3,0),(16.5,0),(16.5,8),(15.3,8)]);b=fil(box(x+4,x+15,y-6.5,y+6.5,z+12,z+20.5),1.2,'|Z');b=cut(b,box(x+6.4,x+12.6,y-3,y+3,z+17.6,z+22));t=fil(box(x+13,x+13+tail,y-3.6,y+3.6,z+12.4,z+15.2),1.4,'|Z');g=[box(x+15+i*2.2,x+16+i*2.2,y-2.6,y+2.6,z+14.7,z+16) for i in range(int((tail-3)/2.2))]
    return big(fuse(r,b,cut(t,*g) if g else t))
@part('hose-tie-front','Front tie on the rail hose',A6,'#5b5a57','plastic','detailed',SP,pr=True)
def _():return hclip(-315,335.2,461,26)
@part('hose-tie-rear','Rear tie on the rail hose',A6,'#5b5a57','plastic','detailed',SP,pr=True)
def _():return hclip(-168,338,459.5,18)
@part('rail-hose','Hose along the left frame rail',A3,'#3a3632','rubber','detailed',SP)
def _():
    c=[(300,-350,462),(313,-348,463),(325,-340,463),(332,-329,462),(335,-315,461),(336.6,-290,460.4),(337.4,-250,460),(338,-210,459.8),(338,-168,459.5),(337,-120,457.5),(334.6,-70,452),(331,-30,443),(325,4,434),(314,32,428),(297,54,428),(276,70,430)];return big(cut(vtube(c,[15.2]*len(c)),vtube([(297,-350.2,461.8)]+c[1:-1]+[(272,72.6,430.3)],[11.2]*len(c))))
@part('fuel-hose','Fuel hose',A6,'#4a443d','rubber','detailed',SP)
def _():return tube([(287.6,-40,664),(287.4,-41,630),(286.6,-45,598),(284.6,-55,572),(282.6,-72,558.6),(283,-88,556.4),(289,-102.4,554.6),(301,-110.6,552.4),(318,-112.6,552.4),(334,-110,553.4),(346.4,-102.6,554.4),(353.4,-91,554.8),(356.6,-78,555.6)],7.2,4)
@part('fuel-hose-clamp','Clamp at the end of the fuel hose',A6,'#8f8a75','zinc plated steel','detailed',SP)
def _():
    d=unit((3.2,13,.8));p=np.array([355.4,-83,555.3]);r=rev(p,d,[(7.3,0),(8.2,0),(8.2,8),(7.3,8)]);return fuse(r,fil(box(-3.4,3.4,-4,4,7.6,12.4),.8).translate(tuple(p+d*4)),cyl(p+d*4+np.array([-6,0,10.4]),(1,0,0),13,1.8))
@part('fuel-pipe-end','Plastic pipe behind the fuel hose',A6,'#161617','plastic','detailed',SP)
def _():return fuse(cyl((354.6,-86,555.1),(3.2,13,.8),40,4),rev((359.6,-66.4,556.3),(3.2,13,.8),[(0,0),(6.4,0),(6.4,22),(0,22)]))
@part('fuel-pipe','Hose with crimped sleeve beside the alternator',A6,'#26282a','rubber','detailed',SP,note='Ends below the alternator, where it goes out of sight.')
def _():return tube([(262,-262,226),(279,-268,238),(291,-262,286),(293.4,-250,330),(294,-228,374),(293.6,-204,405),(293,-184,418),(291.6,-160,428),(291,-134,434),(292,-108,433),(300,-84,422),(308,-60,408)],8.2,5)
@part('fuel-pipe-sleeve','Crimped sleeve on the hose beside the alternator',A6,'#aeb3b5','aluminum','detailed',SP)
def _():
    d=unit((-1.6,24,8));p=np.array([292.6,-188,416.8]);return rev(p-d*2,d,[(8.4,0),(9.4,0),(10.2,2),(10.2,7),(9.4,8),(9.4,16),(10.2,17),(10.2,25),(9.4,26.4),(8.4,26.4)])
@part('large-lower-hose','Large hose loop below the alternator',A3,'#1d1e1f','rubber','detailed',SP+' where it shows',note='Follows the lit edge in the photo; both ends are hidden.')
def _():return tube([(262,-318,196),(270,-300,206),(272,-280,222),(262,-262,238),(248,-240,256),(238,-214,264),(230,-184,262)],15,11.5)
# ---- radiator corner
@part('radiator','Radiator',A3,'#c4c7c8','aluminum','detailed',SP+' for the top 60 mm',note='The core below the top edge is a simple block with fins, 550 x 408 x 42 mm as a parts listing gives for this car.')
def _():
    r=box(-278.3,278.3,-445.2,-402.7,314,724)
    top=cq.Workplane('YZ',origin=(-270,0,0)).polyline([(-430,712),(-430,728),(-428.4,729.2),(-401,728.2),(-399,727),(-398.4,712)]).close().extrude(540);lip=cq.Workplane('YZ',origin=(-266,0,0)).polyline([(-447,712),(-447,731),(-444,733.5),(-440,734),(-430,729),(-428,712)]).close().extrude(532);r=fuse(r,top,lip)
    fr=[]
    for z in np.arange(330,706,12):fr+=[box(-268,268,-450,-441,z,z+7),box(-268,268,-407,-398,z,z+7)]
    r=cut(r,*fr);t=[]
    for s in(-1,1):
        t+=[box(*sorted((s*265.4,s*273)),-421.6,-418,720,735).translate((0,0,0)),box(*sorted((s*265.4,s*273)),-414.8,-411.2,720,735),cyl((s*171,-416.4,719),(0,0,1),20,4.9),box(*sorted((s*264,s*271)),-399.6,-396,700,740)]
    r=cut(r,*t,box(-172,-170,-416.6,-416.2,700,701));f=[]
    for x in(-171,171):f+=[box(x-5.4,x+5.4,-417.2+d,-416.2+d,716,723) for d in(-2.6,0,2.6)]
    r=fuse(r,*f);return big(r)
@part('radiator-end-tank','Radiator end tank',A3,'#2a2b2e','plastic','detailed',SP+' for the top',side='left',note='Lower part is a guess. The right side carries the expansion tank and differs in detail.')
def _():
    r=fil(box(279,322,-440,-402,314,708),6,'|Z');z=[]
    for q in np.arange(330,700,26):z.append(box(278.4,323.6,-441.4,-400.6,q,q+3.4))
    r=fuse(r,*z)
    # outlet neck for the upper hose
    r=fuse(r,rev((318,-424,672),unit((.27,.96,0)),[(0,0),(20,0),(20,16),(17.6,20),(16.8,22),(16.8,40),(0,40)]))
    # top deck with ribs, raised boss and the socket for the bracket
    r=fuse(r,box(286,312,-418.6,-399,700,711.6),box(290,293,-418.6,-386,704,712.4),box(310.6,313.6,-418.6,-386,704,712.4),rev((303,-409,704),(0,0,1),[(0,0),(8,0),(8,6.6),(7.2,8.4),(0,8.8)]),box(334.4,337.4,-421,-392,696,706),box(320,336,-430,-402,690,701))
    return big(cut(r,rev((303,-409,712.2),(0,0,1),[(0,0),(5.6,0),(5.6,1),(0,1)])))
@part('radiator-crimp','Crimped edge of the radiator end tank',A3,'#cfd0ce','aluminum','detailed',SP,side='left',note='The bent tabs below the visible top 30 mm repeat what the top shows.')
def _():
    a=polyprism(rnd([(270,-437),(270.6,-406),(281,-406),(282,-414.4),(287.4,-415),(287.4,-429.4),(282.4,-430),(282,-438)],1.2),711.6,716.4)
    b=polyprism(rnd([(275,-406.4),(275.6,-390.6),(280,-387.6),(285.4,-388.4),(285.4,-397.4),(287.4,-398.8),(287.4,-414.6),(281,-414.8)],1.2),709.6,714.4)
    pad=fil(polyprism(rnd([(276.6,-429.4),(276.6,-418.6),(284.6,-418),(284.6,-429)],1.4),715,718),.8,'>Z');side=[]
    r=fuse(a,b,pad,box(270.4,277.8,-437,-406.6,338,713))
    for z in np.arange(327,706,17):side.append(fil(box(276,287,-442.4,-440.4,z,z+12),.7,'|Y')) ;side.append(fil(box(276,287,-401.4,-399.6,z,z+12),.7,'|Y'));side.append(box(276,279.6,-442.4,-399.6,z,z+12))
    r=fuse(r,*side);r=cut(r,box(278.6,324,-440.1,-401.7,313,709.4));return big(r)
@part('shroud-knob','Knurled screw of the fan shroud',A3,'#26282a','plastic','detailed',SP,side='left',pr=True)
def _():
    r=rev((296,-381,702.6),(1,0,0),[(0,0),(5,0),(5,5),(7.6,5.4),(7.6,13),(6.6,14),(0,14)]);g=[cyl((301,-381+7.8*math.cos(a),702.6+7.8*math.sin(a)),(1,0,0),10,.55) for a in np.arange(0,6.2,math.pi/11)];return cut(r,*g)

@part('engine-loom-sleeve','Smooth sleeve of the engine wiring conduit',A6,'#3b3b3c','plastic','detailed',SP,pr=True)
def _():return tube([(14,-172,716),(27,-163,709),(40,-153.5,701),(52,-144.6,693),(57,-141,689.6)],10.4,8.6)
@part('engine-loom-conduit','Ribbed wiring conduit beside the oil filter',A6,'#2b2b2c','plastic','detailed',SP,pr=True,note='Its lower end goes out of sight between the engine and the intake.')
def _():return coilhose([(54,-143,691.4),(62,-137,684),(74,-128,672),(86,-118,660),(97,-108,646),(106,-98,629),(112,-88,608),(115,-78,584)],10.6,3.6,1.5)
