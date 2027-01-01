"""front housing with brackets, rear housing, rubber seals, adjusters, vents, level, clips, screws"""
from h2 import *
which=sys.argv[1:]; want=lambda n:not which or n in which
SQ=sq(L0,2.9); up=lambda z0,z1:None
BOSS=lambda x:13. if x<650 else 0.                         # the boss nearest the low beam stands taller
HOLE=[(HC[0],HC[1],32.5),(LC[0],LC[1],44.)]
def boxhole(x,z,w,h,r=2.2): return sbox(x-w/2,z-h/2,x+w/2,z+h/2).buffer(-r).buffer(r,quad_segs=8)
def plate(p,y0,y1): return prism(p,y0,y1)
def gus(x0,x1,P): return m3.Manifold.extrude(XS(P),x1-x0).rotate([90,0,0]).rotate([0,0,90]).translate([x0,0,0])     # (y,z) outline pushed along x
O=RP.buffer(1.8,quad_segs=10); e_=lambda x,z:edge(x,z,O); base=lambda x,z:YRF(x)+3.6
cone=lambda x,z,c,r,y,k:np.where((x-c[0])**2+(z-c[1])**2<r*r,y,y-(np.hypot(x-c[0],z-c[1])-r)*k)
smax=lambda a,b,w=1.8:np.maximum(a,b)+w*np.log1p(np.exp(-np.abs(a-b)/w)); smin=lambda a,b,w=1.8:np.minimum(a,b)-w*np.log1p(np.exp(-np.abs(a-b)/w))   # creases with a soft radius, as molded parts have
GWD=lambda x,z:2.2+3.8*st((np.minimum(np.hypot(x-LC[0],z-LC[1])-76.,np.hypot(x-HC[0],z-HC[1])-74.))/8.)   # the groove round the bowl narrows where the round lenses need the room
def yo(x,z):
    body=smax(smax(cone(x,z,HC,33.8,ZHB,.95),cone(x,z,LC,45.2,-410.,1.05)),YRF(x)+15.); return smin(body,base(x,z)+4.+3.1*np.maximum(e_(x,z)-GWD(x,z),0),1.3)
