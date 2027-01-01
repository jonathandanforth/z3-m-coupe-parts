"""rear inner fenders (wheel housings behind the strut towers) and the firewall, drawn as clean pressings.
The housing's round top and its inner slope are read from the scan on both sides; the firewall is hidden and follows the parts in front of it, the cowl and the floor."""
from press import *
from scipy.interpolate import RegularGridInterpolator as RGI
ip=np.interp
_ap={}
def apron_low(x,y):
    """underside of the left inner fender panel near its rear edge"""
    if not _ap:
        m=trimesh.load(OUT+'front-apron.stl');xs=np.arange(352,713,3.);ys=np.arange(140,157,2.);X,Y=np.meshgrid(xs,np.minimum(ys,155.6));P=np.c_[X.ravel(),Y.ravel(),np.full(X.size,300.)]
        k,r,_=m.ray.intersects_location(P,np.tile((0,0,1.),(len(P),1)),multiple_hits=True);Z=np.full(X.size,np.nan)
        for i in range(len(P)):
            q=k[r==i][:,2]
            if len(q):Z[i]=q.min()
        Z=Z.reshape(X.shape)
        for a in Z:
            g=np.isfinite(a);a[~g]=ip(xs[~g],xs[g],a[g])
        from scipy.ndimage import gaussian_filter1d as g1
        _ap['f']=RGI((ys,xs),g1(Z,1.2,axis=1),bounds_error=False,fill_value=None)
    return _ap['f'](np.stack([np.clip(y,140,156),np.clip(x,352,712)],-1))
SO=lambda t:smooth(np.clip(t,0,1))
RAIL=lambda y:ip(y,[140,156,200,250,340,420,556],[480,481,466,448,425,412,420])
def housing(x,y,sd):
    R=363+40*SO((x-530)/100);A=325+np.sqrt(np.maximum(R*R-y*y,1))
    W=ip(x,[350,425,437,450,465,480,510,540,570,620,720],[440,470,492,512,536,560,618,690,770,900,1200])
    sh=ip(y,[340,365,395,430,560],[448,442,420,413,420])
    if sd=='R':sh=sh+95*SO((y-425)/58)*SO((x-512)/22)
    S=smax(smin(A,W,55),sh,60);rl=RAIL(y);k=SO((432-x)/22);return S*(1-k)+rl*k
def inner_fender(sd):
    def z(X,Y):
        S=housing(X,Y,sd);E=np.minimum.reduce([apron_low(X+d,Y) for d in(-1.6,-.8,0,.8,1.6)])-.45;S0=housing(X,np.full_like(Y,156.),sd);k=1-SO((Y-154)/64);Z=np.where(Y<=156,E,S+(E-S0)*k)
        # long pressed beads across the round top and along the inner slope
        for x0,ya,yb in((548,232,392),(596,226,392),(644,226,392)):Z+=rib(X,Y,[(x0,ya),(x0,yb)],3.2,9,14)
        Z-=2.2*(1-SO((np.hypot(X-612,Y-452)-22)/5));Z+=1.6*(1-SO((np.hypot(X-392,Y-470)-15)/4))
        return Z
    outer=lines_arcs([(357,147),(700,147,3),(711,157,3),(711,556),(357,556)]);H=[circ(612,452,13),circ(392,470,8),circ(372,205,4.2),circ(372,330,4.2),track(560,520,1,0,46,20)]
    cr=[]
    for x in(425,440,455,475,500,530):cr.append(np.c_[np.full(24,x),np.linspace(150,552,24)])
    for x0 in(548,596,644):
        for o in(-8,-4,0,4,8):cr.append(np.c_[np.full(18,x0+o),np.linspace(222,396,18)])
    for r in(18,23,27):cr.append(np.array(ring2(612,452,r,22)))
    for r in(12,16,19):cr.append(np.array(ring2(392,470,r,20)))
    return make('rear-inner-fender'+('' if sd=='L' else '-right'),z,(350,718,141,562),outer,H,3.,cr,mirror=sd=='R',cap=15000,sg=2)
