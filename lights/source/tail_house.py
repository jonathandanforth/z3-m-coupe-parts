"""Left tail light: housing, gaskets, bulb holders, bulbs, studs, nuts and spacers."""
from tl_dims import *
which=sys.argv[1:]
def want(n): return not which or n in which
def ms(p,d0,d1,dy0=0.,dy1=0.,m=2.,st=2.5):   # layer between two depths, as an exact mesh solid
    a,b,c,d=p.bounds; x,z=np.meshgrid(np.linspace(a-2,c+m,int((c-a+m)/st)+2),np.linspace(b-m,d+m,int((d-b+2*m)/st)+2),indexing='ij'); return grid((TL.P(x,z,d0,dy0),TL.P(x,z,d1,dy1(x) if callable(dy1) else dy1)))^prism(p,2700,3300)
if os.environ.get('STEP'):   # the same calls, giving solids
    def ms(p,d0,d1,dy0=0.,dy1=0.,m=2.,st=2.5): return csheet(TL,p,d0,d1,dy0,dy1,n=(30,12),m=m)
    def mm(L): return L
    class T0: pass
O=sq(L0,2.9).simplify(.05); t=2.
if want('taillight_housing'):
    def fg(p,m=34,st=2.5): a,b,c,d=p.bounds; return np.meshgrid(np.linspace(a-m,c+m,int((c-a+2*m)/st)+2),np.linspace(b-m,d+m,int((d-b+2*m)/st)+2),indexing='ij')
    YS=lambda x,z:TL.y(x,z)
    bk=lambda x,z,o:np.minimum(BACK(x,z,o),YS(x,z)-RIM-2.4+o)     # never shallower than the flange
    def FS(p,d): x,z=fg(p); A=TL.P(x,z,d); B=A.copy(); B[...,1]=2700; return grid((A,B))        # everything inside depth d of the lens skin
    def BS(p,o): x,z=fg(p); return grid((np.stack([x,bk(x,z,o),z],-1),np.stack([x,0*x+3400,z],-1)))   # everything in front of the back
    def between(p,d,o): return FS(p,d)^BS(p,o)^prism(p,2700,3300)
    A=[]; S=[between(O,5.4,0.)]
    walls=unary_union([LineString([(X1,556),(X1,772)]),LineString([(X2,556),(X2,694)]),LineString([(300,Z1),(X1,Z1)]),LineString([(X1,694.2),(600,694.2),(640,691.4),(668,686.6),(760,685)])]).buffer(.9,cap_style=2,join_style=2)
    ch=[rnd(c,2.5).simplify(.05) for c in geoms(sq(O,t).difference(walls)) if c.area>150]; print('chambers',len(ch))
    B=[between(c,-3.,t) for c in ch]; H=[]
    for x,z,s,_ in TB:
        r=15.4 if s=='r' else 11.4; h=12.9 if s=='r' else 8.9; A.append(put(lz([(h-1,-t-.5),(r,-t-.5),(r,3.6),(h-1,3.6)]),x,z,D)); H.append(put(cyl(h,(0,0,-t-3),12,(0,0,1)),x,z,D))
        for a in (0,120,240): H.append(put(bx(-2.6,2.6,h-.5,h+2.,-t-3,8).rotate(V(0,0,0),V(0,0,1),a),x,z,D))
    for x,z in TS: A.append(put(lz([(0,-9),(4.6,-9),(6.4,-t),(6.4,1.4),(0,1.4)]),x,z,D).intersect(cprism(sq(L0,2.6),2700,3300)[0]))
    fl=sq(L0,.4).difference(sq(L0,4.2)).simplify(.05); S.append(ms(fl,0.,0.,RIM+.3,RIM+2.3))
    RB=unary_union([LineString([(x_,575),(x_,750)]) for x_ in (420,480,520,560,570,640,656)]+[LineString([(385,z_),(700,z_)]) for z_ in (590,626,650,706,735)]).buffer(.8,cap_style=2).intersection(sq(L0,5.))
    for x,z,s,_ in TB: p=np.array(ax(x,z,D).toTuple()[0]); RB=RB.difference(Point(p[0],p[2]).buffer(18.5 if s=='r' else 14))
    for x,z in TS: p=np.array(ax(x,z,D).toTuple()[0]); RB=RB.difference(Point(p[0],p[2]).buffer(6.8))
    S+=[(BS(g,-1.2)-BS(g,.6))^FS(g,8.)^prism(g,2700,3300) for g in geoms(RB)]
    if os.environ.get('STEP'):
        r=S[0]
        for q in S[1:]+A: r=r.fuse(q)
        print('fused',r.Volume(),flush=True)
        for q in B+H: r=r.cut(q)
        r=max(r.Solids(),key=lambda q:q.Volume()); print('STEP tail housing',r.isValid(),r.Volume(),flush=True); cq.exporters.export(cq.Workplane(obj=r),OUTDIR+'/taillight_housing.step'); sys.exit()
    k=(add(*S,mm(A))-add(*B)-mm(H)).simplify(.01); P=T(k).split(only_watertight=False); print([round(p.volume) for p in P if p.volume>20]); save('taillight_housing',None,max(P,key=lambda q:q.volume))