if want('housing'):
    ch=L0.buffer(2.3,quad_segs=8).difference(sq(L0,4.6)); D=lambda x,z:F(x,z)+DEPTH(x,z)
    top=Polygon([(379,585),(379,700),(740,700),(740,585)])       # the seal shows along here
    Q=[slope(vol(ch,lambda x,z:D(x,z)-5.,lambda x,z:D(x,z)+4.5,1.5,1.)-vol(L0.buffer(.35).difference(sq(L0,2.8)),lambda x,z:D(x,z)-9.,lambda x,z:D(x,z)+.4,1.5,1.)-vol(top.difference(sq(L0,.3)),lambda x,z:D(x,z)-9.,lambda x,z:D(x,z)+1.6,1.5,1.))]
    # step behind the cover's rear edge, up to the raised roof
    Q.append(vol(L1.buffer(1.4).difference(sq(L0,5.)).intersection(sbox(0,524,900,900)),lambda x,z:D(x,np.minimum(z,612))+1.4,lambda x,z:D(x,np.minimum(z,612))+4.4,1.5,1.))
    face=unary_union([sq(L0,3.6)]); hb=[disc(HC,RH+6.9).intersection(sbox(0,ZBH-1.2,900,ZT+1.)),disc(LC,RL+6.3).intersection(sbox(0,ZBL-1.2,900,ZT+1.))]
    # black surround, dished between the lamps, with a raised lip round each opening
    fr=lambda x,z:np.minimum(YB(x,z),1e9); Q.append(vol(face,fr,lambda x,z:YB(x,z)+2.3,1.4,1.4)-add(*[prism(h,-900,-150) for h in hb])-prism(WT.buffer(.5),-900,-150))
    for h in hb: Q.append(vol(h.buffer(1.7,quad_segs=10).difference(h).intersection(face),lambda x,z:YB(x,z)-1.4,lambda x,z:YB(x,z)+2,1.2,1.2))
    # shell: roof and floor from the cover back to the joint, and the room for the turn signal
    A=SQ.intersection(sbox(0,0,600,900).union(disc(LC,76.))); Q.append(vol(A.difference(sq(A,2.2)),lambda x,z:np.minimum(D(x,z),YB(x,z)),lambda x,z:YRF(x)+1.,2,2))
    B=SQ.intersection(sbox(586,0,900,900)).difference(disc(LC,74.)); wall=lambda x,z:np.maximum(YW(x),YB(x,z)+5)
    Q.append(vol(B.difference(sq(B,2.2)),lambda x,z:np.minimum(D(x,z),YB(x,z)),lambda x,z:wall(x,z)+2.2,2,2)); Q.append(vol(B,wall,lambda x,z:wall(x,z)+2.2,1.5,1.5))
    # joint flange, five catches
    fl_=RP.buffer(4.4,quad_segs=10); Q.append(vol(fl_.difference(sq(RP,2.6)),lambda x,z:YRF(x)-1.4,lambda x,z:YRF(x)+3.4,2,2)); Q.append(vol(fl_.difference(sq(fl_,2.)),lambda x,z:YRF(x)-1.4,lambda x,z:YRF(x)+9.,1.5,1.5))
    # dome for the turn signal bulb
    x,z=TB; yb=float(YW(x)); ye=YTB+17; hd=lambda o:[(0,-470),(40.-o,-470),(40.-o,yb-4)]+[(24.5-o+(15.5)*math.cos(t)**1.5,yb-4+22*math.sin(t)) for t in np.linspace(.1,math.pi/2,16)]+[(21.9-o,ye+(1 if o else 0)),(0,ye+(1 if o else 0))]; dm=[turnp(hd(o),(TB[0],0,TB[1]),160)^prism(sq(B.intersection(sbox(611,0,900,900)),o),-900,-150) for o in (0.,2.3)]; full=dm[1]-vol(B,-900.,lambda x,z:wall(x,z)-.1,2,2); Q.append(dm[0]-vol(B,-900.,wall,2,2)-dm[1])
    # roof: one raised deck from the cover's edge back over the joint, with a rounded bar along its rear edge
    xx=np.arange(352,701,3.); dz=lambda x:float(ZS(min(max(x,347),701)))+.9
    rear=[(700,YS(700)+15),(660,YS(660)+17),(622,YS(622)+20),(609,-414),(604,-388),(554,-388),(552,-404),(481,-434.5),(411,-467),(390,-478),(368,-497),(352,YS(352)+16)]; DK=[(x,float(YS(x))+1.6) for x in xx]+[(a,float(b)) for a,b in rear]
    band=lambda a,b:Polygon([(x,dz(x)+a) for x in xx]+[(x,dz(x)+b) for x in xx[::-1]]); on=lambda P,a,b:polyz(P,560,700)^prism(band(a,b),-900,-150)
    Q.append(on(DK,-2.3,0)); Q.append(on([(x,float(YS(x))+1.6) for x in xx]+[(x,float(YS(x))+6.4) for x in xx[::-1]],-.2,.9))
    bar=[(411,-468.),(481,-435.5),(552,-405.)]
    for p,q in zip(bar[:-1],bar[1:]):
        p,q=np.array(p),np.array(q); u=(q-p)/np.linalg.norm(q-p); n_=np.array([-u[1],u[0]]); p=p-u*2; q=q+u*2
        for w,a,b in ((5.2,-3.4,.9),(4.2,.8,1.9),(2.6,1.8,2.7)): Q.append(on([p-n_*w,q-n_*w,q+n_*w,p+n_*w],a,b))
    for (a,b),(c_,d_) in zip(bar[:-1],bar[1:]): Q.append(on([(a,b-4),(c_,d_-4),(c_,d_-1),(a,b-1)],-9.,-.2))
    # low ribs that fan out from two points
    def rib(p,q,h=2.6,w=1.5):
        p,q=np.array(p,float),np.array(q,float); u=(q-p)/np.linalg.norm(q-p); n_=np.array([-u[1],u[0]])*w/2; return on([p-n_,q-n_,q+n_,p+n_],-.4,h)
    for p,q in (((494,-458),(461.5,-507)),((494,-458),(479,-440)),((502,-459),(502,-487)),((502,-459),(547,-461)),((494,-458),(502,-459))): Q.append(rib(p,q))
    PAD={-392.:([(555.2,-455.),(570.8,-446.),(570.9,-419.),(584.7,-412.6),(588.,-433.6),(599.5,-427.)],[(577.2,-418.6),(584.4,-415.2),(584.4,-429.8),(577.8,-433.)],[(571.3,-420.),(576.4,-418.),(576.9,-431.),(572.2,-433.4)]),
     -493.:([(383.,-530.2),(395.3,-526.),(396.5,-506.),(409.5,-501.),(411.8,-517.7),(423.5,-514.)],[(399.6,-505.),(408.4,-502.),(410.4,-513.5),(404.6,-515.6)],[(397.2,-507.4),(398.9,-506.),(403.6,-514.6),(398.9,-516.)])}
    # two top brackets: a sloping floor with a window between two gussets that rise to a plate with a square eye
    for (x_,ye,ze),(xa,ya),(xb,yb_),(pa,pb),(wx,wy) in zip(EYE,((384.7,-539.),(552.,-466.5)),((430.,-521.),(603.,-433.)),((389.,423.5),(560.,594.)),((405.5,-511.),(579.5,-424.))):
        zf=dz(x_)-.5; e=boxhole(x_,ze,11.5,13.5,2.8); zt_=ze+12.5
        pl=rnd(Polygon([(pa,zf-1),(pb,zf-1),(pb,ze+5),(pb-5,ze+10),(x_+5,zt_),(x_-8,zt_),(pa+3,ze+8),(pa,ze+2)]),1.5).union(sbox(pa,zf-1,pb,zf+6)); Q.append(plate(pl.difference(e),ye-1.4,ye+1.4)); Q.append(plate(e.buffer(2.4).difference(e),ye-3.4,ye+3.2))
        for a_,b_,c_,d_ in ((pa,x_-6.5,ze-1,ze+1),(x_+6.5,pb,ze-1,ze+1),(x_-1,x_+1,ze-15,ze-7)): Q.append(bxm(a_,b_,ye-2.8,ye+2.6,c_,d_))
        bx=lambda x,y,z0,z1,w=2.3,t=.8:bxm(x-w/2,x+w/2,y-t/2,y+t/2,z0,z1)
        for (fx,fy),px,zz in (((xa,ya),pa+1.15,ze+4),((xb,yb_),pb-1.15,ze+5)):
            Q.append(m3.Manifold.batch_hull([bx(fx,fy,zf-1.,zf+3.2),bx(px,ye,zf-1.,zz)])); Q.append(m3.Manifold.batch_hull([bx(px,ye,zf-1.,ze-3),bx(px,ye+11.,zf-1.,zf+.6)]))
        # floor of the bracket, folded where it steepens toward the plate
        ym=ye-17; t_=lambda y,fx,fy,px:fx+(px-fx)*(y-fy)/(ye-fy); lin=lambda y0,y1,z0,z1:m3.Manifold.batch_hull([bxm(t_(y,xa,ya,pa+1.15),t_(y,xb,yb_,pb-1.15),y-.2,y+.2,z-1.9,z) for y,z in ((y0,z0),(y1,z1))])
        yf=max(ya,yb_); fl_2=lin(yf,ym,zf+2.2,zf+5.4)+lin(ym,ye,zf+5.4,zf+11.5)+m3.Manifold.batch_hull([bx(xa,ya,zf+.3,zf+2.2),bxm(t_(yf,xa,ya,pa+1.15)-1,xb+1,yf-.2,yf+.2,zf+.3,zf+2.2)])
        # raised pad in front of the plate with an open notch, a small wedge and a hole in it, read off the photos
        PD,CT,HL=PAD[ye]; up_=lambda a,b:lin(yf,ym,zf+2.2+a,zf+5.4+a)+lin(ym,ye,zf+5.4+a,zf+11.5+a) if b else None; pd=polyz(PD+[(PD[-1][0]+14,PD[-1][1]+1),(PD[-1][0]+14,ye),(PD[0][0]-9,ye),(PD[0][0]-9,PD[0][1]-1)],560,720); Q.append((up_(1.6,1)+up_(2.8,1))^pd)
        Q.append(fl_2-polyz(HL,560,zf+9)); ca=np.array(CT); Q.append(m3.Manifold.batch_hull([bxm(a-.3,a+.3,b-.3,b+.3,zf+.2,zf+(6.6 if k_<2 else 3.4)) for k_,(a,b) in enumerate(CT)])); 
    # two tabs below
    t1=Polygon([(272,-560),(292,-556),(318,-530),(329,-506),(324,-490),(306,-498),(276,-524),(268,-535)]).difference(boxhole(290,-535,10.5,10.5)); Q.append(m3.Manifold.batch_boolean([polyz(np.asarray(t1.exterior.coords)[:-1],503.,505.6)-polyz(np.asarray(t1.interiors[0].coords)[:-1],500,520)],m3.OpType.Add)); Q.append(bxm(316,328,-519,-500,503,513)); 
    t2=Polygon([(600,-428),(641,-418),(637,-380),(629,-373),(613,-375),(606,-383)]); e2=np.asarray(boxhole(621,-389,11,12).exterior.coords)[:-1]
    Q.append((polyz(np.asarray(t2.exterior.coords)[:-1],507.,509.6)-polyz(e2,490,520))); Q.append(bxm(611,629,-436,-416,507,515))
    # catches for the screws of the turn signal unit, vent port, back wall ribs
    for a,b in SCREW: y=float(YW(a)); e=BOSS(a); Q.append(cyy((a,b),6.6,5.2,y+1.,y+7.5+e)-cyy((a,b),3.4,3.4,y+3.+e,y+20+e))
    for z_ in (533,549): Q.append(vol(sbox(627,z_,672,z_+1.8),lambda x,z:YW(x)+1.8,lambda x,z:YW(x)+6.4,3,1))
    n,xv,zv=VENT[2]; yv=float(YW(xv)); Q.append(cyy((xv,zv),4.6,4.2,yv+1,yv+12))
    for x_,y in CATCH.items(): Q.append(bxm(x_-15,x_+15,y-27,y+3,505.6,510.5)); Q.append(bxm(x_-15,x_+15,y-27,y+3,503.9,507)-bxm(x_-13,x_+13,y-25,y+1,503,505.6)); Q.append(bxm(x_-9.4,x_+9.4,y-23.4,y-8.6,503.9,507))
    k=add(*Q)-turnz([(0,-30),(25.,-30),(25.,30),(0,30)],(LEV[0],LEV[1],619.2))
    H=[dm[1],cyy(TB,19.2,19.2,yb+10,-300),cyy(TB,19.2,19.2,yb+10,-200),cyy((xv,zv),2.7,2.7,yv-9,yv+30)]+[cyy(q,1.7,1.7,-500,-200) for q in SCREW]+[bxm(595.,615.,-500,-418,567.,597.)]+[bxm(x_-7.4,x_+7.4,y-21.4,y-10.6,500,516) for x_,y in CATCH.items()]+[bxm(x_-5,x_+5,float(YRF(x_))-20.5,float(YRF(x_))-12.5,602,614) for x_ in (394.,576.)]
    k=k-add(*H)-prism(WT.buffer(.5),-900,-440) if 0 else k-add(*H); out('headlight_housing',k,.012)