# ---------------------------------------------------------------- firewall: X = car x, Y = car z, height = -y
def fy(x,z):
    # upper part under the cowl, lower part 68 mm further back: the scan shows the air conditioning pipes there
    fw=SO((x-110)/90);low=SO((705-57*fw-z)/(70-25*fw));mid=494+68*low
    yl=ip(x,[-700,470,690,720],[614.2,614.2,590,588]);yl=557+(yl-557)*SO((z-440)/118)
    L=[(-720,601),(-660,601.5),(-408,601.5),(-384,597),(-366,590),(-352,581),(-343,570),(-331,547),(-322,520),(-312,497)]
    yr=557+(ip(x,[p[0] for p in L],[p[1] for p in L])-557)*SO((z-560)/32)
    kl=SO((x-211-16*low)/(40-4*low));kr=SO((x+331)/22);yr2=np.where(x<-331,yr,yr)
    m=np.where(x>0,mid+(yl-mid)*kl,0);kk=SO((-306-x)/26);n=mid+(np.maximum(yr2,562)-mid)*kk
    # 4.5: the wall stands further forward above the tray of the cowl cover, right behind the painted strip
    u=SO((z-714)/18)*SO((212-x)/26)*SO((x+306)/22);return np.where(x>0,m,n)*(1-u)+(460.6+np.maximum(x-150,0)*.55+np.maximum(-265-x,0)*.75)*u
SEALB=[(-690,749),(-684,749),(-660,753),(-620,764),(-580,775),(-520,778),(-460,781),(-410,786),(-370,786),(-352,783),(-347,728),(-305,728),(-300,768),(-250,770),(-150,774),(0,775),(110,774),(150,768),(255,768),(262,794),(300,796),(350,792),(400,784),(450,776),(500,771),(550,767),(600,759),(650,746),(690,742)]
def segd(X,Z,a,b,c,d):
    "distance to a line segment"
    X=np.asarray(X,float);Z=np.asarray(Z,float);L=(c-a)**2+(d-b)**2;t=np.clip(((X-a)*(c-a)+(Z-b)*(d-b))/L,0,1);return np.hypot(X-a-t*(c-a),Z-b-t*(d-b))
def stad(a,b,c,d,r,n=12):
    "long hole round the segment (a,b)-(c,d)"
    k=np.arctan2(d-b,c-a);return [(c+r*np.cos(k-np.pi/2+i*np.pi/n),d+r*np.sin(k-np.pi/2+i*np.pi/n)) for i in range(n+1)]+[(a+r*np.cos(k+np.pi/2+i*np.pi/n),b+r*np.sin(k+np.pi/2+i*np.pi/n)) for i in range(n+1)]
def firewall():
    def h(X,Z):
        y=fy(X,Z)
        for z0,xa,xb in((528,-262,170),(574,-270,160),(728,-240,120)):y-=rib(X,Z,[(xa,z0),(xb,z0)],3.6,10,16)
        # flat stiff pad under the brake booster, raised rings round the openings
        y-=3*(1-SO((np.maximum(abs(X-368)/78,abs(Z-660)/66)-1)*70/8))
        for a,b,r in((290,551,37),(-292,520,24)):y-=2.6*(1-SO((np.hypot(X-a,Z-b)-r)/6))
        for a,b,c,d,r in((222,606,205,590,17.5),(-312,615,-287,605,17)):y-=2.*(1-SO((segd(X,Z,a,b,c,d)-r)/5))
        return 1.5-y   # a little air to the wall, so the two never run into each other
    arch=[(-255,421),(-250,434),(-238,447),(-225,452),(-200,466),(-175,475),(-150,478),(150,478),(175,475),(200,466),(225,452),(238,447),(250,434),(255,421)]
    top=[(p[0],p[1]-1.2) for p in SEALB][::-1]
    top=[(x,z,0 if abs(x) in(690,) else 6) for x,z in top];pts=[(-690,421)]+[(a,b,8 if 0<i<len(arch)-1 else 4) for i,(a,b) in enumerate(arch)]+[(690,421)]+top
    H=[circ(368,660,21)]+[circ(368+a*40,660+b*34,4.4) for a in(-1,1) for b in(-1,1)]+[track(213.5,598.0,-0.7282,-0.6854,49.35,26),track(-299.5,610.0,0.9285,-0.3714,48.93,22),circ(290,551,29),circ(-292,520,17),circ(440,498,18),circ(452,590,9),circ(-120,528-22,6),circ(120,506,6),track(-560,655,1,0,70,30)]
    H+=[circ(x,z,3.95 if z==551 else 3.4) for x,z in((-240,600),(-60,600),(150,600),(-240,700),(-60,700),(150,700),(-60,551),(150,551),(-240,551))]
    # openings where the loom and the hot air duct pass into the control unit box
    cr=[]
    for x in(-360,-350,-343,-336,-329,-322,-315,-308,-300,208,214,219,224,229,234,239,244,249,255):cr.append(np.c_[np.full(26,x),np.linspace(430,755,26)])
    for z in(470,490,510,530,550,563,577,591,604,618,632,645,657,668,679,690,701):cr.append(np.c_[np.linspace(-680,680,90),np.full(90,z)])
    for z0,xa,xb in((528,-262,170),(574,-270,160),(728,-240,120)):
        for o in(-9,-5,0,5,9):cr.append(np.c_[np.linspace(xa-6,xb+6,30),np.full(30,z0+o)])
    for a,b,r in((290,551,37),(-292,520,24)):
        for d in(0,3,6):cr.append(np.array(ring2(a,b,r+d,28)))
    for a,b,c,d,r in((222,606,205,590,17.5),(-312,615,-287,605,17)):
        for o in(0,2.5,5):q=stad(a,b,c,d,r+o,14);cr.append(np.array(q+q[:1],float))
    if 'MESH' in os.environ:
        import cowl45 as c45
        ol=poly(lines_arcs(pts));ol=[(float(a),float(b)) for a,b in ol];m=c45.trimesher(ol,H,cr[:0],2.4,err=.08,zf=h,dom=(-696,696.5,414,802.5),lg=1.5);v=m.vertices.copy();m.vertices=np.c_[v[:,0],-v[:,2],v[:,1]]
        if m.volume<0:m.invert()
        c45.out(m,'firewall',17500,40000);return
    n='firewall';make(n,h,(-696,696,414,802),lines_arcs(pts),H,2.4,cr,cap=19300,sg=2)
    w=cq.importers.importStep(OUT+n+'.step');T=cq.Plane(origin=(0,0,0),xDir=(1,0,0),normal=(0,-1,0));w=cq.Workplane(obj=w.val().moved(T.location));cq.exporters.export(w,OUT+n+'.step',opt={'write_pcurves':False})
    m=trimesh.load(OUT+n+'.stl');v=m.vertices.copy();m.vertices=np.c_[v[:,0],-v[:,2],v[:,1]];m.export(OUT+n+'.stl');print(n,m.is_watertight,m.volume,w.val().Volume(),w.val().isValid(),m.bounds.round(1).tolist())