if want('taillight_gasket'):
    if os.environ.get('STEP'): add=lambda a,b:a.fuse(b); T=lambda k:k
    g0=sq(L0,.3).difference(sq(L0,2.75)).simplify(.05); g1=sq(OPEN,.7).difference(sq(L0,1.3)).difference(sbox(300,500,800,570.5)).simplify(.05); g2=sq(OPEN,.7).difference(L0.buffer(.25)).simplify(.05); GK=T(add(ms(g0,0.,0.,RIM+2.5,RIM+7.),ms(g1,0.,0.,RIM+4.6,RIM+5.8),ms(g2,0.,0.,3.4,RIM+5.)))
    if os.environ.get('STEP'): print('STEP gasket',GK.isValid(),GK.Volume(),flush=True); cq.exporters.export(cq.Workplane(obj=GK),OUTDIR+'/taillight_gasket.step'); sys.exit()
    save('taillight_gasket',None,GK)
if want('taillight_gasket_strip'):
    r=sq(OPEN,.7).difference(sq(OPEN,3.1)).intersection(Polygon([(512,700),(512,800),(760,800),(760,560),(690,560),(690,590),(650,690)])).simplify(.04); r=max(geoms(r),key=lambda g:g.area); GS=ms(r,0.,0.,1.7,3.35)
    if os.environ.get('STEP'): print('STEP strip',GS.isValid(),GS.Volume(),flush=True); cq.exporters.export(cq.Workplane(obj=GS),OUTDIR+'/taillight_gasket_strip.step'); sys.exit()
    save('taillight_gasket_strip',None,T(GS))
SB_=10.3   # the 21 W bulb's pins sit this far behind the housing's back: a P21W is 50 mm long (52.5 at most, 26.5 wide, Osram), light centre 31.8 from the pins
up=lambda q,d:q.moved(cq.Location(V(0,0,d)))
def socket(s):
    k=SB_ if s=='r' else 0.; r=12.4 if s=='r' else 8.4; i=7.8 if s=='r' else 4.9; fw=1.6 if s=='r' else 1.2; b=lz([(0,9.5+k),(i,9.5+k),(i,-4.5),(r-1.8,-4.5),(r-1.8,3.9),(r+fw,3.9),(r+fw,6.2),(r-.4,6.2),(r-1.2,19.+k),(r-3.2,21.+k),(0,21.+k)]); L=[bx(-2.2,2.2,r-2.,r+1.9,-4.2,-2.3).rotate(V(0,0,0),V(0,0,1),a) for a in (30,150,270)]
    L+=[bx(-.8,.8,r-2.4,r+.9,6.,18.+k).rotate(V(0,0,0),V(0,0,1),a) for a in range(0,360,20)]; o=b.fuse(*L,bx(-r-1.,r+1.,-2.,2.,10.+k,17.+k))
    if s=='r': o=o.cut(*[bx(q*8.2-1.3,q*8.2+1.3,-1.3,1.3,-5,3.+k) for q in (-1,1)])
    return o.cut(bx(-5,5,-1.6,1.6,19.4+k,22+k))
def contact(s):
    k=SB_ if s=='r' else 0.; i=6.6 if s=='r' else 3.8; return up(bx(-1.6,1.6,-1.6,1.6,8.9,9.5).fuse(cyl(1.5,(0,0,7.2),2.,(0,0,1)),bx(-1.2,1.2,0,i,8.9,9.4)),k)
