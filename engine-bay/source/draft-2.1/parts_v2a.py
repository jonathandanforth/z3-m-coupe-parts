"""Second draft, charging, belts and oil filter: measured in the scan and in the calibrated photos."""
from hlp import *
from preg import *
A4='Engine';A5='Charging and belts';A6='Wiring and small parts'
Al='#b4b0a4';Zn='#c9cbc8';SP='engine bay LiDAR scan and close-up photos of this car'
C=(211,491)
def ringof(c,angs,y0,y1,r0,r1,w,rd=True):return [rslot(c,a,y0,y1,r0,r1,w,rd) for a in angs]
def near(a,lo,hi):return lo<=a%360<=hi
@part('alternator','Alternator housing',A5,Al,'cast aluminum','detailed',SP,note='The side away from the camera repeats what the photos show.')
def _():
    # drive end shell, stator band and slip ring end shell, hollow behind the cooling slots
    r=rev((211,0,491),(0,1,0),[(0,-256),(16,-256),(24,-254),(27,-251),(50,-250.5),(60,-249),(67,-246),(71.5,-240.5),(73.6,-233),(74.2,-214),(75,-212),(75,-190),(74.4,-188),(73.2,-187.6),(73.2,-186.6),(74.4,-186.2),(74.2,-160),(73,-155.5),(70,-153),(0,-153)])
    cavf=rev((211,0,491),(0,1,0),[(27,-246),(56,-245.5),(65,-242),(69,-235),(69.6,-211),(60,-211),(60,-183),(69.8,-183),(69.8,-160),(67,-157.5),(24,-157.5),(24,-240),(27,-240)])
    r=cut(r,cavf)
    fa=[47+8.57*i for i in range(42)];fa=[a for a in fa if not(near(a,84,114) or near(a,197,213) or near(a,316,330) or near(a,18,36))]
    t=[]
    for a in fa:
        k=math.radians(a);d=(math.cos(k),0,math.sin(k))
        # one bent slot: along the side, round the shoulder and into the face
        t.append(rslot(C,a,-252,-215,60,80,6.4).union(flat([(46,0),(47,-1.9),(50,-2.6),(66,-3.2),(66,3.2),(50,2.6),(47,1.9)],(211,-258,491),(0,-1,0),13,x=d)))
    ra=[46+8.18*i for i in range(44)];ra=[a for a in ra if not(near(a,83,114) or near(a,196,214) or near(a,316,330) or near(a,16,36))]
    for a in ra:t.append(rslot(C,a,-180,-158,62,80,6.4,False))
    r=cut(r,*t)
    # clamp blocks with through bolts, the upper one with its square bolt window
    b=[]
    for a,w in((98,34),(205,24),(323,20)):
        q=rslot(C,a,-246 if a<100 else -243,-155,62,84,w,False).intersect(rev((211,0,491),(0,1,0),[(50,-242),(70,-246),(76,-241),(78.6,-233),(78.6,-190),(77.6,-187),(77.6,-158),(74,-154),(50,-154)]));b.append(q)
    r=fuse(r,*b)
    w=rslot(C,98,-190,-174,66,90,13,False);r=cut(r,w)
    n=np.array([math.cos(math.radians(98)),0,math.sin(math.radians(98))]);s=np.array([n[2],0,-n[0]]);p=np.array([211,-191,491])+n*72
    r=fuse(r,hexb(p,(0,1,0),8,7,ch=False))
    # small raised rib and dimple on the pad
    p=np.array([211,-228,491])+n*78+s*8;r=fuse(r,trace_rib(p,n))
    # upper arm: curved web that widens to the hinge boss
    A=[(196,563),(188,565.5),(176,563),(160,556),(146,552.5),(134,552.5),(122,552.6),(113.5,549),(110,541),(113,533),(121,529),(132,530),(143,533),(152,538),(160,545)]
    a1=cq.Workplane('XZ',origin=(0,-225,0)).polyline(rnd(A,5)).close().extrude(-21)
    pl=[(202,-222),(180,-222),(160,-225.5),(146,-233),(136,-244),(126,-247.5),(110,-247.5),(110,-204),(150,-204),(172,-201.5),(202,-190)]
    a1=cq.Workplane('XZ',origin=(0,-248,0)).polyline(rnd(A,5)).close().extrude(-60).intersect(polyprism(rnd(pl,6),500,600))
    arm=fuse(a1,cyl((122,-247.5,541),(0,1,0),43.5,12.2));arm=cut(arm,cyl((122,-260,541),(0,1,0),70,5.6))
    r=fuse(r,arm)
    # lower hinge lug
    lug=cq.Workplane('XZ',origin=(0,-240,0)).polyline(rnd([(276,500),(292,512),(300,524),(296,534),(284,536),(272,528),(262,518)],4)).close().extrude(-26);r=fuse(r,lug);r=cut(r,cyl((287,-250,525),(0,1,0),60,5.2))
    # front bearing boss spokes
    return big(r)
