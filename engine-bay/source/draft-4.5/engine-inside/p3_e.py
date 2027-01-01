"""Draft 3, alternator, its belt drive: from the close-up alternator scan, laid onto the engine bay scan.
Local frame: y along the shaft (rear is +), t is the angle from straight up toward the car's left."""
from sc import *
from preg import *
import preg
SA='close-up LiDAR scan of the alternator, 27 December'
A0=np.array([222.,-145,499.6]);TL=0.;Al='#b9b4a6';Zn='#cfd3d2'
def put(w):return w.rotate((0,0,0),(1,0,0),-TL).translate(tuple(A0))
def rv(p):return rev((0,0,0),(0,1,0),p)
def sl(t,y0,y1,r0,r1,w,rd=True):return rslot((0,0),90-t,y0,y1,r0,r1,w,rd)
def dr(t):a=math.radians(t);return np.array((math.sin(a),0,math.cos(a)))
def tg(t):a=math.radians(t);return np.array((math.cos(a),0,-math.sin(a)))
def sector(t0,t1,y0,y1,r0,r1):
    a=np.radians(np.linspace(t0,t1,max(3,int(abs(t1-t0)/4)+1)));p=[(r1*math.sin(q),r1*math.cos(q)) for q in a]+[(r0*math.sin(q),r0*math.cos(q)) for q in a[::-1]]
    return cq.Workplane('XZ',origin=(0,y0,0)).polyline(p).close().extrude(-(y1-y0))
FR=[5.5,15.8,26.3,36.6,46.7,56.6,96,107,118,129,140,151,162,173,206,217,228,239,250,-49,-39.5,-30];RR=[5,16.5,26.5,36,45,54,95,105,115,125,135,145,155,165,175,205,215,225,235,245,255,265,275,285,-59,-50,-41,-31]
@part('alternator','Alternator housing',A5,Al,'cast aluminum','detailed',SA,note='Every slot, pad and bolt window that faces up or outward sits where the scan shows it; the underside repeats the pattern.')
def _():
    r=rv([(0,-71),(17,-71),(27,-71.4),(48,-70.6),(55,-68.6),(60.5,-64),(63.4,-59),(65,-53),(66.4,-46),(67.4,-38),(68,-31),(68.8,-20),(69,-8),(68,-5),(67.4,2),(67.2,16),(66.6,21.4),(65,23.6),(0,23.6)])
    r=cut(r,rv([(24,-66),(47,-65.6),(56,-60.6),(59.6,-54),(61.4,-44),(62.4,-34),(58.6,-33),(58.6,-10),(62.6,-9),(62.4,17),(60,19.6),(24,19.6)]))
    # raised pads of the two upper clamp bolts, a third one below
    b=[]
    for t0,t1,f0,f1 in((-25,-3.5,-25,-12.5),(65.5,84.5,68.5,79),(184,199,186,197)):
        b+=[sector(t0,t1,-31,19,60,76),sector(f0,f1,-61,-30,56,75)]
    b=[q.intersect(rv([(50,-66),(62,-65),(69,-61),(74,-55),(75.4,-46),(76,-31),(76.4,-12),(76,14),(74.6,18.4),(72,19.6),(50,19.6)])) for q in b];r=fuse(r,*b)
    r=fuse(r,sector(56.6,65.8,-31,-2.4,60,77).intersect(rv([(50,-31),(76,-31),(77,-29),(77,-4),(76,-2.4),(50,-2.4)])))
    t=[]
    for a in FR:
        # one slot runs along the side, bends over the shoulder and goes on across the face
        t.append(sl(a,-59.5,-40.4,52,90,6.3));c=dr(a-2.2);d=unit(dr(a-1.2)*66-dr(a-5.5)*36);k=tg(a-3)
        t.append(cq.Workplane(cq.Plane(origin=(0,-78,0),xDir=tuple(d),normal=(0,1,0))).polyline([tuple(map(float,q)) for q in ((lambda P:[(p@d,p@np.cross((0,1,0),d)) for p in P])([dr(a-5.6)*35+k*1.8,dr(a-3)*50+k*2.5,dr(a-.6)*62+k*3,dr(a)*70+k*3.1,dr(a)*70-k*3.1,dr(a-.6)*62-k*3,dr(a-3)*50-k*2.5,dr(a-5.6)*35-k*1.8]))]).close().extrude(22.5))
    for a in RR:t.append(fuse(sl(a,-6,8,56,90,6.2),sl(a,2,30,56,90,6.2,False)))
    r=cut(r,*t)
    # windows that show the clamp bolts, seats of the bolt heads in front
    r=cut(r,*[sl(a,-12,-1.2,70.6,90,13,False) for a in(-18,72)],*[fuse(cyl(dr(a)*70.5+np.array((0,-75,0)),(0,1,0),16,5.6),cyl(dr(a)*70.5+np.array((0,-75,0)),(0,1,0),110,2.7)) for a in(-18.5,73.5,191.5)])
    # hinge arm with its sleeve, bearing nose
    hx,hz=-88.5,37.5;A=[(-24,71.5),(-40,69.5),(-60,63.5),(-78,56.4),(-92,51.4),(-102,45),(-104,37),(-100,28),(-90,24),(-80,26),(-70,36),(-58,46),(-40,54),(-24,56)]
    pl=[(-20,-31.5),(-60,-31.5),(-104,-31.5),(-104,-76),(-76,-76),(-73.5,-62),(-64,-57),(-50,-54.5),(-20,-54)]
    arm=cq.Workplane('XZ',origin=(0,-80,0)).polyline(rnd(A,4)).close().extrude(-60).intersect(polyprism(rnd(pl,4),0,120));arm=fuse(arm,cyl((hx,-75,hz),(0,1,0),43.5,13));r=fuse(r,arm);r=cut(r,cyl((hx,-90,hz),(0,1,0),90,5.6))
    # front bearing boss
    r=fuse(r,rv([(8.8,-74.5),(20,-74.5),(22,-73),(22,-60),(8.8,-60)]));r=cut(r,cyl((0,-90,0),(0,1,0),60,8.7));return put(big(r))