if want('housing_rear'):
    t=2.3; IN=sq(O,t); out_=vol(O,lambda x,z:YRF(x)+3.6,yo,.8,.8); inn=vol(IN,-900.,lambda x,z:yo(x,z)-t,1.3,1.3); shell=out_-inn
    Q=[shell]
    lim=prism(O,-900,-150)
    for (x,z,r),y in zip(HOLE,(ZHB,-410.)): Q.append(vol(disc((x,z),r+2.4).difference(disc((x,z),r)).intersection(sbox(0,570,900,700)),lambda a,b:YRF(a)+5.,y+1.,1.5,1.5))
    for (x,z,r),y in zip(HOLE,(ZHB,-410.)): Q+=[((cyy((x,z),r+2.4,r+2.4,y-42.,y+9.)-cyy((x,z),r,r,y-49,y+20))-inn),(cyy((x,z),r+3.6,r+3.6,y+6.6,y+9.)-cyy((x,z),r,r,y-9,y+20))]
    # lower pivot: a long barrel; two arms on top that carry the adjusting wheels
    x,z,yb,ye=ADJ['lower']; Q.append((cyy((x,z),19.,17.6,-470,ye)^prism(SQ.buffer(0),-900,-150)))
    Q.append(cyy((454.,562.),14.2,13.2,-470,-430)); Q.append(turnp([(0,0),(3.4,0),(2.4,1.8),(0,1.8)],(454.,-430.2,562.),40))
    for n in ('inner','outer'):
        x,z,yb,ye=ADJ[n]; y0=float(YRF(x))+8; w=11.5
        Q.append(bxm(x-w,x+w,y0,ye-13,z-11,z+17.)); Q.append(bxm(x-w-1,x+w+1,ye-31,ye-13,z-12.5,z+18.6)); u_=8. if n=='outer' else 1.; Q.append(turnz([(0,0),(10.4,0),(10.4,11.5+u_),(9.4,13+u_),(0,13+u_)],(x,ye-22,z+15.)))
        Q+=[bxm(x-1,x+1,y0,ye-31,z+16,z+20.4)]
    x,z,yb,ye=ADJ['outer']; Q.append(polyz(np.asarray(unary_union([Point(x-24,ye-26).buffer(16,quad_segs=16),Polygon([(x-24,ye-42),(x+4,ye-33),(x+4,ye-14),(x-24,ye-10)])]).exterior.coords)[:-1],z+21.,z+24.)); Q.append(turnz([(0,0),(5,0),(5,6.),(0,6.)],(x-24,ye-26,z+22.8)))
    Q.append(bxm(x-28,x-10,y0,ye-24,z+4,z+21.6))
    # seat of the level
    Q.append(turnz([(0,0),(17,0),(17,1),(20.6,16),(20.6,19),(0,19)],(LEV[0],LEV[1],602.5)))
    # ribs along the joint and on the cones
    for a in range(0,360,18):
        u=math.radians(a)
        for c,r,y,d in ((HC,46.,-472.,13),(LC,51.5,-410.,15)): pass
    for x_ in (318,327,336,345): Q.append(bxm(x_,x_+1.7,float(YRF(x_))+6,float(YRF(x_))+24,588,602.6)^lim)
    for x_ in (366,379,392,517.6,532.8): Q.append(bxm(x_,x_+1.7,float(YRF(x_))+6,float(YRF(x_))+27,508.6,521)^prism(RP.buffer(1.5),-900,-150))
    for bxx,bz in ((412.,604.),(478.,556.),(566.,527.),(336.,533.)): y=float(yo(np.array([bxx]),np.array([bz]))[0]); Q.append(turnp([(0,-3),(6.4,-3),(6.4,2.2),(3.2,2.2),(3.2,1.),(0,1.)],(bxx,y,bz),48))
    # vent ports in their hoods
    for n,xv,zv in VENT[:2]:
        y=float(yo(np.array([xv]),np.array([zv]))[0]); s=-1 if n=='high' else 1; hd=Polygon([(xv-9,zv+9),(xv+9,zv+9),(xv+13,zv+1),(xv+13,zv-13),(xv-9,zv-17),(xv-13,zv-6)]) if n=='high' else Polygon([(xv-13,zv+7),(xv+2,zv+11),(xv+21,zv+2),(xv+21,zv-8),(xv-6,zv-9),(xv-13,zv-2)])
        hd=hd.intersection(O.buffer(6)); Q.append(prism(hd.difference(sq(hd,1.6)),y-7.,y+10.)-inn); Q.append(cyy((xv,zv),4.6,4.2,y-3,y+9.))
    k=add(*Q)
    # rooms and holes
    H=[]
    for x,z,r in HOLE: H.append(cyy((x,z),r,r,-560,-300))
    x,z,yb,ye=ADJ['lower']; H+=[cyy((x,z),14.6,14.6,ye-30,ye+5),cyy((x,z),4.2,4.2,-600,ye),cyy((x,z),12.5,12.5,-560,float(YRF(x))+11.)]
    for n in ('inner','outer'):
        x,z,yb,ye=ADJ[n]; H+=[bxm(x-9.3,x+9.3,yb-45,ye-33.5,z-8.8,z+10.8),cyy((x,z),4.4,4.4,-500,-300),bxm(x-9.6,x+9.6,ye-29,ye-15,z-10.4,z+12),turnz([(0,0),(4.2,0),(4.2,60),(0,60)],(x,ye-22,z-4))]
    H.append(turnz([(0,3.),(18.4,16.6),(18.4,30),(0,30)],(LEV[0],LEV[1],602.5)))
    for n,xv,zv in VENT[:2]: H.append(cyy((xv,zv),2.7,2.7,-600,-300))
    x,z,yb,ye=ADJ['outer']; H.append(turnz([(8.,-3.2),(18.2,-3.2),(18.2,5),(8.,5)],(x-24,ye-26,z+29.)))
    k=k-add(*H)
    # tongues that click into the front housing
    G=[]
    for x_,z_,s in ((394.,603.5,1),(576.,601.,1),(378.,520.4,-1),(526.,520.4,-1)): y=float(YRF(x_)) if s>0 else CATCH[x_]; G+=[bxm(x_-6,x_+6,y-20,float(YRF(x_))+8,z_-(0 if s>0 else 2.),z_+(2. if s>0 else 0)),bxm(x_-4,x_+4,y-19,y-14,z_-(0 if s>0 else 6.),z_+(3.6 if s>0 else 0))]
    out('headlight_housing_rear',k+add(*G),.012)
