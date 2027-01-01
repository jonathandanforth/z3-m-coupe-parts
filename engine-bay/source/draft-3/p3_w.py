"""Cable duct behind the engine, its lid, straps and boot, the panel and the seal behind it, and the yellow bracket
behind the intake. Outlines and heights: second scan of this car, 27 December; the snap tabs, the strap bolts and the
step in the lid follow photos of a like car (public sale listing), measured in two views."""
from sc import *
from preg import *
from p3_r import YE
V3=lambda *a:np.array(a,float)
SW=SN+'; tabs, bolts and the step in the lid from photos of a like car'
def ip(t,x):a=np.array(t,float);return float(np.interp(x,a[:,0],a[:,1]))
XR,XL=-226.,146.                                   # ends of the duct
YF=[(-226,343.5),(-190,342),(-150,346),(-110,350),(-60,352),(-20,356),(20,358.5),(60,361),(100,365),(130,372),(146,378)]
ZT=[(-226,800),(-210,804.5),(-190,806.5),(-150,807),(-110,805),(-70,803),(-30,801),(10,798),(50,795),(90,792),(130,788),(146,786)]
ZL=[(-226,751),(-187,756),(-152,770),(-96,772),(-91,779),(-8,779),(-3,770),(146,769)]
YB=438.;SR,SL=-115.,36.                            # rear edge; steps of the lid (car's right and left)
def zr(x,s=0):                                     # height of the lid at its rear edge; s shifts the steps for the wall
    if x<SR+s:return ip([(-226,780),(-150,781),(-115,782)],x)
    if x>SL-s:return ip([(36,784),(146,780)],x)
    return ip([(-115,795),(36,793)],x)
def stations(s=0):
    e=.12;X=[a for a,_ in YF]+[a for a,_ in ZT]+[a for a,_ in ZL]+[SR+s-e,SR+s+e,SL-s-e,SL-s+e];o=[]
    for x in sorted(X):
        if not o or x-o[-1]>.2:o.append(x)
    return o
def loft(f,X):
    w=[cq.Wire.makePolygon([V(x,*p) for p in f(x)],close=True) for x in X];return cq.Workplane(obj=cq.Solid.makeLoft(w,True))
def outer(x):
    y,t,l=ip(YF,x),ip(ZT,x),ip(ZL,x);r=zr(x);k=lambda q:t+(r-t)*(q-y-20)/(YB-y-20)
    return [(y+1.5,l),(y,l+1.5),(y,t-8),(y+1.6,t-4),(y+5,t-1.4),(y+11,t),(y+20,t),((y+YB)/2,k((y+YB)/2)),(YB-1.5,r),(YB,r-1.5),(YB,l+1.5),(YB-1.5,l)]
def inner(x):
    y,t,l=ip(YF,x),ip(ZT,x),ip(ZL,x);r=zr(x,2.2);w=2.4;k=lambda q:t+(r-t)*(q-y-20)/(YB-y-20)-w
    return [(y+w,l+w),(y+w,t-9),(y+w+1,t-6.4),(y+7,t-1.4-w),(y+12,t-w),(y+20,t-w),((y+YB)/2,k((y+YB)/2)),(YB-w,r-w),(YB-w,l+w)]
def above(x,d=0):
    y,t=ip(YF,x),ip(ZT,x);return [(y-40,t-9+d),(y+6,t-9+d),(YB+20,773+d),(YB+20,900),(y-40,900)]
def half(up,d=0):
    X=[a for a,_ in ZT];X=[X[0]-12]+X[1:-1]+[X[-1]+12];return loft(lambda x:above(x,d) if up else [(p[0],p[1]) for p in above(x,d)[:3]]+[(YB+20,700),(ip(YF,x)-40,700)],X)
TABS=(-203,-127,-40,47,123)
def fr(x,dz=0,dy=0):
    a=math.atan2(ip(YF,x+8)-ip(YF,x-8),16);u=V3(math.cos(a),math.sin(a),0);n=V3(math.sin(a),-math.cos(a),0);return V3(x,ip(YF,x),ip(ZT,x)-9+dz)+n*dy,u,n
