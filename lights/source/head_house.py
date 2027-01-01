"""Left headlight: housing with brackets, caps, adjusters, clips, turn signal bulb and holder, plugs and cables."""
from lib import *
from hl_dims import *
which=sys.argv[1:]
def want(n): return not which or n in which
Yb=lambda f:(lambda x,z:f(x)-HL.y(x,z))
YHI=lambda x:np.interp(x,[280,300,330,352,720],[-636,-622,-585,-556,-556])   # back wall round the high beam
YLO=lambda x:np.full(np.shape(x),-446.)                                     # back wall round the low beam
YTU=lambda x:HL.y(x,np.full(np.shape(x),568.))+64                                 # back wall behind the turn signal
P0=sq(L0,3.2).simplify(.05); t=2.2
ZH=P0.intersection(sbox(0,0,436,900)); ZL=rnd(P0.intersection(unary_union([sbox(436,0,530,900),Point(515,573).buffer(83,48)])),4.)
def tub(z,f,g=0.,front=15.5): 
    p=z if g==0 else sq(P0,g).intersection(z.buffer(-g,quad_segs=8)); p=p.simplify(.05)
    return csheet(HL,p,0.,0.,front,(lambda x,zz:Yb(f)(x,zz)-g*1.),n=(64,9))
def ring(c,yw,steps): return [rev([(r0,-t-1),(r1,-t-1),(r1,h),(r0,h)],(c[0],yw,c[1])) for r0,r1,h in steps]
def box(x0,x1,y0,y1,z0,z1,r=0.):
    b=cq.Workplane(obj=bx(x0,x1,y0,y1,z0,z1)); return (b.edges('|Y').fillet(r) if r else b).val()
