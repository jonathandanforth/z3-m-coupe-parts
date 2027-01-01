"""Second draft: fan shroud, radiator strap, fan, intake front, measured on photos of this car and of a like car."""
from parts_v2g import *
SP='engine bay LiDAR scan and close-up photos of this car'
FC=(-10.5,520)   # middle of the fan, x and z
def ellip(ax,ay,az,c):
    s=cq.Workplane('XY').sphere(1).val();m=cq.Matrix([[ax,0,0,c[0]],[0,ay,0,c[1]],[0,0,az,c[2]]]);return cq.Workplane(obj=s.transformGeometry(m))
@part('fan-shroud','Fan shroud',A3,'#2a2b2e','plastic','detailed',SP+'; middle and right from photos of a like car',note='Top 40 mm from photos. The plate below it, around the fan, is a guess.')
def _():
    x0,z0=FC;yb,yr=-399,-357.6
    plate=box(-262,262,yb,yb+3,340,727).cut(cyl((x0,-420,z0),(0,1,0),60,203))
    ring=rev((x0,yb,z0),(0,1,0),[(203,0),(206,0),(206,46),(209,48),(209,50.5),(203,50.5)]).intersect(box(-262,262,-410,-330,300,727))
    # flat top with a rolled rear edge and rounded outer ends
    top=cq.Workplane('YZ',origin=(-270,0,0)).moveTo(yb,728).lineTo(-368,728).threePointArc((-361.4,725.3),(yr,718.6)).lineTo(yr,688).lineTo(yr-2.6,688).lineTo(yr-2.6,718.2).threePointArc((-363.2,723.4),(-368.4,725.4)).lineTo(yb,725.4).close().extrude(540)
    top=top.intersect(polyprism(rnd([(-270,yb-1),(270,yb-1),(270,yr+1),(-270,yr+1)],9),600,760)).cut(cyl((x0,-420,z0),(0,1,0),80,203))
    ends=[box(*sorted((s*267.4,s*270)),yb+4,yr-4,690,727) for s in(-1,1)]
    body=fuse(plate,ring,top,*ends)
    # dome over the fan: quarter ellipsoid, open to the rear
    hs=box(-200,200,-420,yr,725.5,800);dome=ellip(133.5,41.4,37.5,(x0,yr,728)).intersect(hs).cut(ellip(130.7,38.6,34.9,(x0,yr,728)).intersect(box(-200,200,-420,yr+1,700,800)))
    body=body.cut(ellip(130.7,38.6,34.9,(x0,yr,728)).intersect(box(-200,200,-420,yr+1,720,800)));body=fuse(body,dome)
    # molded line where the flat starts, clip in the middle, arm to the knurled screw
    bead_=[box(126,268,-392.6,-391.8,727.6,728.5)]
    clip=fuse(box(-11.5,2.5,-405,-398,716,730),box(-13.5,4.5,-403,-396.5,727.4,731.4)).cut(box(-8,-1,-406,-401,719,727)).union(box(-6.4,-2.6,-405.6,-401,720,726))
    arm=fuse(box(266,313.4,-384.6,-378.4,694,728),box(300,313.4,-384.6,-378.4,692,716)).cut(cyl((300,-390,702.6),(0,1,0),20,.1));arm=fil(box(266,313.4,-384.8,-378.2,693,727.6),2.4,'|Y')
    return big(fuse(body,*bead_,clip,arm))