def blk(x,u0,u1,z0,z1,y0,y1):
    """block on the front face at x: along the face, height from the lid's edge, distance in front of it"""
    c,u,n=fr(x);return cq.Workplane(cq.Plane(origin=tuple(c+n*y0+V3(0,0,1)*0),xDir=tuple(u),normal=tuple(n))).center((u0+u1)/2,(z0+z1)/2).rect(u1-u0,z1-z0).extrude(y1-y0)
def fbl(x,*a,r=.8):return fil(blk(x,*a),r,'|Y') if 0 else blk(x,*a)
def shell():
    i=stations(2.2);i[0]=XR+2.4;i[-1]=XL-2.4;i=sorted(set(i));return cut(loft(outer,stations()),loft(inner,[a for a in i if XR+2.3<a<XL-2.3]))
def openings():                                    # where the conduits enter at both ends
    return [cq.Workplane('YZ',origin=(XR-5,0,0)).center(388,776).rect(66,34).extrude(12),cyl((XL-8,391.4,775.2),(1,0,0),14,10),cyl((XL-8,414,776.2),(1,0,0),14,11)]
@part('cable-duct','Cable duct behind the engine',A6,'#25272b','plastic','detailed',SW,note='The floor and the back wall are out of sight.')
def _():
    b=cut(shell(),half(True));t=[]
    for x in TABS:                                 # snap hooks, one under each tab of the lid
        c,u,n=fr(x,-4.4,-.4);t.append(cq.Workplane(cq.Plane(origin=tuple(c-u*3),xDir=tuple(n),normal=tuple(u))).polyline([(0,-3),(3.6,1.8),(3.6,2.6),(0,2.6)]).close().extrude(6))
        t.append(blk(x,-8.4,-7.2,-13,-.4,-.4,2.2));t.append(blk(x,7.2,8.4,-13,-.4,-.4,2.2))
    t.append(box(XR,XR+3,341.6,ip(YF,XR)+3,752,788))
    return big(cut(fuse(b,*t),*openings()))
@part('cable-duct-lid','Lid of the cable duct',A6,'#2b2d31','plastic','detailed',SW,note='The step near the straps comes from photos; the scan blurs it.')
def _():
    b=cut(shell(),half(False,.25));t=[]
    for x in TABS:t.append(cut(blk(x,-6.8,6.8,-11.4,4,.25,2.3),blk(x,-3.5,3.5,-8.6,-1.4,-1,4)))
    # locating rib inside the front edge, and raised rims at both ends
    return big(cut(fuse(b,*t),*openings()))
def strap(x0,x1,path,rim=3.2):
    """steel strap swept along y: flat centre, raised rounded edges"""
    q=[np.array(p,float) for p in path]
    for _ in range(2):q=[q[0]]+[c for a,b in zip(q,q[1:]) for c in(a*.75+b*.25,a*.25+b*.75)]+[q[-1]]      # rounds the bends, keeps the ends
    P=[V3(0,*p) for p in q];T=[];n=len(P)
    for i in range(n):
        a=unit(P[min(i+1,n-1)]-P[max(i-1,0)]);T.append(V3(0,-a[2],a[1]))
    q=[(0,-2),(0,rim-.6),(.6,rim),(2,rim),(2.6,rim-.6),(4.4,0),(x1-x0-4.4,0),(x1-x0-2.6,rim-.6),(x1-x0-2,rim),(x1-x0-.6,rim),(x1-x0,rim-.6),(x1-x0,-2)]
    w=[cq.Wire.makePolygon([V(x0+a,float((p+m*b)[1]),float((p+m*b)[2])) for a,b in q],close=True) for p,m in zip(P,T)];return cq.Workplane(obj=cq.Solid.makeLoft(w,True))