if want('seals'):
    for n,(x,z,r),y,hr,yh in (('high',HOLE[0],ZHB,22.2,18.7),('low',HOLE[1],-410.,26.2,5.7)):
        d=yh; R_=r+3.7 if n=='low' else r+2.5
        pr=[(R_,-4.4),(R_+2.6,-4.4),(R_+3.2,-3),(R_+3.2,6.4),(R_+1.6,8.6),(r-1,8.6),(r-2.4,5.6),(r-5,5.6),(r-6,8.),(hr+2.6,8.),(hr+2.,2.4),(hr+.6,-3.2-d),(hr-2.2,-3.2-d),(hr-2.2,-5.2-d),(hr+2,-5.2-d),(hr+4,1.),(hr+4.6,5.6),(r-7,5.6),(r-6.6,3.2),(r-1.6,3.2),(r-.6,1.2),(R_,.6)]
        out('headlight_seal_'+n,turnp(pr,(x,y+8.9,z),180),.004)
if want('rings'):
    for n,c,yv in (('high',HC,YHV),('low',LC,YLV)):
        k=turnp([(12.4,3.2),(15.,3.2),(15.,14.2),(26.9,14.2),(26.9,-1.),(29.2,-1.4),(29.2,17.),(12.4,17.)],(c[0],yv,c[1])); R=[]
        for a in range(0,360,60): R.append(bxm(-.8,.8,3.6,16.,14.,27.6).rotate([0,a+20,0]).translate([c[0],yv,c[1]]))
        for a in (20,140,260):
            x,z=c[0]+21*math.sin(math.radians(a)),c[1]+21*math.cos(math.radians(a)); R.append(cyy((x,z),4.6,4.6,yv+3.2,yv+16.5))
        k=k+add(*R); H=[]
        for a in (20,140,260):
            x,z=c[0]+21*math.sin(math.radians(a)),c[1]+21*math.cos(math.radians(a)); H+=[cyy((x,z),1.7,1.7,yv-5,yv+30),cyy((x,z),3.5,3.5,yv+6.4,yv+30)]
        for a in (80,200,320): H.append(bxm(-2.9,2.9,9.,20.,10.,15.2).rotate([0,a,0]).translate([c[0],yv,c[1]]))
        out(f'headlight_bulb_seat_{n}',k-add(*H),.006)
        for i,a in enumerate((20,140,260),1):
            x,z=c[0]+21*math.sin(math.radians(a)),c[1]+21*math.cos(math.radians(a)); y=yv+6.4
            k=turnp([(0,-7),(.6,-6.6),(1.05,-5.6),(1.05,-.1),(3.1,0),(3.2,1.6),(2.4,2.5),(0,2.7)],(x,y,z),40)-add(bxm(x-1.7,x+1.7,y+1.2,y+4,z-.4,z+.4),bxm(x-.4,x+.4,y+1.2,y+4,z-1.7,z+1.7)); out(f'headlight_seat_screw_{n}_{i}',k,.003)
    for i,(x,z) in enumerate(SCREW,1):
        y=float(YW(x))+3.2+BOSS(x); k=turnp([(0,-14),(.6,-13.4),(1.25,-12),(1.25,-.1),(3.1,0),(3.2,1.7),(2.4,2.7),(0,2.9)],(x,y,z),40)-add(bxm(x-1.7,x+1.7,y+1.3,y+4,z-.4,z+.4),bxm(x-.4,x+.4,y+1.3,y+4,z-1.7,z+1.7)); out(f'headlight_turn_screw_{i}',k,.003)