@part('radiator-latch','Strap clip that holds the radiator',A3,'#26282c','plastic','detailed','engine bay LiDAR scan; window, arrow and seams from a photo of a like car',side='left',pr=True)
def _():
    W=34;x0=301;M=x0+W/2
    # section along the strap: hook behind the radiator, arched deck, window face, tongue on the panel
    o=[(-425,700),(-425.4,716),(-430,723.6),(-440,730),(-452,732.6),(-458,731.4),(-485,717.6),(-504,707),(-508,703.4),(-509,697),(-506.6,696.6),(-504.6,701.4),(-486,713.4),(-458.6,727.6),(-452,729),(-441,726.6),(-432.4,720.8),(-428.4,714.4),(-428,700)]
    r=cq.Workplane('YZ',origin=(x0,0,0)).polyline(o).close().extrude(W)
    d=unit((0,-27,-13.8));n=unit(np.cross((1,0,0),d));n=n if n[2]>0 else -n;P=lambda s,h=0:cq.Plane(origin=tuple(V3(M,-458,731.4)+d*s+n*h),xDir=(1,0,0),normal=tuple(n))
    # side walls make the strap a shallow channel; it is a little wider at the tongue
    for sx in(-1,1):
        X=M+sx*(W/2-1.1)
        r=fuse(r,cq.Workplane('YZ',origin=(X-1.1,0,0)).polyline([(-427,700),(-427,714),(-432,722),(-441,728),(-452,731),(-458,730),(-485,716),(-488,711),(-459,716),(-444,716),(-436,712),(-434,700)]).close().extrude(2.2))
        r=fuse(r,cq.Workplane(P(39,-2.4)).center(sx*(W/2-.4),0).rect(2.4,22).extrude(3))
    # window with the latch tongue in it, two raised fields above with a slot between
    r=cut(r,cq.Workplane(P(19)).rect(27.6,11).extrude(12,both=True))
    r=fuse(r,cq.Workplane(P(16.6,-7.4)).polyline([(-8.6,-7.6),(8.6,-7.6),(5.4,.6),(-5.4,.6)]).close().extrude(4.6),cq.Workplane(P(24,-7.4)).rect(17.2,3).extrude(6))
    fr=cq.Workplane(P(19,-.2)).rect(31,14.4).rect(27.6,11).extrude(1.1);r=fuse(r,fr)
    for sx in(-1,1):r=fuse(r,cq.Workplane(P(6.6,-.2)).center(sx*9.6,0).rect(12,10.6).extrude(1.3))
    r=cut(r,cq.Workplane(P(9.2,-1.2)).rect(6.4,9).extrude(3))
    # step and middle line on the tongue, lip at its end, crease behind the window, raised arrow on the deck
    r=fuse(r,cq.Workplane(P(39.5,-.2)).rect(31.4,20).extrude(.9));r=cut(r,cq.Workplane(P(39,.3)).rect(.6,24).extrude(2),cq.Workplane(P(-.2,-.5)).rect(40,.7).extrude(3))
    r=fuse(r,box(M-12.6,M+12.6,-510.6,-507,697.4,700.6))
    dk=cq.Plane(origin=(M,-444,729.4),xDir=(1,0,0),normal=tuple(unit((0,.2,1))));A=[(-.55,-7.4),(.55,-7.4),(.55,3.8),(3,1.2),(3.8,2),(0,6.8),(-3.8,2),(-3,1.2),(-.55,3.8)]
    r=fuse(r,cq.Workplane(dk).polyline([(x,-y) for x,y in A][::-1]).close().extrude(2.9));return big(r)
@part('hood-stop','Rubber hood stop with bolt',A6,'#33353a','rubber','detailed',SP,side='left',pr=True)
def _():
    p=V3(263,-491,713.6);n=unit((0,-.16,1));r=rev(p,n,[(0,0),(20.6,0),(21.8,1),(22,2.4),(22,5.4),(21,7),(19,7.6),(13.4,8),(12.8,7),(12,7),(11.6,8.2),(0,8.2)]);h=hexb(p+n*8,n,10,5) if 0 else rev(p+n*8,n,[(0,0),(10.4,0),(10.4,.9),(9.8,1.4),(6,1.6),(5.4,2.2),(5.2,5.6),(4.4,6.6),(0,7)]);return big(fuse(r,h))
def blade(i,n=11):
    """twisted sheet blade built from sections at growing radius"""
    S=[]
    for r,w,tw,sw in((56,52,52,0),(90,66,46,3),(130,78,38,8),(168,84,31,15),(194,80,27,23)):
        t=math.radians(tw);o=[];u=np.linspace(-.5,.5,9);c=lambda k:(k*w,7*(1-4*k*k))
        up=[c(k) for k in u];lo=[(x*.985,y-2.6-1.2*(1-4*(x/w)**2)) for x,y in up][::-1]
        for x,y in up+lo:o.append((x*math.cos(t)-y*math.sin(t)+sw,x*math.sin(t)+y*math.cos(t)))
        S.append((r,o))
    w=cq.Workplane('XY',origin=(0,0,S[0][0])).polyline(S[0][1]).close()
    for (a,_),(b,o) in zip(S,S[1:]):w=w.workplane(offset=b-a).polyline(o).close()
    return w.loft(ruled=True).rotate((0,0,0),(0,1,0),i*360/n+9)
@part('engine-fan','Engine driven fan',A3,'#2b2c30','plastic','detailed',SP+' for the blade tips seen beside the shroud',note='Blade tips and pitch from a photo of this car; the hub, clutch and hidden blades are a guess.')
def _():
    c=(FC[0],-352,FC[1]);b=[blade(i).translate(c) for i in range(11)]
    h=rev((c[0],-372,c[2]),(0,1,0),[(34,0),(58,0),(62,4),(62,38),(58,42),(40,42),(40,38),(34,34)]);f=[cyl((c[0]+48*math.cos(a),-376,c[2]+48*math.sin(a)),(0,1,0),6,5) for a in(0.4,1.97,3.54,5.11)]
    cl=rev((c[0],-385,c[2]),(0,1,0),[(0,0),(22,0),(26,4),(38,6),(52,12),(52,20),(36,24),(36,60),(20,62),(20,88),(0,88)]);fins=[box(26,50,-1,1,-3,3).rotate((0,0,0),(0,0,1),0).rotate((0,0,0),(0,1,0),a).translate((c[0],-378,c[2])) for a in range(0,360,24)]
    return big(fuse(h,cl,*f,*fins,*b))