PR=[(366,809),(388,808.4),(420,804),(440,801.5),(449.5,797),(451.5,783),(452,768)];PL=[(386,797),(408,796.6),(430,796),(442,794.6),(450,790),(451.6,780),(452,768)]
@part('duct-strap-right','Steel strap over the cable duct, right end',A6,'#4a463f','painted steel','detailed',SW,note='Its lower rear end is out of sight.')
def _():return big(cut(strap(-221,-181,PR),cyl((-201,390,800),(0,.12,1),20,3.4)))
@part('duct-strap-left','Steel strap over the cable duct, left end',A6,'#4a463f','painted steel','detailed',SW,note='Its lower rear end is out of sight.')
def _():return big(cut(strap(88,134,PL),cyl((111,403,788),(0,0,1),20,3.4)))
@part('duct-strap-bolts','Bolts of the two duct straps',A6,'#b9b7ae','plated steel','detailed',SW,note='Two pieces in one file.')
def _():
    o=[]
    for c,n in((V3(-201,390,808.2),(0,.12,1)),(V3(111,403,796.7),(0,.02,1))):o.append(fuse(rev(c,n,[(0,0),(9,0),(9.6,.5),(9.6,1.2),(6,2.1),(0,2.1)]),hexb(c+unit(n)*2,n,10,5.2),cyl(c+unit(n)*.5,(-unit(n)),14,2.9)))
    return compound(o)
@part('duct-boot','Boot at the right end of the cable duct',A6,'#7c8087','rubber','detailed',SN)
def _():
    def sec(x,y0,y1,z0,z1,k=3.2,n=40):
        a=np.linspace(0,2*np.pi,n,endpoint=False);c=np.cos(a);s=np.sin(a);r=(abs(c)**k+abs(s)**k)**(-1/k);return cq.Wire.makePolygon([V(x,(y0+y1)/2+(y1-y0)/2*q*t,(z0+z1)/2+(z1-z0)/2*q*u) for q,t,u in zip(r,c,s)],close=True)
    S=[];g=lambda x,d=0:(ip([(-266,347),(-244,347),(-227,345)],x)+d,ip([(-266,416),(-244,426),(-227,433)],x)-d,ip([(-266,741),(-244,750),(-227,753)],x)+d,ip([(-266,781),(-244,791),(-227,799)],x)-d)
    x=-227.2;S.append(sec(x,*g(x),6))
    for i in range(3):                             # three folds beside the duct
        for dx,d in((0,0),(-3,0),(-3.4,2.6),(-5.2,2.6),(-5.6,0)):
            q=x-1.4-i*5.6+dx+1.4-.0;q=x-.6-i*5.6+dx
            S.append(sec(q,*g(q,d),4.6-.3*i))
    for q in(-247,-252,-258,-263,-266):S.append(sec(q,*g(q,0 if q>-262 else (1.2 if q>-265 else 4)),3.4))
    return cq.Workplane(obj=cq.Solid.makeLoft(S,True))
# ---- windshield base: seal and the painted panel in front of it
SEALP=[(-321,499,784),(-300,499,781.5),(-250,492,782),(-200,492.5,787),(-150,495,791),(-100,497.5,794.5),(-50,498,795.5),(0,498,796),(50,497.5,793.5),(100,498,791.5),(135,501,790),(155,511,789.5),(165,530,789),(172,549,790),(186,566,796),(210,581,802),(240,593,803.5),(280,606,805.5),(320,615,806),(350,619,802.5),(385,619.5,796),(420,614,791.5),(460,609,785),(500,606.5,781),(560,601.5,776),(620,593.5,764.5),(658,588,753)]
@part('cowl-seal','Rubber seal along the base of the windshield',A6,'#2c323b','rubber','detailed',SN)
def _():
    r=9;c=lambda x,y,q,a0,a1,n:[(x+q*math.cos(t),y+q*math.sin(t)) for t in np.linspace(math.radians(a0),math.radians(a1),n)]
    o=c(0,0,r,-50,64,6)+[(1.6,r*.62),(-1.6,r*.62)]+c(0,0,r,116,230,6)+[(-r*.42,-r*.95)]+c(0,-13.5,5.8,140,400,8)+[(r*.42,-r*.95)]
    e=cq.Edge.makeSpline([V(*q) for q in SEALP]);n=int(e.Length()/11);w=[]
    for i in range(n+1):
        a=e.positionAt(i/n).toTuple();t=np.array(e.tangentAt(i/n).toTuple());t[2]=0;t=unit(t);w.append(cq.Workplane(cq.Plane(origin=a,xDir=tuple(unit(np.cross(t,(0,0,1)))),normal=tuple(t))).polyline(o).close().wires().val())
    return cq.Workplane(obj=cq.Solid.makeLoft(w,True))