base21=lambda:up(lz([(0,7.1),(3,7.1),(3,5.8),(7.5,5.8),(7.5,-13.4),(6.9,-13.4),(6.9,4.8),(0,4.8)]).fuse(cyl(.95,(-9.1,0,0.),18.2,(1,0,0)).cut(cyl(6.9,(0,0,-3),6,(0,0,1)))),SB_)
glass21=lambda:up(lz([(0,-7.),(6.3,-7.),(6.5,-14.4),(7.3,-17.4),(9.2,-21.2),(11.2,-24.9),(12.3,-28.4),(12.5,-31.),(12.,-34.4),(10.6,-37.6),(8.2,-40.3),(5.,-42.1),(2.4,-42.7),(0,-42.8),(0,-41.9),(2.2,-41.8),(4.7,-41.2),(7.6,-39.6),(9.8,-37.1),(11.1,-34.1),(11.6,-31.),(11.4,-28.6),(10.4,-25.4),(8.4,-21.7),(6.5,-17.8),(5.6,-14.6),(5.5,-8.),(0,-8.)]),SB_)
def fil21(): return [up(q,SB_) for q in [helix((-3.6,0,-31.8),(1,0,0),.62,.7,7.2,.13)]+[tube([(k*2.2,0,-8.2),(k*2.6,.3,-16),(k*3.2,.4,-24),(k*3.7,0,-31.4)],.3) for k in (-1,1)]]
glass5=lambda:bx(-4.6,4.6,-1.3,1.3,-5.,5.).fuse(lz([(0,-3.6),(3.9,-3.6),(5.0,-6.),(5.0,-16.2),(3.6,-20.),(1.3,-21.5),(0,-21.8),(0,-20.9),(1.1,-20.6),(3.,-19.2),(4.1,-15.9),(4.1,-6.5),(0,-6.5)]))
fil5=lambda:[helix((-2.2,0,-14.6),(1,0,0),.45,.55,4.4,.1)]+[tube([(k*1.6,0,-6.7),(k*2.,.2,-11),(k*2.3,0,-14.4)],.22) for k in (-1,1)]
for x,z,s,n in TB:
    if want('taillight_socket_'+n): save('taillight_socket_'+n+('_yellow' if n=='turn' else ''),put(socket(s),x,z,D+0.))
    if want('taillight_contact_'+n): save('taillight_contact_'+n,put(contact(s),x,z,D))
    if s=="r":
        if want(f'taillight_bulb_{n}_base'): save(f'taillight_bulb_{n}_base',put(base21(),x,z,D))
        if want(f'taillight_bulb_{n}_glass'): save('taillight_turn_bulb_glass' if n=='turn' else f'taillight_bulb_{n}_glass',put(glass21(),x,z,D))
        if want(f'taillight_bulb_{n}_filament'): save(f'taillight_bulb_{n}_filament',[q.moved(ax(x,z,D)) for q in fil21()])
    else:        # 5 W glass-base bulb
        if want(f'taillight_bulb_{n}_glass'): save(f'taillight_bulb_{n}_glass',put(glass5(),x,z,D))
        if want(f'taillight_bulb_{n}_filament'): save(f'taillight_bulb_{n}_filament',[q.moved(ax(x,z,D)) for q in fil5()])
for i,(x,z) in enumerate(TS,1):
    if want('taillight_studs'): save(f'taillight_stud_{i}',put(thread((0,0,1.45),(0,0,1),2.5,16.,.8).fuse(cyl(4.4,(0,0,1.45),1.2,(0,0,1))),x,z,D))
    if want('taillight_nuts'):
        q=cq.Workplane('XY').workplane(offset=7.4).polygon(6,8/math.cos(math.pi/6)).extrude(4.6).union(cq.Workplane('XY').workplane(offset=7.4).circle(6.2).extrude(1.2)).cut(cq.Workplane('XY').circle(2.52).extrude(20)).val(); save(f'taillight_nut_{i}',put(q,x,z,D))
    if want('taillight_spacers'): save(f'taillight_spacer_{i}',put(lz([(2.7,2.75),(5.6,2.75),(5.6,3.5),(4.2,3.7),(4.2,6.5),(2.7,6.5)]).cut(*[bx(-.5,.5,3.6,4.6,3.6,6.6).rotate(V(0,0,0),V(0,0,1),a) for a in range(0,360,60)]),x,z,D))
if 'LOCAL' in which:   # one copy of each repeated part at the origin, and where each one goes
    import builtins; put=lambda s,x,z,d:s; L={}
    save('local_stud',thread((0,0,1.45),(0,0,1),2.5,16.,.8).fuse(cyl(4.4,(0,0,1.45),1.2,(0,0,1))))
    save('local_nut',cq.Workplane('XY').workplane(offset=7.4).polygon(6,8/math.cos(math.pi/6)).extrude(4.6).union(cq.Workplane('XY').workplane(offset=7.4).circle(6.2).extrude(1.2)).cut(cq.Workplane('XY').circle(2.52).extrude(20)).val())
    save('local_spacer',lz([(2.7,2.75),(5.6,2.75),(5.6,3.5),(4.2,3.7),(4.2,6.5),(2.7,6.5)]).cut(*[bx(-.5,.5,3.6,4.6,3.6,6.6).rotate(V(0,0,0),V(0,0,1),a) for a in range(0,360,60)]))
    for s,n in (('r','21w'),('s','5w')): save('local_socket_'+n,socket(s)); save('local_contact_'+n,contact(s))
    save('local_bulb_21w_base',base21())
    save('local_bulb_21w_glass',glass21()); save('local_bulb_21w_filament',fil21())
    save('local_bulb_5w_glass',glass5())
    save('local_bulb_5w_filament',fil5())
    F={}
    for nm,(x,z) in {**{n:(x,z) for x,z,s,n in TB},**{str(i):q for i,q in enumerate(TS,1)}}.items():
        X=np.cross([0,0,1.],-SN); X/=np.linalg.norm(X); p=np.array([x,SHEET(x,z),z])+SN*GAP; F[nm]=[p.tolist(),X.tolist(),(-SN).tolist()]
    json.dump(F,open('work/w/frames.json','w'))