if want('adjusters'):
    for n in ('inner','outer','lower'):
        x,z,yb,ye=ADJ[n]
        # white socket in the reflector, ball on the end of the screw
        s=turnp([(0,-10.),(6.7,-10),(6.7,-1.6),(7.9,-1.),(7.9,6.),(7.2,7.),(0,7.)],(x,yb,z),72)-add(m3.Manifold.sphere(4.3,64).translate([x,yb,z]),cyy((x,z),3.7,4.5,yb+.5,yb+9),bxm(x-.8,x+.8,yb-1,yb+9,z-9,z+9),bxm(x-9,x+9,yb-1,yb+9,z-.8,z+.8)); out(f'headlight_ball_socket_{n}',s,.004)
        end=ye-13 if n!='lower' else ye-20; P=[(0,yb),(3,yb)]; y=yb+9
        pr=[(0,yb),(2.3,yb),(2.3,y)]
        while y<end-6: pr+=[(2.45,y),(3.1,y+.75)]; y+=1.5
        pr+=[(2.45,y),(2.45,end+12 if n!='lower' else end+17),(0,end+12 if n!='lower' else end+17)]
        out(f'headlight_adjusting_screw_{n}',turnp([(r,h-yb) for r,h in pr],(x,yb,z),48)+m3.Manifold.sphere(4.,64).translate([x,yb,z]),.004)
        if n=='lower':
            k=turnp([(5,-14),(14.2,-14),(14.2,-1),(16.4,-.6),(16.4,1.8),(14.6,3.),(5.,3.)],(x,ye,z),96)-turnp([(6.2,-1.5),(12.6,-1.5),(12.6,6),(6.2,6)],(x,ye,z),96)
            k=k+add(*[bxm(-1.5,1.5,-3,3.2,5.6,14.).rotate([0,a,0]).translate([x,ye,z]) for a in (0,120,240)]); k=k-cyy((x,z),2.7,2.7,-600,-300); out('headlight_pivot_cap',k,.005)
        else:
            y0=ye-12.; k=turnp([(9.6,0),(11.6,0),(12.2,.8),(12.2,20.6),(11.4,21.6),(9.6,21.6)],(x,y0,z),120)+turnp([(2.6,3),(5.4,3),(5.4,20),(2.6,20)],(x,y0,z),6)+add(*[bxm(-1.2,1.2,9.,19.,5.,10.).rotate([0,a,0]).translate([x,y0,z]) for a in (0,120,240)])+(turnp([(2.6,0),(10.2,0),(10.2,3.2),(2.6,3.2)],(x,y0,z),90))
            tt=add(*[bxm(-.5,.5,-1,23,11.6,13).rotate([0,a,0]).translate([x,y0,z]) for a in np.arange(0,360,9.)]); out(f'headlight_adjusting_wheel_{n}',k-tt-cyy((x,z),2.6,2.6,-500,-200),.004)
            # hexagon drive on top
            c=(x,ye-22,z+28.2+(8. if n=='outer' else 1.)); k=(turnz([(0,-20),(4.,-20),(4.,-.2),(8.8,0),(8.8,2.6),(8.,3.4),(0,3.4)],c,72)-turnz([(0,-6),(4.6,-6),(4.6,9),(0,9)],c,6)); out(f'headlight_adjusting_drive_{n}',k,.004)
    x,z,yb,ye=ADJ['outer']; c=(x-24,ye-26,z+29.); k=turnz([(5.2,-3.),(7.4,-3.),(7.4,.0),(17.4,0.),(17.4,3.2),(16.6,4.),(1.8,4.),(1.8,.2),(5.2,.2)],c,150)-add(*[bxm(-.72,.72,15.6,19,-2,3.1).rotate([0,0,a]).translate(list(c)) for a in np.arange(0,360,8.)])-add(*[(turnz([(5.4,2.4),(7.6,2.4),(7.6,9),(5.4,9)],(0,0,0),120)^polyz([(0,0),(9,-4.4),(12,0),(9,4.4)],0,9)).rotate([0,0,a]).translate(list(c)) for a in (30,150,270)]); out('headlight_side_scale',k,.004)