def trace_rib(p,n):
    u,v,w=frame(n);return cq.Workplane(cq.Plane(origin=tuple(p),xDir=tuple(u),normal=tuple(w))).slot2D(26,4).extrude(1.6)
@part('alternator-windings','Copper windings inside the alternator',A5,'#b0673a','copper','detailed',SP,note='Seen through the cooling slots; the inside is simplified.')
def _():
    r=rev((211,0,491),(0,1,0),[(46,-238),(58,-240.5),(65,-235),(67.4,-224),(68,-211.6),(59.4,-211.6),(59.4,-182.4),(68,-182.4),(68,-167),(66,-161),(46,-161)]);t=[]
    for i in range(36):
        a=i*10;t.append(plane((211+68*math.cos(math.radians(a)),-226,491+68*math.sin(math.radians(a))),(math.cos(math.radians(a)),0,math.sin(math.radians(a))),(math.sin(math.radians(a))*.5,.87,-math.cos(math.radians(a))*.5)).rect(34,1.8).extrude(5).translate((-3.4*math.cos(math.radians(a)),0,-3.4*math.sin(math.radians(a)))))
    return big(cut(r,*t))
@part('alternator-cover','Rear cover of the alternator',A5,'#6f6c64','plastic','detailed',SP,pr=True)
def _():
    r=rev((211,0,491),(0,1,0),[(20,-152.5),(63.5,-152.5),(66.5,-151.5),(66.5,-148.6),(64.5,-147.6),(64.2,-124),(62.5,-118.5),(58,-115.5),(30,-114),(20,-114)])
    r=cut(r,rev((211,0,491),(0,1,0),[(26,-149.5),(60.6,-149.5),(60.6,-124),(56,-119),(26,-118)]))
    an=[57+6.667*i for i in range(54)];t=[rslot(C,a,-142,-121,58,70,3.1) for a in an if not near(a,20,50)]
    t+=[flat([(34,-1.6),(53,-2.1),(53,2.1),(34,1.6)],(211,-113,491),(0,1,0),8,x=(math.cos(math.radians(a)),0,math.sin(math.radians(a)))) for a in range(60,390,12)]
    r=cut(r,*t)
    # terminal block with nut
    r=fuse(r,fil(box(248,268,-150,-120,512,532),3,'|Y'));r=fuse(r,hexb((258,-120,522),(0,1,0),10,6,15,1.5),cyl((258,-115,522),(0,1,0),8,3));return big(r)
@part('alternator-pulley','Alternator pulley',A5,'#3b3d40','steel','detailed',SP)
def _():
    p=[(0,0),(9,0),(9,4),(24,4),(28.5,1),(30,1),(30,4)];y=5
    for i in range(6):p+=[(30,y),(27,y+1.78),(30,y+3.5)];y+=3.56
    p+=[(30.2,29),(31.5,30),(31.5,31.5),(20,33),(20,44.5),(0,44.5)];return fuse(rev((211,-301,491),(0,1,0),p),hexb((211,-307,491),(0,1,0),24,8,ch=False),cyl((211,-313,491),(0,1,0),12,8))