FRT=[(-318,489,784),(-300,481,783),(-286,470,783),(-262,459,783),(-235,456,786),(-180,456,792),(-95,455.5,794),(20,455.5,794),(90,456,793),(140,458,793),(158,468,794),(176,482,794),(196,498,794),(214,522,794),(232,540,794),(262,558,795),(300,576,796),(340,591,797),(378,600,797)]
@part('cowl-panel','Painted panel in front of the windshield seal',A1,YE,'sheet steel','detailed',SN,note='Only the strip that shows; the rest of the panel belongs to the body.')
def _():
    F=np.array(FRT,float);s=cq.Edge.makeSpline([V(*q) for q in SEALP]);S=np.array([s.positionAt(t).toTuple() for t in np.linspace(0,1,600)]);w=[]
    for i,p in enumerate(F):
        a=F[min(i+1,len(F)-1)]-F[max(i-1,0)];a[2]=0;a=unit(a);m=V3(-a[1],a[0],0);k=S[np.argmin(np.hypot(*(S[:,:2]-p[:2]).T))];d=max(4.,float(np.hypot(*(k[:2]-p[:2])))-10.4);q=p+m*d;q[2]=min(k[2]+1,p[2]+7) if 1 else 0
        L=[p+V3(0,0,-24),p+V3(0,0,-2.4),p+m*2.4,q,q-V3(0,0,1.4),p+m*3-V3(0,0,1.4),p+m*1.4-V3(0,0,3),p+m*1.4-V3(0,0,24)];w.append(cq.Wire.makePolygon([V(*map(float,z)) for z in L],close=True))
    return cq.Workplane(obj=cq.Solid.makeLoft(w,True))
def pad(x0,x1):
    r=fil(box(x0,x1,444.5,455,769,793.5),2,'|Y');r=fil(r,1,'<Y');return r
def strip():                                       # the long pad follows the front of the panel toward the car's left
    F=np.array([p for p in FRT if p[0]>150],float);w=[]
    for i,p in enumerate(F):
        a=F[min(i+1,len(F)-1)]-F[max(i-1,0)];a[2]=0;a=unit(a);m=V3(-a[1],a[0],0);L=[p-m*.4+V3(0,0,q) for q in(-25,-5)]+[p-m*3.4+V3(0,0,-5),p-m*4.4+V3(0,0,-6),p-m*4.4+V3(0,0,-24),p-m*3.4+V3(0,0,-25)];w.append(cq.Wire.makePolygon([V(*map(float,z)) for z in L],close=True))
    return cq.Workplane(obj=cq.Solid.makeLoft(w,True))
@part('cowl-pads','Three foam pads on the front of the painted panel',A6,'#454a52','foam rubber','detailed',SW,note='Three pieces in one file.')
def _():return compound([pad(-173,-114),pad(23,85),strip()])
# ---- cable in front of the engine loom
@part('charge-cable','Cable from the loom down behind the intake',A6,'#4a4d52','plastic','detailed',SN,note='Lower part is a guess.')
def _():return tube([(243,503,766),(242,486,764),(238,467,761),(231,456,754),(224,452,741),(219.5,444,727),(217,434,712),(216,422,699),(217,408,687),(217,392,670),(216,378,650),(216,366,628)],3.4)
# ---- yellow bracket behind the intake
A_=unit((.30,.954,0));BO=V3(218,449,-27);BN=unit(np.cross(A_,(0,0,1)))    # along the plate; front edge; outward
def bp(pts,h,t=1.6,r=0,o=0):
    q=rnd(pts,r) if r else pts;return cq.Workplane(cq.Plane(origin=tuple(BO+BN*o),xDir=tuple(A_),normal=tuple(BN))).polyline([(a-(727-b)*.2,b) for a,b in q]).close().extrude(t)