if want('level'):
    c=(LEV[0],LEV[1],619.2); k=turnz([(0,0),(18.,0),(18.,8.6),(16.6,9.6),(0,9.6)],c)-turnz([(0,-1),(15.6,-1),(15.6,7.6),(0,7.6)],c); E=[]
    for a in (35,155,275): E.append(polyz([(-6,17.2),(6,17.2),(4,23.5),(-4,23.5)],2.6,5.4).rotate([0,0,a]).translate(list(c)))
    k=k+add(*E); H=turnz([(0,1.8),(15.6,1.8),(15.6,7.6),(0,7.6)],c); out('headlight_level_cover',m3.Manifold.batch_boolean([k-H],m3.OpType.Add) if 0 else k,.005)
    b=turnz([(0,0),(15.2,0),(15.2,1.),(0,1.)],(c[0],c[1],c[2]+.1)); b=b+add(*[bxm(-7+3.5*i-.2,-7+3.5*i+.2,-11,-6.4,1,1.5).translate([c[0],c[1],c[2]+.1]) for i in range(5)])+bxm(-11,-9.4,-3.4,3.4,1,3.6).translate([c[0],c[1],c[2]+.1])+bxm(9.4,11,-3.4,3.4,1,3.6).translate([c[0],c[1],c[2]+.1]); out('headlight_level_scale',b,.003)
    v=m3.Manifold.cylinder(18.4,2.1,2.1,48).rotate([0,90,0]).translate([c[0]-9.2,c[1],c[2]+3.6]); bb=m3.Manifold.cylinder(5.,1.2,1.2,32).rotate([0,90,0]).translate([c[0]-2.5,c[1],c[2]+6.0]); out('headlight_level_vial',v-bb,.003,multi=False) if 0 else out('headlight_level_vial',v,.003)