preg_pieces['engine-fan']=lambda:[q for q in vals(reg_R('engine-fan'))]
def reg_R(n):return R[n]['fn']()
preg_pieces.pop('engine-fan')
from parts_photo import runners
def plenum2():
    """plenum with cast rounded corners; the front end closes in a rounded cap"""
    sec=[(141,-70),(138,-16),(145,2),(162,7),(182,3),(200,-10),(206,-36),(203,-78),(190,-90),(152,-86)];q=rnd(sec,9);cx,cz=172,-40
    def W(k,dz,sh=0):return [(cx+(x-cx)*k,752+dz+cz+(z-cz)*k) for x,z in q]
    S=[(-153.4,.66,-2),(-152,.8,-1.4),(-149,.89,-.9),(-144.6,.955,-.4),(-138.6,.99,-.1),(-130,1,0),(100,.985,-11),(338,.97,-23),(344,.93,-23.4),(347.6,.84,-23.6),(348.6,.7,-23.8)]
    w=cq.Workplane('XZ',origin=(0,S[0][0],0)).polyline(W(*S[0][1:])).close()
    for (a,*_),(b,k,dz) in zip(S,S[1:]):w=w.workplane(offset=-(b-a)).polyline(W(k,dz)).close()
    w=w.loft(ruled=True)
    # slanted ribs on the outer side, thinner toward the top
    R_=[]
    for i in range(27):
        y=-112+17*i;z=-.049*(y+130);R_.append(cq.Workplane('XZ',origin=(0,y,0)).polyline([(188,664+z),(199,660+z),(208.6,672+z),(210,706+z),(206.6,732+z),(192,736+z)]).close().extrude(-3).rotate((200,y,700),(201,y,700),7))
    # casting seam along the length and the two bosses at the front
    sm=box(138,142,-120,330,716,718.4)
    return fuse(w,*R_,sm)
@part('intake-manifold','Intake manifold',A2,'#34353a','cast aluminum','detailed',SP+' for the front 150 mm, runners and rear from photos',note='The ribs on its outer side are from the scan and photos of this car.')
def _():w=plenum2();r=runners();return big(cq.Workplane(obj=r.val().fuse(w.val())))
preg_pieces['intake-manifold']=lambda:runners(True)+vals(plenum2())

@part('radiator-foam','Rubber seal in front of the radiator',A3,'#232326','rubber','detailed',SP,note='Rolled shape and the three tabs from a photo of a like car.')
def _():
    o=[(-447,703),(-447.4,722),(-449.6,729.6),(-455,733.6),(-461.4,734),(-467.4,731.4),(-471,725.6),(-472,718),(-470.6,711),(-467,706)];r=cq.Workplane('YZ',origin=(-271,0,0)).spline([cq.Vector(*q) for q in o[1:]],includeCurrent=False).lineTo(-450,703).lineTo(*o[0]).lineTo(*o[1]).close().extrude(542)
    i=cq.Workplane('YZ',origin=(-271.1,0,0)).polyline([(-450,706),(-450.4,721.6),(-452.6,727),(-456,730),(-461,730.4),(-465,728),(-467.6,723),(-468.4,717),(-466,709)]).close().extrude(542.2);r=cut(r,i)
    t=[fil(box(x-6,x+6,-480,-469,706,711.4),1.4,'|Z') for x in(-104,31,146)];return big(fuse(r,*t))
from parts_scan import planar
from hlp import _ray
def onplane(p0,n,uv):
    """where a pixel of the overhead photo meets a plane"""
    C,d=_ray('ov',[uv]);d=d[0];return C+d*float((p0-C)@n/(d@n))