@part('alternator-pivot-spacer','Spacer sleeve at the alternator hinge',A5,'#cfd3d2','zinc plated steel','detailed',SP,pr=True)
def _():return rev((122,-263.5,541),(0,1,0),[(5.6,0),(13.4,0),(14.2,.8),(14.2,14.8),(13.4,15.6),(5.6,15.6)])
@part('alternator-bolt','Long hinge bolt of the alternator',A5,Zn,'zinc plated steel','detailed',SP)
def _():return fuse(cyl((122,-268,541),(0,1,0),82,5),threads((122,-187,541),(0,1,0),5,21,1.5),hexb((122,-263.7,541),(0,-1,0),13,8,20,2))
@part('belt-idler','Belt guide pulley',A5,'#26272a','plastic','detailed',SP,pr=True)
def _():
    r=rev((140,-302,543),(0,1,0),[(8.5,0),(15,0),(15,7),(27.5,8.5),(28.2,1),(31,0),(33.6,1),(33.6,2.6),(33,3.2),(33,23.4),(33.6,24),(33.6,25.6),(31,26.6),(28.2,26),(27.5,14),(15,15),(15,22),(8.5,22)])
    b=[box(14,29,-297.5,-282,-1.3,1.3).rotate((0,0,0),(0,1,0),36*i).translate((140,0,543)) for i in range(10)];return fuse(r,*b)
@part('belt-idler-cap','Dust cap of the belt guide pulley',A5,'#1b1c1e','plastic','detailed',SP,pr=True)
def _():
    r=rev((140,-306.4,543),(0,1,0),[(0,0),(9,0),(16,.7),(20.5,2.4),(21.5,4),(15,4.3),(8.2,4.3),(8.2,14),(6.8,14),(6.8,2.4),(0,2)]);return fuse(r,rev((140,-307,543),(0,1,0),[(9.5,0.4),(11,0),(12.5,.4),(12.5,2),(9.5,2)]))
def beltloop():
    import scipy.spatial as sp
    q=[(x+r*math.cos(a),z+r*math.sin(a)) for x,z,r in[(211,491,30.3),(140,543,33.4),(-15,520,55),(0,360,80.3),(150,380,40.3)] for a in np.arange(0,2*math.pi,math.pi/30)];q=np.array(q);return q[sp.ConvexHull(q).vertices]
@part('drive-belt','Ribbed drive belt',A5,'#171717','rubber','approximate',SP+' at the alternator, lower run is a guess',note='Six ribs on the inside, as in the photos.')
def _():
    h=beltloop();w=lambda o,y,d:cq.Workplane('XZ',origin=(0,y,0)).polyline([tuple(p) for p in h]).close().offset2D(o).extrude(-d)
    r=cut(w(4.6,-297,21.4),w(1.9,-298,24));rb=[]
    for i in range(6):
        y=-296.6+3.56*i;a=cq.Workplane('XZ',origin=(0,y,0)).polyline([tuple(p) for p in h]).close().offset2D(2).extrude(-2.6);rb.append(cut(a,cq.Workplane('XZ',origin=(0,y-1,0)).polyline([tuple(p) for p in h]).close().offset2D(.15).extrude(-5)))
    return fuse(r,*rb)
# ---- oil filter
O=(57,-205)
@part('oil-filter-cap','Oil filter cover',A4,'#cdc8b0','zinc plated steel','detailed',SP,pr=True)
def _():
    out=[(0,681),(0,711.4),(13,711.4),(15.5,710.3),(26,706.6),(38,700),(43.2,695.4),(45,693),(47,692.3),(50,691.6),(51.8,689.6),(52.4,686.5),(52.2,682),(51.2,680.4),(49.6,680.2),(49.2,682),(48.9,687),(47,689.3),(44,690),(41,693),(34,698),(22,704.5),(10,706.5),(6.2,706.5),(6.2,681)]
    r=rev((57,-205,0),(0,0,1),out)
    inner=rev((57,-205,0),(0,0,1),[(0,600),(0,707.6),(14,706.3),(17,703.2),(24,700.8),(34,697.4),(41,694.6),(43.6,693.4),(47,690),(47,600)])
    # eight fan-shaped hollows leave the raised spokes that widen at the hub
    t=[]
    for i in range(8):
        a=34.5+45*i;p=[(17.6,-2.2),(16.9,0),(17.6,2.2),(20,5.2),(24,8),(43.8,15.6),(44.6,8),(44.9,0),(44.6,-8),(43.8,-15.6),(24,-8),(20,-5.2)]
        q=polyprism(p,690,720).rotate((0,0,0),(0,0,1),a).translate((57,-205,0));t.append(q.cut(inner))
    r=cut(r,*t)
    # thin lower part of the wall so the hollows do not break through
    r=fuse(r,rev((57,-205,0),(0,0,1),[(6.2,703.2),(14,703.6),(24,698.6),(34,695.2),(41,692.4),(44,690.6),(44,689),(34,692),(22,696),(6.2,699)]))
    lip=polyprism([(50.5,3),(54.4,4.5),(55.6,9),(55.2,15),(53.8,18.6),(49.6,18.4),(50,10)],677.2,682.5).translate((57,-205,0));r=fuse(r,lip)
    return big(r)