def mat():
    "insulation on the firewall: follows the wall at an even distance, from beside the control unit box to the brake booster"
    def h(X,Z):
        r=7.;y=fy(X,Z)-r
        for k in range(1,5):
            q=r*k/4
            for i in range(16):y=np.minimum(y,fy(X+q*math.cos(i*math.pi/8),Z+q*math.sin(i*math.pi/8))-math.sqrt(max(r*r-q*q,0)))
        return 1.5-y   # a little air to the wall, so the two never run into each other
    o=[(-334,740,8),(-334,540,8),(258,540,6),(260,580,20),(256,620,30),(249,660,30),(250,705,30),(259,740,3),(244,740,3),(240,725,3),(206,725,3),(199,712,3),(-306,712,8),(-314,740,3)]
    H=[lines_arcs([(211,641,3),(237,641,3),(237,718,3),(211,718,3)]),track(213.5,598,.7283,.6853,23.35+37,37),track(-299.5,610,-.9285,.3714,26.93+34,34)]+[circ(x,z,3.9 if z==551 else 3.4) for z in(551,600,700) for x in(-240,-60,150)]
    cr=[np.c_[np.full(30,x),np.linspace(546,734,30)] for x in(206,225,232,242)]+[np.c_[np.linspace(-310,196,50),np.full(50,z)] for z in(632,645,657,668,679,690,701,712)];n='firewall-insulation'
    make(n,h,(-342,272,530,750),lines_arcs(o),H,5.,cr,cap=15000,sg=2)
    w=cq.importers.importStep(OUT+n+'.step');T=cq.Plane(origin=(0,0,0),xDir=(1,0,0),normal=(0,-1,0));w=cq.Workplane(obj=w.val().moved(T.location));cq.exporters.export(w,OUT+n+'.step',opt={'write_pcurves':False})
    m=trimesh.load(OUT+n+'.stl');v=m.vertices.copy();m.vertices=np.c_[v[:,0],-v[:,2],v[:,1]];m.export(OUT+n+'.stl');print(n,m.is_watertight,m.volume,w.val().Volume(),w.val().isValid(),m.bounds.round(1).tolist())