SB='seen in the scan of this car; depth, folds and the opening measured in two photos of a like car'
@part('rear-solenoid-bracket','Yellow bracket behind the intake',A6,YE,'painted sheet steel','detailed',SB,note='What it is called is not confirmed.')
def _():
    P=bp([(0,727),(0,696),(3.4,693),(8,689),(8,668),(18,668),(45,688),(45,716),(39,722),(26,727)],0,r=1.6);P=cut(P,bp([(17,694),(25,694),(25,709),(17,709)],0,t=8,r=1.4,o=-3))
    I=-BN;U=V3(0,0,1);w=lambda a,z,i:tuple(map(float,BO+A_*(a-(727-z)*.2)+I*i+U*z));H=unit((-.97,-.22,0));wh=lambda a,z,i:tuple(map(float,BO+A_*(a-(727-z)*.2)+H*i+U*z))
    def tab(q,n,t):
        n=unit(n);q=np.array(q,float);c=q.mean(0);k=np.linalg.svd(q-c)[2][2];k=k*np.sign(k@n);q=[p-k*((p-c)@k) for p in q];n=k;f=cq.Face.makeFromWires(cq.Wire.makePolygon([V(*p) for p in q],close=True));return cq.Workplane(obj=cq.Solid.extrudeLinear(f,V(*(n*t))))
    # top edge leans in toward the engine, two horns reach forward, a foot at the bottom and a tongue at the rear
    lean=[w(0,726.6,-1.6),w(27,726.6,-1.6),w(27,734,5),w(0,734,5)];l=tab(lean,np.cross(np.array(lean[1])-np.array(lean[0]),np.array(lean[3])-np.array(lean[0])),1.6)
    h1=[w(-1,730.5,-1),w(12,730.5,-1),wh(9,725,14),wh(5,722,22),wh(1,722,22)];h2=[w(0,697,-1),w(9,697,-1),wh(9,697,11),wh(5,697,18),wh(1,697,18)]
    ft=[w(18,669.4,-1),w(18,669.4,7),w(6,668,9),w(-4,667,8),w(-5,667,2),w(5,668.6,-1)];tg=[w(27,725,-.8),w(39,721,-.8),w(31,748,2.4),w(19,752,3)]
    return big(fuse(P,l,tab(h1,U,1.5),tab(h2,U,1.5),tab(ft,-U,1.5),tab(tg,I,1.5)))
@part('rear-bracket-plugs','Plugs held by the yellow bracket',A6,'#30323a','plastic','detailed','photos of a like car (public sale listing), placed on the bracket',note='Two pieces in one file.')
def _():
    o=[];H=unit((-.97,-.22,0));K=V3(-H[1],H[0],0)
    for z in(704.6,716.2):
        c=BO+A_*-1+H*10+V3(0,0,z);pl=cq.Workplane(cq.Plane(origin=tuple(c-H*7),xDir=tuple(K),normal=tuple(H)));at=lambda t:cq.Workplane(cq.Plane(origin=tuple(c+H*t),xDir=tuple(K),normal=tuple(H)))
        b=pl.rect(15,9.6).extrude(18);o.append(big(fuse(b,*[at(-6+k*3).rect(16.2,10.6).extrude(1.4) for k in range(3)],at(11).circle(4).extrude(10))))
    return compound(o)
SO=(156,446)
@part('rear-solenoid','Solenoid valve behind the engine',A4,'#a9b8c2','zinc plated steel','detailed',SB.replace('folds and the opening','rings'),note='Its job is not confirmed.')
def _():return rev((*SO,673),(0,0,1),[(0,0),(17,0),(17.6,26),(17.6,30),(17,30.6),(17,32.6),(18.4,33.2),(19,34),(19,40.4),(18.2,41.6),(16.4,42.2),(16.4,43.6),(13.6,44),(13,47.4),(12,49.4),(10.4,50),(0,50)])
@part('rear-solenoid-body','Lower half of the solenoid valve',A4,'#303136','plastic','detailed',SB.replace('folds and the opening','rings'),note='Lower part is a guess.')
def _():return fuse(rev((*SO,633),(0,0,1),[(0,0),(15,0),(19,6),(19.6,39.6),(0,39.6)]),fil(box(SO[0]-26,SO[0]-14,436,456,667,693),2,'|X'),cyl((SO[0]+12,446,649),(1,0,0),26,6))
@part('rear-conduit','Thin ribbed conduit down beside the bracket',A6,'#33353b','plastic','detailed','photos of a like car (public sale listing), measured in two views',note='Hidden in the scan; its lower end is a guess.')
def _():return coilhose([(243,502,748),(244,503,730),(246,506,700),(248.5,510,664),(249,512,630),(247,512,600)],5.4,4.6,1.2)
@part('rear-conduit-clip','Red clip on that conduit',A6,'#c2353c','plastic','detailed','photos of a like car (public sale listing), measured in two views')
def _():
    r=rev((243.4,502.4,741),(.05,.05,-1),[(5.5,0),(7.4,0),(7.8,.8),(7.8,8.2),(7.4,9),(5.5,9)]);return big(fuse(r,box(240.4,246.4,491.5,496.2,734,739)))