if want('headlight_housing'):
    front=lambda x,z:rim(x,z)*0+15.5
    A=csheet(HL,P0,0.,0.,15.5,Yb(YTU),n=(64,9))
    zh=ZH.union(sbox(420,500,437,620)).intersection(P0)   # the rooms inside run into each other
    B=[csheet(HL,sq(P0,t).simplify(.05),0.,0.,-20.,(lambda x,z:Yb(YTU)(x,z)-t),n=(64,9)),csheet(HL,sq(ZH,t).simplify(.05),0.,0.,-20.,(lambda x,z:Yb(YHI)(x,z)-t),n=(64,9)),csheet(HL,sq(ZL,t).simplify(.05),0.,0.,-20.,(lambda x,z:Yb(YLO)(x,z)-t),n=(64,9))]
    Q=[A,tub(ZH,YHI),tub(ZL,YLO)]
    # raised rings and collars for the caps
    lim=cprism(P0,-900,-200)[0]
    R=ring(HC,-556.,[(28.,50.5,3.2),(28.,42,6.4),(28.,33.,12.5)])+ring(LC,-446.,[(30.,68,3.2),(30.,52,6.4),(30.,36.,15.)])
    Q+=[*[r.intersect(lim) for r in R[:2]+R[3:5]],R[2],R[5]]
    # catches for the caps, round the collars
    for c,r,y in ((HC,33.,-556+8.6),(LC,36.,-446+11.)):
        for a in (45,165,285): Q+=[bx(-5,5,0,2.,r-1,r+1.6).rotate(V(0,0,0),V(0,1,0),a).moved(cq.Location(V(c[0],y,c[1])))]
    x,z=TB; yt=float(YTU(x))
    # adjuster towers, pivot, screw bosses
    for k,(ax,az,yf,yw) in ADJ.items(): Q+=[rev([(0,-9),(7.5,-9),(9.4,-t),(9.4,4),(7.6,7),(7.6,12),(0,12)],(ax,yw,az)).intersect(cprism(L0.buffer(-1.),-900,-200)[0])]
    Q+=[rev([(0,-t-1),(10.5,-t-1),(10.5,1.5),(7,3.5),(3.6,5.),(3.,6.4),(0,6.8)],(PIV[0],-556.,PIV[1]))]
    for bxx,bz,f in ((663,527,YTU),(612,599,YTU),(402,603,YHI),(690,590,YTU)):
        y=float(f(np.array(bxx))); Q+=[rev([(0,-t-1),(4.6,-t-1),(4.2,4),(0,4)],(bxx,y,bz))]
    # stiffening ribs
    for a in (100,128,205,232,262): 
        u=math.radians(a); Q+=[bx(-.9,.9,-1.,4.6,33.5,50.5).rotate(V(0,0,0),V(0,1,0),a).moved(cq.Location(V(HC[0],-556.,HC[1]))).intersect(lim)]
    for a in (15,60,100,140,175,215,250,290,330): Q+=[bx(-.9,.9,-1.,5.4,40,66).rotate(V(0,0,0),V(0,1,0),a).moved(cq.Location(V(LC[0],-446.,LC[1]))).intersect(lim)]
    Q+=[box(437,452,-520,-441,548,574,1.5).intersect(lim),*[bx(x_,x_+1.8,float(YHI(np.array(x_)))-1,-552.,594,606).intersect(lim) for x_ in (306,314,322,330)]]
    for x_ in (598,606): Q+=[bx(x_,x_+1.8,-500,-452,530,585).intersect(lim)]
    for z_ in (545,592): Q+=[bx(655,692,float(YTU(np.array(655.)))-30,float(YTU(np.array(690.)))+8.,z_,z_+1.8).intersect(csheet(HL,P0,0.,0.,40,70.,n=(40,9)))]
    # flange behind the lens skirt
    fl=L0.buffer(1.6).difference(sq(L0,4.)).simplify(.05); FL=grid((lambda x,z:(HL.P(x,z,0.,rim(x,z)+.35),HL.P(x,z,0.,rim(x,z)+2.6)))(*np.meshgrid(np.linspace(283,721,220),np.linspace(507,617,56),indexing='ij')))^prism(fl,-900,-250)
    # two top brackets: foot, upright plate with a square hole, side gussets
    for x_,yb in ((426.,-572.),(602.,-480.)):
        zt=L0.intersection(LineString([(x_,560),(x_,700)])).bounds[3]
        pl=cq.Workplane(cq.Plane(V(x_,yb,zt),xDir=V(1,0,0),normal=V(0,-1,0))).polyline([(-20,-6),(24,-6),(24,0),(12,17),(9,27),(5,31),(-10,31),(-14,27),(-14,6),(-20,2)]).close().extrude(-2.6).val()
        pl=pl.cut(bx(x_-6.4,x_+3.6,yb-1,yb+4,zt+14,zt+24)); g=[cq.Workplane(cq.Plane(V(x_+q,yb+2.,zt),xDir=V(0,1,0),normal=V(1,0,0))).polyline([(0,-6),(26,-6),(26,0),(0,h)]).close().extrude(2.2).val() for q,h in ((-14.,19),(9.,15))]
        Q+=[pl,*g,bx(x_-20,x_+24,yb,yb+28,zt-6,zt-1.)]
    # inner lower tab with its square hole
    tab=cq.Workplane(cq.Plane(V(0,0,515.),xDir=V(1,0,0),normal=V(0,0,1))).polyline([(306,-660),(352,-640),(352,-592),(346,-586),(312,-586),(306,-592)]).close().extrude(3.).val().cut(bx(322,332,-612,-602,510,520)); Q+=[tab.cut(csheet(HL,L0,0,0,-30,47.)),bx(346,350,-602,-592,515,524)]
    # plate at the outer rear edge, with a slot
    pt=cq.Workplane(cq.Plane(V(704,-378,0),xDir=V(.55,.835,0),normal=V(.835,-.55,0))).center(6,569).slot2D(62,30,90).extrude(3.).val(); 
    pt=pt.cut(cq.Workplane(cq.Plane(V(704,-378,0),xDir=V(.55,.835,0),normal=V(.835,-.55,0))).center(9,569).slot2D(38,9,90).extrude(6,both=True).val()); Q+=[pt,bx(690,703,-392,-374,552,556).cut(csheet(HL,P0,0,0,-30,30.))]
    # hollow out, then the openings
    PR=rev([(0,-t-8),(3.2,-t-8),(3.2,-t+1),(0,-t+1)],(PIV[0],-556.,PIV[1])),cq.Solid.makeSphere(4.,V(PIV[0],-588.5,PIV[1]),V(0,1,0),-90,90,360),cyl(2.4,(PIV[0],-588.5,PIV[1]),32.)
    H=[cyl(28.2,(HC[0],-600,HC[1]),80),cyl(30.2,(LC[0],-500,LC[1]),90),cyl(17.6,(x,yt-20,z),50)]+[cyl(3.3,(ax,yw-30,az),60) for k,(ax,az,yf,yw) in ADJ.items()]
    if os.environ.get('STEP'):
        fs=csheet(HL,fl,0.,0.,lambda x,z:rim(x,z)+.35,lambda x,z:rim(x,z)+2.6,n=(90,14)); well=rev([(17.6,-3.2),(24.6,-3.2),(24.6,60),(22.8,60),(22.8,2),(21.5,2.),(21.5,7.2),(17.6,7.2)],(x,yt,z)); cut=B+H+[cyl(22.8,(x,yt+2,z),60)]
        r=Q[0]
        for q in Q[1:]+[fs]: r=r.fuse(q)
        print('fused',r.Volume(),flush=True)
        for q in cut: r=r.cut(q)
        r=r.fuse(*PR,well.intersect(Q[0]),well.intersect(cyl(25,(x,yt-4,z),13.1))); r=max(r.Solids(),key=lambda q:q.Volume()); print('STEP housing',r.isValid(),r.Volume(),flush=True); cq.exporters.export(cq.Workplane(obj=r),OUTDIR+'/headlight_housing.step'); sys.exit()
    import time; t0=time.time(); well=rev([(17.6,-3.2),(24.6,-3.2),(24.6,60),(22.8,60),(22.8,2),(21.5,2.),(21.5,7.2),(17.6,7.2)],(x,yt,z)); tubm=mm(Q[:3]); k=(mm(Q)+FL)-mm(B)-mm(H+[cyl(22.8,(x,yt+2,z),60)])+mm(list(PR))+(mm(well)^(tubm+mm(cyl(25,(x,yt-4,z),13.1)))); k=k.simplify(.008); P=T(k).split(only_watertight=False); print('mesh',round(time.time()-t0,1),[(round(p.volume/1e3,2),p.bounds.round().tolist()) for p in P if abs(p.volume)>5])
    save('headlight_housing',None,max(P,key=lambda q:q.volume))