@part('oil-filter-cap-bolt','Bolt of the oil filter cover',A4,'#cfc9a4','zinc plated steel','detailed',SP,pr=True)
def _():
    r=fuse(rev((57,-205,711.5),(0,0,1),[(0,0),(9.6,0),(10.2,.7),(10.2,1.6),(9.4,2.4),(0,2.4)]),hexb((57,-205,713.6),(0,0,1),13,8.2));return fuse(r,cyl((57,-205,600),(0,0,1),112.5,5.6))
@part('oil-filter-seal','Seal ring under the oil filter cover',A4,'#1a1a1b','rubber','detailed',SP,pr=True)
def _():return rev((57,-205,674.8),(0,0,1),[(47.4,0),(50.2,0),(51.4,1.1),(51.4,3.4),(50.4,5),(47.4,5)])
N=unit((.85,0,.53))   # the engine leans over, so everything bolted to its left side faces this way
@part('oil-filter-housing','Oil filter housing and bracket',A4,'#9b978c','cast aluminum','detailed',SP,note='The hidden side toward the engine block is a guess.')
def _():
    r=rev((57,-205,0),(0,0,1),[(0,560),(12,560),(26,563),(38,570),(46,581),(49,594),(49.6,610),(49.6,664),(50.4,668),(51,672),(51,674.6),(46.5,674.6),(46.5,676),(44,676),(44,630),(0,630)])
    # parting line rib that runs down the front
    q=onp('fb',[(905,424),(888,480),(872,530),(858,556)],(57+36,-205-36,620),(1,-1,.3));rb=[V(*p) for p in q]
    ang=[math.atan2(p[1]+205,p[0]-57) for p in q];pts=[(57+49.2*math.cos(a),-205+49.2*math.sin(a),z) for a,z in zip(ang,(670,640,614,597))];r=fuse(r,tube(pts,1.7))
    # neck from the housing to the round flange on the block side
    fl=[(1117,352),(1122,400),(1121,450),(1112,492),(1102,509)]
    neck=vtube([(74,-168,600),(77,-152,592),(76,-139,588),(74,-127,587)],[15,17,24,32]);r=fuse(r,neck,cyl((73,-128,587),(0,1,0),4.2,34.5),cyl((66,-122,563),(0,1,0),.6,5) if 0 else cyl((73,-131,587),(0,1,0),4,31))
    # bracket web and lugs, outlines from the angled photo, all facing the same way
    P0=np.array([101,-190,562])
    web=trace('an',[(478,300),(505,262),(560,262),(640,268),(650,300),(588,322),(612,398),(640,445),(618,470),(555,455),(530,418),(520,398),(540,330),(500,322)],P0,N,24,2.5)
    blk=trace('an',[(640,300),(660,262),(700,240),(760,250),(770,330),(812,372),(812,400),(800,430),(745,436),(748,490),(716,478),(700,455),(660,440),(640,412),(622,345)],P0-N*2,N,34,3)
    r=fuse(r,web,blk)
    # threaded bosses with spot faces
    b1=np.array([110,-212,570.5]);b2=np.array([102.5,-169.5,574]);r=fuse(r,cyl(b1-N*26,N,20.5,9.6),cyl(b2-N*30,N,21,11.5))
    pl=np.array([121.4,-156.2,556.5]);r=fuse(r,cyl(pl-N*46,N,42,12.6))
    # notch hole of the shelf
    r=cut(r,cyl(np.array([120,-138,561])-N*30,N,60,4.2))
    # hinge fork for the alternator bolt: threaded lug at the rear and the long lower rail
    r=fuse(r,cyl((122,-165,541),(0,1,0),27,8.8),cyl((122,-203.5,541),(0,1,0),15,11.5))
    rail=trace('an',[(385,452),(520,470),(620,487),(765,503),(762,513),(738,514),(620,500),(385,470)],np.array([131,-170,530]),N,26,2);r=fuse(r,rail,box(104,130,-204,-138,526.5,534).rotate((117,0,530),(117,1,530),0))
    r=cut(r,cyl((122,-210,541),(0,1,0),46,5.3),cyl((122,-168,541),(0,1,0),24,5.0))
    # seat of the banjo bolt
    r=fuse(r,cyl(np.array([136,-121.5,566])-N*34,N,21,11.5));return big(r)