def bolts3():return[(dr(a)*70.5) for a in(-18.5,73.5,191.5)]
@part('alternator-clamp-bolts','Three clamp bolts of the alternator',A5,'#c4bda6','zinc plated steel','detailed',SA,note='Three pieces in one file. The third is on the underside and guessed.')
def _():
    o=[]
    for p in bolts3():o.append(put(fuse(cyl(p+np.array((0,-66.4,0)),(0,1,0),80,2.4),cyl(p+np.array((0,-67.6,0)),(0,1,0),5,4.6),hexb(p+np.array((0,-7,0)),(0,1,0),6,3.4,ch=False))))
    return compound(o)
@part('alternator-windings','Windings inside the alternator',A5,'#6e5c50','varnished copper','detailed',SA,note='Seen through the cooling slots; the inside is simplified.')
def _():
    r=rv([(40,-60),(50,-61),(56,-57),(58,-49),(58.2,-33),(58.2,-10),(58.4,-7),(58.2,6),(55,14),(40,15)]);t=[]
    for i in range(48):
        a=i*7.5;d=dr(a);k=tg(a)
        for y,s in((-46,.55),(3,-.55)):t.append(cq.Workplane(cq.Plane(origin=tuple(d*56.4+np.array((0,y,0))),xDir=tuple(unit(np.array((0,1,0))+k*s)),normal=tuple(d))).rect(20,1.5).extrude(5))
    return put(big(cut(r,*t)))
CS=[-46,-40,-28,-20,-13,-.6,7.4,19,27,46.4,62,70,88.6,97,105,122,130,146,154,170,178,194,202,218,226,242,250,266,274,290,298]
@part('alternator-cover','Rear cover of the alternator',A5,'#8b867a','plastic','detailed',SA,pr=True,note='Its back is out of the scan and guessed.')
def _():
    r=rv([(18,25),(61.4,25),(62.4,25.8),(62.4,28.6),(61,29.6),(60.6,58),(58.6,61.4),(55,62.4),(18,62.4)]);r=cut(r,rv([(24,22),(58.4,22),(58.4,56),(55,59.8),(24,59.8)]));t=[]
    for a in CS:t.append(fuse(sl(a,35,50,50,70,3.4),sl(a,42,70,51,70,3.4,False)))
    t+=[cq.Workplane(cq.Plane(origin=(0,56,0),xDir=tuple(dr(a)),normal=(0,1,0))).polyline([(30,-1.6),(46,-2),(46,2),(30,1.6)]).close().extrude(12) for a in range(0,360,15)]
    r=cut(r,*t);g=rv([(60.2,31.2),(61.5,31.2),(61.5,33),(60.2,33)]);r=fuse(r,g)
    r=fuse(r,fil(box(-8,14,58,68,40,56),2,'|Y'));return put(big(r))
@part('alternator-pulley','Alternator pulley',A5,'#77706a','steel','detailed',SA)
def _():
    p=[(8.8,-75),(8.8,-121.4),(20,-121.4),(22,-119),(28,-119),(30,-120.6),(31,-120.6),(31,-118.6),(29.4,-117)];y=-116.4
    for i in range(6):p+=[(29.4,y),(26.4,y+1.78),(29.4,y+3.5)];y+=3.56
    p+=[(29.6,-94.6),(31.4,-93.6),(31.4,-91.6),(28,-90.4),(19,-90),(19,-75)];return put(rv(p))