def ovz(u,v,s=649/950):return (800+u*s,480+v*s)
@part('air-duct','Air duct and splash panel behind the left headlight',A2,'#4a4b4d','plastic','detailed',SP+', funnel tip by calipers',pr=True)
def _():
    ax=unit((-.046,.9,.434));tip=np.array([455,-337.5,559.])
    cen=cq.Workplane('XZ',origin=(0,-388,0)).polyline([(511,627),(480,627),(480,662),(434,662),(434,622),(429,613),(376,519),(398,492),(455,490),(480,515),(511,545)]).close().extrude(-4)
    cen=cen.union(cq.Workplane('XZ',origin=(0,-386,0)).polyline(rnd([(502,596),(408,596),(404,560),(420,512),(478,512),(502,545)],9)).close().workplane(offset=-24).polyline(rnd([(497,585),(413,585),(411,560),(424,522),(476,522),(496,548)],9)).close().loft(combine=True,ruled=True))
    # funnel flares into the body and has a rolled mouth
    fun=rev(tip-ax*48,ax,[(30,-4),(50,-4),(46.4,1.4),(43.4,6),(41.6,12),(40.2,20),(38.7,44.6),(39.4,45.6),(39.4,47.2),(38.4,48),(36.6,48),(36.2,47),(36.2,-4)])
    r=fuse(cen,fun);r=cut(r,cyl(tip-ax*90,ax,60,36))
    # oval blind cover with ring and six ribs above the funnel
    q=unit((0,1,.35));r=fuse(r,cyl((457,-385,603),q,5,13.2),cyl((457,-381,604),q,5,3.4),cut(cyl((457,-381,604.4),q,3.6,12.6),cyl((457,-383,603.7),q,9,10.4)))
    r=fuse(r,*[box(-11.4,11.4,-3,3.4,-.8,.8).rotate((0,0,0),(0,1,0),a).rotate((0,0,0),(1,0,0),19).translate((457,-380,604.4)) for a in(0,60,120)])
    # torx screw in its dished seat on the upright
    c=V3(456,-384.4,640);s=rev(c,(0,1,0),[(0,0),(10.6,0),(10.6,2.4),(9.4,3),(8.6,1.6),(6.8,1.6),(6.4,4),(4.6,5.6),(0,6)]);tx=cq.Workplane(cq.Plane(origin=tuple(c+V3(0,3.4,0)),xDir=(1,0,0),normal=(0,1,0))).circle(1.9).extrude(4)
    for a in range(6):tx=tx.union(cyl(c+V3(2*math.cos(a*math.pi/3),3.4,2*math.sin(a*math.pi/3)),(0,1,0),4,.75))
    r=fuse(r,cut(s,tx))
    # inner panel: folded rim all round, long oval seat with the rubber boot of the lamp cable
    O=[(434,614),(420,618),(356,624),(348,592),(346,556),(352,522),(376,514),(386,520)];w,n,y=planar((430,-387,612),(378,-385,520),(352,-436,620),O,3.2);A=np.array([430,-387,612.])
    m=np.mean(O,0);I=[tuple(m+(np.array(p)-m)*.9) for p in O];rim=planar(A,(378,-385,520),(352,-436,620),O,5.2)[0].cut(planar(A,(378,-385,520),(352,-436,620),I,9)[0]);r=fuse(r,w,rim)
    a,b=onplane(A+n*3,n,ovz(462,300)),onplane(A+n*3,n,ovz(350,458));g=(a+b)/2;d=unit(b-a);L=float(np.linalg.norm(b-a));e=lambda h,k:cq.Workplane(cq.Plane(origin=tuple(g+n*h),xDir=tuple(d),normal=tuple(n))).slot2D(L*k,L*.52*k)
    r=fuse(r,e(-1,1).extrude(5),e(-1,.88).extrude(6.2));k=onplane(A+n*9,n,ovz(400,378));r=fuse(r,rev(k-n*6,unit(n+d*-.35),[(0,0),(8.4,0),(8.4,3),(6.2,5),(5.4,9),(4.8,14),(4.2,18),(0,18)]))
    r=cut(r,cyl(k-n*20,unit(n+d*-.35),60,2.6))
    # outer panel, its shelf and grommet
    Q=[(508,629),(604,632),(594,604),(560,578),(524,549),(508,549)];w,n,y=planar((536,-340,622),(536,-325,572),(600,-340,622),Q,3.2);g=np.array([535,y(535,592),592]);r=fuse(r,w,rev(g,n,[(9.5,0),(17,0),(17,6),(15.4,7.4),(12.4,7.4),(11.6,5),(9.5,5)]));r=cut(r,cyl(g-n*5,n,30,9.5))
    return big(fuse(r,box(508,602,-368,-338,627.5,630.5),box(508,511.5,-388,-330,549,630.5)))
@part('apron-nut','Square clip nut in the inner fender',A6,'#8f8f88','steel','detailed',SP,side='left')
def _():
    S=AP();q=hits(S,'ov',[ovz(157,845)],500)[0];p=np.array([*q,float(S.z(*q)[0])]);n=S.n(*q);r=cq.Workplane(cq.Plane(origin=tuple(p-n*2),xDir=tuple(unit(np.cross(n,(.4,1,0)))),normal=tuple(n))).rect(11.5,11.5).extrude(7);r=fil(r,1.6,'(not #Z)') if 0 else r
    return big(cut(fuse(r,rev(p-n*2,n,[(0,0),(9,0),(9,2.6),(0,2.6)])),cyl(p-n*6,n,20,3.2)))