def bracket_bolt(p,af,h,mark=True):
    p=np.array(p);r=hexb(p-N*1,N,af,h,af*1.45,2);r=fuse(r,cyl(p-N*16,N,16,af*.42));return cut(r,cyl(p+N*(h-1.9),N,3,af*.24)) if mark else r
@part('filter-bracket-bolt-1','Front bolt of the oil filter bracket',A4,'#c3bfa9','zinc plated steel','detailed',SP)
def _():
    p=np.array([110,-212,570.5])-N*5.4;return cut(fuse(cyl(p,N,9,8.2),cyl(p-N*14,N,15,4)),cyl(p+N*7.6,N,3,3.2),plane(p+N*7.6,N).rect(11,1.4).extrude(3))
@part('filter-bracket-bolt-2','Rear bolt of the oil filter bracket',A4,'#b5b2a3','zinc plated steel','detailed',SP)
def _():return bracket_bolt(np.array([102.5,-169.5,574])-N*8,13,10,False)
@part('oil-plug','Pressure valve plug in the oil filter bracket',A4,'#b57848','steel, rusted','detailed',SP)
def _():
    p=np.array([121.4,-156.2,556.5])-N*4;r=rev(p,N,[(0,-14),(8,-14),(8,0),(11.4,0),(11.9,.6),(11.9,4.4),(11.2,5.2),(9.4,5.6),(0,5.6)]);u,v,w=frame(N);return cut(r,cyl(p+N*2.4-v*2.4,N,6,4.2),rev(p+N*4.4,N,[(0,-.4),(0,2),(9,2),(8.4,.9)]))
@part('filter-flange-bolt','Bolt behind the oil filter flange',A4,Zn,'zinc plated steel','detailed',SP)
def _():return fuse(hexb((67.5,-123.8,565),(0,1,0),13,9,18,2),cyl((67.5,-134,565),(0,1,0),12,4))
E_=np.array([137.4,-120.6,567.5]);NB=unit((.62,.06,.78))
@part('oil-line-bolt','Hollow bolt of the oil line',A4,'#bdb99f','zinc plated steel','detailed',SP)
def _():
    p=E_+NB*8.2;return fuse(hexb(p,NB,17,10.5,20.5,1.8),cyl(p-NB*30,NB,31,5))
@part('oil-line-eye','End fitting and steel pipe of the oil line',A4,'#8e8a7c','steel','detailed',SP)
def _():
    r=rev(E_,NB,[(0,-7.6),(11.6,-7.6),(12.8,-6),(12.8,6),(11.6,7.6),(0,7.6)])
    a=np.array([133,-118.5,572]);b=np.array([119,-115.6,583]);c=np.array([106,-114.6,595]);d=np.array([97.5,-114.4,604]);t=unit(d-c)
    u=unit(b-a);p0=E_+(u-u@NB*NB)*10
    pipe=tube([p0,a+(b-a)*.35,b,c,d],5.5);col=cyl(p0,unit(a+(b-a)*.35-p0),9,7.4);r=fuse(r,pipe,col)
    r=fuse(r,rev(d-t*6,t,[(0,0),(8.4,0),(9.4,1.2),(9.4,2.8),(8,4),(0,4)]))
    return cut(r,cyl(E_-NB*10,NB,20,5.4))
@part('oil-line-nut','Union nut and crimped end of the oil line',A4,'#a7a391','zinc plated steel','detailed',SP)
def _():
    d=np.array([97.5,-114.4,604]);t=unit(d-np.array([106,-114.6,595]));p=d-t*1.6
    return fuse(hexb(p,t,17,9,ch=True),rev(p+t*8.6,t,[(0,0),(7.6,0),(8.2,2),(9.8,4),(10.2,8),(9.2,12),(8.6,16),(9.2,18),(8.8,30),(8,31),(0,31)]))
@part('oil-line-hose','Oil line hose to the front of the cylinder head',A4,'#232220','rubber','detailed',SP,note='Its last third is hidden, so that run is a guess.')
def _():
    d=np.array([97.5,-114.4,604]);t=unit(d-np.array([106,-114.6,595]));p=d+t*20;return tube([p,p+t*14,(66,-114,640),(52,-118,662),(40,-130,684)],7.4,4.4)