# --- caps, with finger ribs and three catches
def cap(c,yw,r,h,sg=1):
    o=rev([(0,h),(r-6,h),(r,h-3.5),(r+1.6,2.),(r+3.6,1.),(r+3.6,-1.2),(r,-1.2),(r,h-4.5),(r-6.6,h-1.9),(0,h-1.9)],(c[0],yw,c[1])); L=[]
    for a in range(0,360,12): L.append(bx(-1.1,1.1,2.4,h-4,r+.2,r+2.5).rotate(V(0,0,0),V(0,1,0),a).moved(cq.Location(V(c[0],yw,c[1]))))
    L+=[rev([(r*.62,h-1),(r*.62+1.6,h-1),(r*.62+1.6,h+1.2),(r*.62,h+1.2)],(c[0],yw,c[1])),bx(c[0]-2.2,c[0]+2.2,yw+h-1,yw+h+3.,c[1]-r*.62,c[1]+r*.62)]
    return o.fuse(*L).cut(cyl(3.4,(c[0]+sg*r*.42,yw+h-6,c[1]-r*.36),12))
if want('headlight_cap_high'): save('headlight_cap_high',cap(HC,-556+7.8,35.2,24.))
if want('headlight_cap_low'): save('headlight_cap_low',cap(LC,-446+7.8,38.2,26.,-1))
# --- adjusters: ball screw, holder, grip wheel
for k,(ax,az,yf,yw) in ADJ.items():
    if want(f'headlight_adjuster_{k}'):
        L=yw+20-yf; s=thread((ax,yf+4,az),(0,1,0),2.8,L-10,1.6).fuse(cq.Solid.makeSphere(3.9,V(ax,yf+1.5,az),V(0,1,0),-90,90,360),cyl(2.2,(ax,yf+1.5,az),6))
        w=rev([(0,12.6),(6,12.6),(6,14.2),(11.6,14.2),(12.6,15.4),(12.6,20.4),(11.6,21.6),(9.6,21.6),(9.6,17.2),(4.2,17.2),(4.2,23.),(3.2,24.),(0,24.)],(ax,yw,az))
        w=w.fuse(*[bx(-1.,1.,17.,20.8,3.6,10.2).rotate(V(0,0,0),V(0,1,0),a).moved(cq.Location(V(ax,yw,az))) for a in (0,90,180,270)]).cut(*[cyl(1.3,(ax+13.2*math.sin(math.radians(a)),yw+13,az+13.2*math.cos(math.radians(a))),10) for a in range(0,360,30)],bx(ax-.7,ax+.7,yw+21.6,yw+25,az-5,az+5))
        save(f'headlight_adjuster_{k}',s.fuse(w))
# --- spring clips that hold lens and housing together
def clip(x_,top):
    q=L0.intersection(LineString([(x_,560),(x_,700 if top else 400)])).bounds; z=q[3] if top else q[1]; k=1 if top else -1; zz=z-3*k; y=float(HL.y(x_,zz)); d=float(rim(x_,zz)); g={462:5.6,683:7.4}.get(x_,3.1)
    c=1/math.hypot(1,float(HL.grad(x_,zz)[0])); y0=d*c-8.; y1=(d+2.6)*c+.9; pr=[(y0,z+k*g),(y1,z+k*g),(y1,z-k*2.6),(y1+.8,z-k*2.6),(y1+.8,z+k*(g+.8)),(y0-.8,z+k*(g+.8)),(y0-.8,z+k*(g-1.)),(y0,z+k*(g-1.))]
    s=cq.Workplane(cq.Plane(V(-6.5,0,0),xDir=V(0,1,0),normal=V(1,0,0))).polyline(pr).close().extrude(13.).val().rotate(V(0,0,0),V(0,0,1),math.degrees(math.atan(float(HL.grad(x_,zz)[0])))).moved(cq.Location(V(x_,y,0))); return s if s.Volume()>0 else cq.Solid(s.wrapped.Reversed())
