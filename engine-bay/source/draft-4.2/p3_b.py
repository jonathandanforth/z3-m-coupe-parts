"""Draft 3, front end of the engine: camshaft drive cover, thermostat housing, sensors."""
from sc import *
from preg import *
from ef import *
import p3_a
TF=VF(EP(290,-40,-60),F*1+U*.55,L)
FLG=[(81,-26),(77,-32),(70,-38.5),(56,-48),(38,-56),(18,-63),(-10,-73),(-40,-84),(-70,-95)]      # lower edge of the cover, v and w
ARC=[(86,-22),(82,-13),(76,-7),(68,-3),(56,.6),(40,2.2),(20,1),(0,-2.8),(-20,-7.5),(-40,-12.3),(-60,-19.4),(-80,-29),(-100,-40),(-120,-54),(-140,-73),(-160,-98),(-172,-116),(-181,-137),(-185.5,-155),(-189,-174)]
N2=unit(F-.575*L+.63*U);B2=TF.P(-32,-6,0);B2=B2+TF.n*(((EP(311,-60,-50)-B2)@N2)/(TF.n@N2))      # second bolt: on the sunk face
def off2(p,d):
    """open outline moved sideways by d to its left"""
    p=np.array(p,float);t=np.gradient(p,axis=0);t/=np.linalg.norm(t,axis=1)[:,None];return p+np.c_[-t[:,1],t[:,0]]*d
def spl(plane,p,close):
    w=cq.Workplane(plane).moveTo(*map(float,p[0])).spline([tuple(map(float,q)) for q in p[1:]],includeCurrent=True)
    for q in close:w=w.lineTo(*map(float,q))
    return w.close()
def body(o=0,u0=201,flat=0):
    """three outlines crossed; o moves every outer face outward, flat sinks the front"""
    a=off2(ARC,-o);A=spl(cq.Plane(origin=tuple(EP(u0,0,0)),xDir=tuple(L),normal=tuple(F)),a,[(-189-o,-240),(86+o,-240)]).extrude(200)
    SP=[(292,2.6),(304,-2.5),(316,-9.5),(327,-19),(336.5,-31),(344,-47),(348.5,-64),(350,-84),(350,-120)];f=flat
    if f:SP=[(p-f*.8,q-f*.6) for p,q in SP]
    s=off2(SP,o);S=spl(cq.Plane(origin=tuple(EP(0,-200,0)),xDir=tuple(F),normal=tuple(-L)),s,[(s[-1][0],-240),(150,-240),(150,2.6+o)]).extrude(-400)
    PL=[(83,250),(82,282),(78,301),(69,318),(56,330.5),(38,340),(18,345.5),(0,345),(-14,339),(-25,328),(-33,314),(-38,296),(-39,250)];p=off2(PL,-o)
    Q=spl(cq.Plane(origin=tuple(EP(0,0,-240)),xDir=tuple(L),normal=tuple(-U)),[(x,-y) for x,y in p] if 0 else p,[(p[-1][0],150),(p[0][0],150)]) if 0 else None
    pl=cq.Plane(origin=tuple(EP(0,0,60)),xDir=tuple(L),normal=tuple(np.cross(L,F)*np.sign(np.cross(L,F)@U)))
    yd=np.array(pl.yDir.toTuple())@F;Q=spl(pl,[(x,y*yd) for x,y in p],[(p[-1][0],150*yd),(p[0][0],150*yd)]).extrude(-320)
    dome=A.intersect(S).intersect(Q)
    # pocket face ahead of the coils: a plane that climbs to the right and runs forward as it drops
    n=unit(F-.575*L+.63*U);p0=EP(311,-60,-50)+n*o;hs=cq.Workplane(cq.Plane(origin=tuple(p0),xDir=tuple(unit(np.cross(U,n))),normal=tuple(n))).rect(900,900).extrude(-400)
    pk=A.intersect(hs).intersect(ebox(u0,400,-260,-30,-240,60));return fuse(dome,pk)
from p3_a import ebox,sec
FACE=[(-2,-60),(3,0),(17,16.5),(56,25.5),(82,17),(91,9),(74,-12),(40,-60)]     # flat front, in the view frame
def under(e):
    """everything above the lower edge of the cover, e mm further down"""
    p=[(v,w-e) for v,w in FLG]+[(-110,-112-e),(-146,-140-e),(-166,-174-e),(-196,-174-e),(-196,60),(100,60),(100,-26-e)];return sec(p,150,420)