if want('clips'):
    D=lambda x,z:float(F(x,z)+DEPTH(x,z))
    # the clips on top are springs bent in an arch: a lip that grips the cover, over the seal, and a tail in a slot of the housing
    arc=np.asarray(LineString([(-6.4,1.7),(-5.3,1.15),(-4.,1.7),(-2,2.55),(1,3.15),(4.5,3.25),(8,2.6),(10.4,1.4),(11.2,-.4),(11.2,-1.9)]).buffer(.35,quad_segs=6,cap_style='flat').exterior.coords)[:-1]
    for i,(x_,tp) in enumerate(CLIP,1):
        q=L0.intersection(LineString([(x_,560),(x_,700 if tp else 400)])).bounds; z=q[3] if tp else q[1]; k=1 if tp else -1; y=D(x_,z-3*k); y0,y1=y-9.,y+5.4; g=2.9
        pr=[(y0,z+k*g),(y1,z+k*g),(y1,z-k*2.2),(y1+.7,z-k*2.2),(y1+.7,z+k*(g+.7)),(y0-1.4,z+k*(g+.7)),(y0-1.8,z+k*(g+1.6)),(y0-2.4,z+k*(g+1.3)),(y0-1.8,z+k*g)]
        if tp: pr=[(y+a,z+b) for a,b in arc]
        gx=(D(x_+4,z-3*k)-D(x_-4,z-3*k))/8; dz_=float(ZS(x_))-z if tp else 0.; m=gus(-7,7,pr).translate([0,-y,0]).rotate([0,0,math.degrees(math.atan(gx))]).translate([x_,y,dz_]); out(f'headlight_clip_{i}',m,.002)
    # one on the sloping inner side, one on the outer side
    for i,(x_,z_) in enumerate(((295.5,538.),(712.,574.)),6):
        t=L0.exterior.project(Point(x_,z_)); p=np.array(L0.exterior.interpolate(t).coords[0]); p2=np.array(L0.exterior.interpolate(t+.5).coords[0]); u=(p2-p)/np.linalg.norm(p2-p); n_=np.array([-u[1],u[0]]); n_=-n_ if L0.contains(Point(*(p+n_))) else n_; y=D(*(p-3*n_)); g=2.9
        pr=[(y-9,g),(y+5.4,g),(y+5.4,-2.2),(y+6.1,-2.2),(y+6.1,g+.7),(y-10.4,g+.7),(y-10.8,g+1.6),(y-11.4,g+1.3),(y-10.8,g)]
        if i==6: y=D(*p)-1.; pr=[(y+a,b) for a,b in arc]
        m=gus(-6,6,pr).translate([0,-y,0]); a_=math.degrees(math.atan2(n_[0],n_[1])); sl=(D(*(p-3*n_+4*u))-D(*(p-3*n_-4*u)))/8; m=m.rotate([0,0,0]); A=np.zeros((3,4)); s_=1 if np.cross(np.r_[u[0],0,u[1]],[0,1,0])@np.r_[n_[0],0,n_[1]]>0 else -1; U=np.array([u[0]*s_,sl*s_,u[1]*s_]); A[:,0]=U; A[:,1]=[0,1,0]; A[:,2]=[n_[0],0,n_[1]]; sh=[float(v[0]) for v in push(np.array([p[0]]),np.array([p[1]]),np.array([float(RO(p[0]))]))]; A[:,3]=[p[0]+sh[0],y,p[1]+sh[1]]; m=m.transform(A); out(f'headlight_clip_{i}',m,.002)