# ---- ribbed hoses at the left end of the duct, and the looms that run on under the painted panel
@part('loom-bellows-front','Dark ribbed hose from the cable duct',A6,'#3a3d45','plastic','detailed',SN)
def _():return coilhose([(140,391,775.5),(150,392.5,774.5),(164,399,772.5),(178,409.5,771),(192,421,770),(206,434.5,769.5),(217,448,768.5)],9.6,6.2,2.2)
@part('loom-bellows-rear','Gray ribbed hose from the cable duct',A6,'#8d9099','plastic','detailed',SN)
def _():return coilhose([(140,412,776),(152,424,777),(168,436.5,777.8),(186,449.5,777.5),(203,463,776),(217,477,774),(224,487,772.5)],10.6,6.2,2.4)
@part('loom-red-sleeve','Red sleeve where the two hoses end',A6,'#c2353c','plastic','detailed',SW)
def _():return tube([(215,456,777.5),(221,464,778.5),(226.5,473,778),(230,482,776.5)],3.6)
ELP=[(222.6,485,772),(228,496,771),(242,518,773),(262,538,776),(288,554,780),(318,568,786),(350,577.5,790),(385,583,789.5),(420,583,785),(452,576,778),(478,565,771),(496,549,763),(504,528,756),(502,505,751.5),(495.5,484,749),(485,464,746.8),(478.4,445,744.2),(476,436,743)]
SLP=[(218.5,452,768),(227,470,766),(238,492,764),(256,514,767),(280,533,773),(310,549,783),(345,560,791),(380,564,791.5),(415,561,788.5),(446,553,781),(470,544,772),(485,533,763),(490.4,522,755.5),(488.4,513,751.8),(484.8,500,748),(483,493,747.8)]
@part('engine-loom','Main engine cable loom behind the brake booster',A6,'#2f3238','rubber sleeve','detailed',SN+'; route behind the booster also from photos of a like car')
def _():return tube(ELP,9.4)
@part('second-loom','Second cable loom over the brake booster',A6,'#383b42','rubber sleeve','detailed',SN+'; route behind the booster also from photos of a like car',note='Partly out of sight.')
def _():return tube(SLP,6.2)
@part('loom-tie','Cable tie where the looms meet',A6,'#2c2d31','plastic','detailed','photos of a like car (public sale listing)')
def _():
    c=V3(231,488,767.5);d=unit((.52,.85,.0));u=unit((.85,-.52,.0));u,v,_=frame(d,(1,-.6,.0));w=cq.Workplane(cq.Plane(origin=tuple(c-d*2.4),xDir=tuple(u),normal=tuple(d)));r=w.ellipse(19,13.4).extrude(4.8).cut(w.ellipse(17.6,12).extrude(4.8));t=c+u*18.6
    return big(fuse(r,cq.Workplane(cq.Plane(origin=tuple(t-d*3.4),xDir=tuple(u),normal=tuple(d))).rect(6,8).extrude(6.8),cq.Workplane(cq.Plane(origin=tuple(t-d*2+u*11),xDir=tuple(u),normal=tuple(d))).rect(18,1.4).extrude(4)))
CUT={'duct-bellows':'duct-boot','duct-hose':'duct-boot','rear-bracket-plugs':'charge-cable'}