for i,(x_,tp) in enumerate(((462,1),(645,1),(386,0),(519,0),(683,0)),1):
    if want(f'headlight_clip_{i}'): save(f'headlight_clip_{i}',clip(x_,tp))
# --- turn signal bulb and holder
x,z=TB; yt=float(YTU(x))
if want('headlight_turn_socket'):
    s=rev([(8.2,-9),(15.6,-9),(15.6,9.4),(20.6,9.4),(21.6,10.4),(21.6,14.),(19.,15.6),(15.,15.6),(15.,24.),(0,24.),(0,12.),(8.2,12.)],(x,yt,z)); s=s.fuse(*[bx(-3,3,-6.,-3.4,15,17.2).rotate(V(0,0,0),V(0,1,0),a).moved(cq.Location(V(x,yt,z))) for a in (20,140,260)],bx(x-10,x+10,yt+22,yt+36,z-7,z+7).cut(bx(x-8,x+8,yt+26,yt+37,z-5,z+5)),*[bx(-1.2,1.2,15.2,20.7,14.3,18.4).rotate(V(0,0,0),V(0,1,0),a).moved(cq.Location(V(x,yt,z))) for a in range(0,360,30)]).cut(*[bx(x+q*8.2-1.3,x+q*8.2+1.3,yt-10,yt+4,z-1.3,z+1.3) for q in (-1,1)]); s=s.fuse(*[bx(x+a-.4,x+a+.4,yt+20,yt+34,z-1.4,z+1.4) for a in (-4,0,4)]); save('headlight_turn_socket',s)
if want('headlight_turn_socket_seal'): save('headlight_turn_socket_seal',cq.Solid.makeTorus(18.,1.1,V(x,yt+8.4,z),V(0,1,0)).intersect(cyl(30,(x,yt+7.25,z),2.1)))
yb=yt+4.  # bottom of the bulb's metal base
if want('headlight_turn_bulb_base'):
    s=rev([(0,0),(3,0),(3,1.4),(7.5,1.4),(7.5,-14.5),(6.9,-14.5),(6.9,-1.),(0,-1.)],(x,yb,z)).fuse(cyl(1.6,(x-3.4,yb,z),2.),cyl(1.6,(x+3.4,yb,z),2.),cyl(1.,(x-9.4,yb-7,z),18.8,(1,0,0)).cut(cyl(6.9,(x,yb-13,z),12.5))); save('headlight_turn_bulb_base',s)
if want('headlight_turn_bulb_glass'):
    pr=[(0,-9.),(6.4,-9),(6.6,-15.),(8.4,-20),(11.6,-26),(12.6,-32),(11.4,-38),(8,-42.4),(4,-44.2),(0,-44.6),(0,-43.7),(3.7,-43.3),(7.4,-41.6),(10.6,-37.6),(11.7,-32),(10.8,-26.4),(7.6,-20.6),(5.8,-15.4),(5.6,-11),(0,-11)]; save('headlight_turn_bulb_glass',rev(pr,(x,yb,z)))
if want('headlight_turn_bulb_filament'): save('headlight_turn_bulb_filament',[helix((x-3.6,yb-31,z+q),(1,0,0),.6,.7,7.2,.13) for q in (0,3.2)]+[tube([(x+k*2.2,yb-11.3,z+q*.6),(x+k*3.,yb-22,z+q),(x+k*3.7,yb-30.9,z+q+.55)],.28) for q in (0,3.2) for k in (-1,1)])
# --- plugs and cables from the bulbs through the caps to one plug on the housing
if want('headlight_cable'):
    save('headlight_cable',[tube([(HC[0]+3,-543.,HC[1]-23.),(HC[0]+10,-533,HC[1]-17),(HC[0]+14.8,-526,HC[1]-12.7),(HC[0]+18,-515,HC[1]-14),(406,-507,549),(425,-484,547),(430,-458,549),(431,-432,551),(437,-419,555),(445.5,-421.5,558)],2.3),
        tube([(512,-427.4,555),(508,-422,555.5),(501,-416.5,558.5),(496,-406.5,559.5),(480,-405,560),(462,-409,563),(447,-421.4,565)],2.3)])
if want('headlight_plug'):
    save('headlight_plug',box(438.,451.,-441.,-424.,549,573,1.5).fuse(*[bx(437.2,451.8,-438+4*i,-436.4+4*i,551,571) for i in range(3)],bx(442,447,-441,-428,573,575.)))