if want('vents'):
    # small rubber elbows: two soft tubes joined by a web
    for n,xv,zv in VENT:
        src={'high':'headlight_housing_rear','low':'headlight_housing_rear','turn':'headlight_housing'}[n]; y={'turn':float(YW(xv))+4.5}.get(n)
        if y is None: y=float(yo(np.array([xv]),np.array([zv]))[0])+.6
        dx,dz={'high':(4.5,-13.),'low':(14.,-5.),'turn':(2.,-14.)}[n]; k=(cyy((xv,zv),6.4,6.,y,y+11)+m3.Manifold.sphere(6.,48).translate([xv,y+10.6,zv]))+(cyy((xv+dx,zv+dz),6.,6.4,y+2,y+11)+m3.Manifold.sphere(6.,48).translate([xv+dx,y+10.6,zv+dz])); web=m3.Manifold.batch_hull([m3.Manifold.sphere(5.,40).translate([xv,y+11,zv]),m3.Manifold.sphere(5.,40).translate([xv+dx,y+11,zv+dz])]); k=k+web
        k=k-add(cyy((xv,zv),4.5,4.4,y-2,y+9.6),cyy((xv+dx,zv+dz),3.8,3.8,y-2,y+9.6)); out(f'headlight_vent_{n}',k,.004)
if want('label'):
    L=[]; a_=math.degrees(math.atan2(26.6,51.3)); c_,s_=math.cos(math.radians(a_)),math.sin(math.radians(a_))
    for t in np.arange(0,57.6,1.92): x=430.+t*c_; y=-493.7+t*s_; L.append(m3.Manifold.cube([1.94,19.,.5]).rotate([0,0,a_]).translate([x,y,max(float(ZS(x-9)),float(ZS(x+1)))+.95]))
    out('headlight_label',add(*L),.001)
if want('cover_seal'):
    D=lambda x,z:F(x,z)+DEPTH(x,z); top=Polygon([(379,585),(379,700),(740,700),(740,585)])
    k=slope(vol(L0.buffer(1.5,quad_segs=8).difference(L0.buffer(.38)).intersection(top),lambda x,z:D(x,z)-2.2,lambda x,z:D(x,z)+1.5,1.5,1.)+vol(L0.buffer(.6).difference(sq(L0,2.2)).intersection(top),lambda x,z:D(x,z)+.05,lambda x,z:D(x,z)+1.5,1.5,1.)); out('headlight_cover_seal',k,.004)
if want('mount_screws'):
    for i,(x_,ye,ze) in enumerate(EYE,1):
        k=cyy((x_,ze),9.4,9.4,ye-5.4,ye-3.5,90)+turnp([(0,-11.6),(4.,-11.6),(4.6,-11.),(4.6,-5.6),(7.4,-5.4),(7.4,-5.2),(0,-5.2)],(x_,ye,ze),72)+cyy((x_,ze),3.,3.,ye-6,ye+13,60)-turnp([(0,-13),(2.6,-13),(2.6,-8.),(0,-8.)],(x_,ye,ze),6); out(f'headlight_mount_screw_{i}',k,.003)