# ---------------------------------------------------------------- cowl cover under the windshield, read from the scan on both sides
CP={0:[(508,813),(560,848),(600,876),(650,911)],150:[(520,812),(560,838),(600,866),(655,903)],220:[(595,817),(650,860),(680,882)],300:[(622,811),(650,834),(695,868)],
380:[(630,809),(660,834),(690,852),(712,864),(730,874)],460:[(622,796),(645,805),(660,815),(675,825),(690,834),(705,844),(720,853),(745,866)],500:[(617,790),(645,796),(660,803),(675,811),(690,819),(705,828),(720,838),(755,856)],
540:[(615,783),(645,786),(660,793),(675,799),(690,806),(705,814),(720,824),(750,841),(775,852)],580:[(612,774),(630,774),(645,777),(660,783),(675,788),(690,793),(705,800),(720,810),(735,818),(750,827),(780,840),(795,848)],
620:[(606,764),(630,762),(645,763),(660,769),(675,774),(690,779),(705,786),(720,794),(735,802),(750,811),(780,827),(810,846)],655:[(600,756),(630,752),(660,755),(690,764),(720,776),(750,790),(780,807),(810,832),(828,843)],685:[(600,754),(630,746),(660,747),(690,756),(720,768),(750,782),(780,799),(810,823),(828,836)]}
_cw={}
def cowlz(x,y):
    if not _cw:
        from scipy.interpolate import RBFInterpolator as RB
        P=[(s*a,b,c) for a,l in CP.items() for b,c in l for s in((1,-1) if a else (1,))];P=np.array(P,float);_cw['f']=RB(P[:,:2],P[:,2],kernel='thin_plate_spline',smoothing=900,degree=2)
    q=np.stack([np.ravel(x),np.ravel(y)],-1);return _cw['f'](q).reshape(np.shape(x))
FRONTL=[(0,509),(80,511),(140,518),(175,540),(200,590),(230,602),(260,609),(300,622),(350,630.5),(400,630),(450,622),(500,618),(550,615),(600,608),(650,601),(676,597)]
FRONTR=[(0,509),(80,508),(150,507),(250,504),(300,511),(326,528),(341,562),(356,596),(400,612),(460,614.5),(520,614.5),(580,613.5),(620,611),(676,600)]
REAR=[(0,641),(150,649),(300,679),(380,704),(450,727),(500,745),(540,765),(570,782),(600,798),(640,818),(664,827),(676,827)]
REARC=[(0,636.3),(100,639.5),(200,647.1),(250,652.5),(300,659.2),(350,671.8),(400,687.5),(450,704.9),(500,723.8),(540,740),(570,752.7),(600,767.5),(620,780.1),(640,793.7),(660,805.7),(676,812)]   # rear edge as the master cut it, tucked under the strip at the glass
GR=[(551,638,8),(551,690,8),(541,698,8),(520,697,12),(480,687),(440,669),(400,651),(377,640,3),(377,634,3),(420,631.5),(544,630,8)]
def dish(D,r,h,w):return h*(1-SO((D-r)/w))
_dz={}
def cowldrop(x,y):
    "how far the master car lowered the cover on 28 December, when its windshield was corrected: smooth, nothing at the hood seal (cowl41.npz: height before and after)"
    if not _dz:
        from scipy.interpolate import RBFInterpolator as RB
        q=np.load('project/w/s2/cowl41.npz');X,Y,D=q['X'][::3,::3],q['Y'][::3,::3],(q['B']-q['A'])[::3,::3];k=np.isfinite(D)&(np.abs(D)<80);_dz['f']=RB(np.c_[X[k],Y[k]],D[k],kernel='thin_plate_spline',smoothing=30,neighbors=60);P=np.c_[X[k],Y[k]];r=D[k]-_dz['f'](P);k2=np.abs(r)<1.2;_dz['f']=RB(P[k2],D[k][k2],kernel='thin_plate_spline',smoothing=8,degree=1);print('drop fitted to',k2.sum(),'of',len(r),'points, off by',np.percentile(np.abs(D[k][k2]-_dz['f'](P[k2])),[50,99]).round(2))
    q=np.stack([np.ravel(x),np.ravel(y)],-1);return np.minimum(_dz['f'](q),0).reshape(np.shape(x))