def band(e0,e1):return cut(under(e1),under(e0))
@part('timing-cover','Front cover of the camshaft drive',A4,'#46474b','plastic','detailed',SN,note='Its lower right corner is behind the expansion tank and guessed.')
def _():
    D=body(0);pr=TF.poly(FACE,-60,140,3);b=fuse(cut(D,pr),body(0,flat=3.2).intersect(pr)).intersect(under(0))
    # ledge along the lower edge, wider at the front
    fl=body(3.2,u0=262).intersect(band(-6.5,1.5)).intersect(ebox(190,420,-97,130,-260,100));b=fuse(b,fl);core=body(-4.2,u0=190).intersect(under(9));b=cut(b,core)
    ad=[]
    ad.append(body(2.6,u0=203).intersect(ebox(203,291,-1.6,1.6,-6,20)))                      # rib down the middle
    n=unit(F-.575*L+.63*U)
    lip=[EP(203,-181,-134)]
    for i,(x,y,a) in enumerate(((33,-13,60),(51,-5,55),(16,-22,65))):
        r=math.radians(a);d=np.array((math.cos(r),math.sin(r)));m=np.array((-d[1],d[0]));q=np.array((x,y));ad.append(body(2.2,u0=300,flat=3.2).intersect(TF.poly([q-m*1.4-d*9,q+m*1.4-d*9,q+m*1.4+d*7,q-m*1.4+d*7],-10,140)))
    for x,y in((-46,8),(-68,-3),(-84,-15),(-97,-26)):ad.append(body(3,u0=262).intersect(TF.poly([(x-3,y-5),(x+3,y-5),(x+3,y+5),(x-3,y+5)],-90,140,1.2)).intersect(ebox(262,400,-250,-41,-240,60)))
    bo=[TF.cyl(98,48,0,19.4,13.5),cyl(B2-N2*6,N2,10.4,12.6)]
    # two short ribs low on the right side
    for u in(244.5,265.5):ad.append(body(2.4,u0=203).intersect(ebox(u-1.5,u+1.5,-260,-150,-164,-137 if u<250 else -133)))
    b=fuse(b,*[cut(x,core) for x in ad],*bo)
    # the step beside the crest, the crease below the lettered field of the dress cover and the edge of the lowest field
    def groove(i,wd,dp,u0,u1):
        p,q=np.array(i[0],float),np.array(i[1],float);t=unit(q-p);n=np.array([t[1],-t[0]]);n=n if n[1]>0 else -n;c=(p+q)/2;return sec([c-t*wd/2+n*4,c-n*dp,c+t*wd/2+n*4],u0,u1)
    b=cut(b,groove(((-49,-15.4),(-44,-13.6)),7,1.5,196,286),groove(((-137,-70),(-131,-64)),8,1.6,196,286.5),groove(((-174.5,-121),(-170.5,-113)),6,1.0,196,286.5))
    # lower ledge at the back, where the dress cover reaches over
    b=cut(b,cut(body(8,u0=190).intersect(ebox(196,211.5,-200,-47,-176,30)),body(-4.6,u0=189)))
    b=cut(b,cq.Workplane('XY').polyline([(-380,-400),(-231,-400),(-231,-286),(-239,-257.5),(-380,-257.5)]).close().extrude(716))   # room for the expansion tank
    # draft 4.2: sloping shoulder on the left and the notch behind it where the crankcase vent pipe leaves (heights from the scan)
    def low(dz):
        w=None
        for z0,x0,kx,ky in((760,-82,-.4,.31),(760,-82,-.4,.1),(757,-74,-.95,.2)):
            n=unit(np.array((-kx,-ky,1.)));o=np.array((x0,-225.,z0-dz));h=cq.Workplane(cq.Plane(origin=tuple(o-n*200),normal=tuple(n))).rect(900,900).extrude(200);w=h if w is None else w.intersect(h)
        return cut(w,box(-104,0,-178.5,-100,760.5-dz,900))
    zone=box(-108.5,-30,-292,-140,700,800);O=body(0).intersect(under(0));b=fuse(cut(b,cut(zone,low(0))),cut(O.intersect(zone).intersect(low(0)),low(3.6)),TF.cyl(98,48,0,19.4,15.2))
    b=cut(b,box(-75,-30,-174,-146,742,900))
    return big(cut(b,TF.cyl(98,48,17.,60,12.2),TF.cyl(98,48,-40,60,4.4),cyl(B2-N2*20,N2,60,4.4)))
@part('timing-cover-bolts','Bolts of the front cover',A4,'#cdb98d','zinc plated steel','detailed',SN,note='Three pieces in one file.')
def _():
    q=EP(272,-191,-159);n=unit(-L*.97+U*.24);o=[fuse(hexb(q,n,13,8.5,fl=25,flh=2.6),cyl(q+n*8.3,n,1.6,3.8))]
    for p,k in((TF.P(98,48,17.1),TF.n),(B2+N2*4.5,N2)):o.append(fuse(hexb(p,k,11,7.5,fl=20,flh=2.4),cyl(p+k*7.3,k,3,3.6)))
    return compound(o)