@part('alternator-shaft','Shaft and nut of the alternator pulley',A5,'#8f8c84','steel','detailed',SA,note='The nut is hidden by the fan in the scan and guessed.')
def _():return put(fuse(cyl((0,-127,0),(0,1,0),67,8.6),hexb((0,-121.6,0),(0,-1,0),24,8,ch=True)))
@part('alternator-pivot-spacer','Spacer sleeve at the alternator hinge',A5,'#dcc98a','yellow zinc plated steel','detailed',SA,pr=True)
def _():return put(rev((-88.5,-94.5,37.5),(0,1,0),[(5.6,0),(17,0),(17,1.8),(14.6,2.4),(13.2,4),(13.2,18.6),(12.4,19.4),(5.6,19.4)]))
@part('alternator-bolt','Long hinge bolt of the alternator',A5,Zn,'zinc plated steel','detailed',SA)
def _():return put(fuse(cyl((-88.5,-99,37.5),(0,1,0),88,5),threads((-88.5,-12,37.5),(0,1,0),5,20,1.5),hexb((-88.5,-94.6,37.5),(0,-1,0),13,8,20,2)))
IC=(156,540.5)
@part('belt-idler','Belt guide pulley',A5,'#3a3b3e','plastic','detailed',SA,pr=True)
def _():
    r=rev((IC[0],-266,IC[1]),(0,1,0),[(8.5,0),(14,0),(14,6),(22.5,7.4),(23.4,1),(26,0),(28.6,1),(28.6,2.6),(28,3.2),(28,24.4),(28.6,25),(28.6,26.6),(26,27.6),(23.4,27),(22.5,14),(14,15),(14,22),(8.5,22)])
    b=[box(13,24,-261.5,-247,-1.3,1.3).rotate((0,0,0),(0,1,0),36*i).translate((IC[0],0,IC[1])) for i in range(10)];return fuse(r,*b)
@part('belt-idler-cap','Dust cap of the belt guide pulley',A5,'#2a2b2e','plastic','detailed',SA,pr=True)
def _():return rev((IC[0],-270.5,IC[1]),(0,1,0),[(0,0),(9,0),(12.6,1.4),(13.4,3.6),(13.4,4.4),(8.4,4.4),(8.4,8),(6.6,8),(6.6,3),(0,3)])
@part('belt-idler-bolt','Bolt of the belt guide pulley',A5,Zn,'zinc plated steel','approximate','under the dust cap, not visible')
def _():return fuse(cyl((IC[0],-262,IC[1]),(0,1,0),40,5),hexb((IC[0],-262,IC[1]),(0,-1,0),13,5))
def tangent(c1,r1,s1,c2,r2,s2):
    """belt touch points between two wheels; s=+1 wheel left of the running direction"""
    c1,c2=np.array(c1,float),np.array(c2,float);d=c2-c1;D=np.linalg.norm(d);u=d/D;n=np.array((-u[1],u[0]));k=(s2*r2-s1*r1)/D;w=u*k+n*math.sqrt(1-k*k);return c1-s1*r1*w,c2-s2*r2*w
def loop(W):
    """closed belt line round wheels (center, radius, side)"""
    T=[tangent(*W[i],*W[(i+1)%len(W)]) for i in range(len(W))];P=[]
    for i,(c,r,s) in enumerate(W):
        a=T[i-1][1]-np.array(c);b=T[i][0]-np.array(c);t0=math.atan2(a[1],a[0]);t1=math.atan2(b[1],b[0]);d=(t1-t0)%(2*math.pi)
        if s<0:d-=2*math.pi
        for q in np.linspace(0,d,max(3,int(abs(d)/.12))):P.append((c[0]+r*math.cos(t0+q),c[1]+r*math.sin(t0+q)))
    return P
WH=[((222,499.6),27.8,1),((156,540.5),32.6,-1),((-24,512),48,1),((-6,358),76,1),((150,384),52,1)]
@part('drive-belt','Ribbed drive belt',A5,'#2a2724','rubber','approximate',SA+' at the alternator and guide pulley, the lower run is a guess',note='Six ribs on the inside.')
def _():
    h=loop(WH);f=lambda o,y,d:cq.Workplane('XZ',origin=(0,y,0)).polyline([tuple(map(float,p)) for p in h]).close().offset2D(o).extrude(-d);r=cut(f(4.2,-261.4,21.4),f(1.6,-262,24));rb=[]
    for i in range(6):y=-261+3.56*i;rb.append(cut(f(1.7,y,2.6),f(.2,y-1,5)))
    return fuse(r,*rb)

@part('crank-pulley','Crankshaft pulley (stand-in)',A5,'#4b4f54','steel','approximate','hidden in every scan and photo',note='Simple shape, not for printing.')
def _():return cyl((-6,-263,358),(0,1,0),25,74).cut(cyl((-6,-264,358),(0,1,0),12,58)).union(cyl((-6,-258,358),(0,1,0),50,22))
@part('water-pump-pulley','Water pump pulley (stand-in)',A5,'#4b4f54','steel','approximate','hidden in every scan and photo',note='Simple shape, not for printing.')
def _():return cyl((-24,-263,512),(0,1,0),25,46).cut(cyl((-24,-264,512),(0,1,0),10,36)).union(cyl((-24,-290,512),(0,1,0),80,17))
@part('steering-pump','Power steering pump (stand-in)',A5,'#7d8288','aluminum','approximate','hidden in every scan and photo',note='Simple shape, not for printing.')
def _():return cyl((150,-234,384),(0,1,0),100,46).union(cyl((150,-263,384),(0,1,0),25,50)).union(cyl((150,-240,384),(0,1,0),10,20))