def cowl():
    def z(X,Y):return z0(X,Y)+cowldrop(X,Y)
    def z0(X,Y):
        Z=cowlz(X,Y);fr=np.where(X>0,ip(X,*zip(*FRONTL)),ip(-X,*zip(*FRONTR)));rr=ip(abs(X),*zip(*REAR));d=(Y-fr)*np.where((X>150)&(X<230),.55,1);e=rr-Y
        Z=Z-7*(1-SO((d-1)/7))+2.4*np.exp(-((d-12)/4.5)**2)                                              # front edge rolled down over the seal, bead behind it
        Z=Z+5*(1-SO((e-2)/9))-9*(1-SO((676-abs(X)-1)/7))                                                 # lip under the glass, ends turned down
        for s in(1,-1):
            g=sdist(s*X,Y,poly(lines_arcs([(p[0],p[1],p[2] if len(p)>2 else 0) for p in GR])));Z-=2.6*(1-SO((-g-1)/6)) if 0 else 0;k=np.clip(1+g/7,0,1) if 0 else 0
            D=np.hypot(s*X-601,Y-656);Z+=2.2*np.exp(-((D-30)/3.4)**2)-3.2*(1-SO((D-24)/4))
        D=np.hypot(X-20,Y-598);Z+=2*np.exp(-((D-24)/3.4)**2)-2*(1-SO((D-18)/4))
        return Z
    fr=[(-a,b,14) for a,b in FRONTR[::-1]][:-1]+[(a,b,14) for a,b in FRONTL];fr=[(p[0],p[1],1.5 if abs(p[0])==676 else p[2]) for p in fr];re=[(a,b,1.5 if a==676 else 14) for a,b in REARC[::-1]]+[(-a,b,1.5 if a==676 else 14) for a,b in REARC[1:]]
    G=lines_arcs([(p[0],p[1],p[2] if len(p)>2 else 0) for p in GR]);H=[G,flip(G),circ(-601,656,19.5),circ(601,656,14),circ(20,598,14),circ(-611.5,629,2)]+[circ(s*x,y,3.6) for x,y in((90,526),(352,652),(655,612),(655,784)) for s in(1,-1)]
    cr=[]
    for L,sg in((FRONTL,1),(FRONTR,-1)):
        for o in(2,5,9,12,15,19):cr.append(np.array([(sg*a,b+o) for a,b in L if a<668]))
    for o in(3,7,11):cr.append(np.array([(a,b-o) for a,b in REARC if a<668]+[]));cr.append(np.array([(-a,b-o) for a,b in REARC if a<668]))
    for x in(669,672):
        for s in(1,-1):cr.append(np.c_[np.full(20,s*x),np.linspace(604,806,20)])
    for s in(1,-1):
        for r in(21,24,27,30,33,37):cr.append(np.array(ring2(s*601,656,r,26)))
    for r in(18,21,24,28):cr.append(np.array(ring2(20,598,r,24)))
    if 'DBG' in os.environ:
        xs=np.arange(-682,683,2.);ys=np.arange(498,835,2.);XX,YY=np.meshgrid(xs,ys);S,_=bsurf(xs,ys,z(XX,YY),.035)
        for nm,hh in [('none',[])]+[(i,[h]) for i,h in enumerate(H)]:w=solid(S,lines_arcs(fr+re),hh,2.4);print(nm,w.val().isValid(),len(w.faces().vals()))
        return
    return make('cowl-cover',z,(-682,682,498,834),lines_arcs(fr+re),H,2.4,cr,cap=17500,sg=1.5,tol=float(os.environ.get('TOL','.05')))
def cowlgrille():
    """wire-like mesh of the air intake, left; the right one is its mirror image"""
    def z(X,Y):return cowlz(X,Y)+cowldrop(X,Y)-2.6
    import manifold3d as M
    ccw=lambda p:p if sum(p[k-1][0]*p[k][1]-p[k][0]*p[k-1][1] for k in range(len(p)))>0 else p[::-1];CS=lambda p:M.CrossSection([np.array(ccw([tuple(map(float,q)) for q in p]),float)]);Q=[(p[0],p[1],p[2] if len(p)>2 else 0) for p in GR];g=CS(poly(lines_arcs(Q)));o=g.offset(4,M.JoinType.Miter,2.);i=g.offset(-.6,M.JoinType.Miter,2.);H=[];p=7.7;w=1.9
    a=math.radians(-8);c,s=math.cos(a),math.sin(a);seg=lambda q:[('l',np.array(q[k],float),np.array(q[(k+1)%len(q)],float)) for k in range(len(q))]
    for m in range(-40,40):
        for n in range(-20,20):
            u0,v0=m*p,n*p;x=CS([(480+(u*c-v*s),660+(u*s+v*c)) for u,v in((u0,v0),(u0+p-w,v0),(u0+p-w,v0+p-w),(u0,v0+p-w))])^i
            if x.is_empty() or x.area()<7 or x.offset(-.7,M.JoinType.Miter,2.).is_empty():continue
            q=x.simplify(.25).to_polygons()
            if len(q)==1 and len(q[0])>2:H.append(seg(q[0]))
    outer=seg(o.simplify(.3).to_polygons()[0]);print(len(H),'openings')
    return make('cowl-grille',z,(366,562,620,708),outer,H,1.6,[],cap=17500,sg=1.5)
if __name__=='__main__':
    for a in sys.argv[1:]:
        {'L':lambda:inner_fender('L'),'R':lambda:inner_fender('R'),'F':firewall,'M':mat,'C':cowl,'G':cowlgrille}[a]()
