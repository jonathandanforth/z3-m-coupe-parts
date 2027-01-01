"""Draft 4.2, inside of the engine: crankshaft, rods, pistons, valve gear, timing chains, oil pump. Written in the engine's
own frame: x = q (across, + intake side), y = h (up along the bores), z = u (forward along the crankshaft).
Published S52B32 sizes: bore 86.4, stroke 89.6, valves 33 and 30.5 mm; bores 91 mm apart. The rest follows from the block and head
of this model and the usual proportions, so it is marked approximate. The engine stands with cylinder 1 at firing top dead center."""
from p3_zc import *
COIL=CYL;A5='Engine, inside';SI='published S52 sizes (bore 86.4, stroke 89.6, valves 33 and 30.5 mm); shape from BMW parts drawings, other sizes fitted to the block and head of this model'
_L=cq.Location(bpl(0));St='#b4b8bb';Dk='#5d6165';Al='#c3c5c4'
def EN(*w):
    v=[q.moved(_L) for x in w for q in x.vals()];return cq.Workplane(obj=v[0]) if len(v)==1 else compound([cq.Workplane(obj=q) for q in v])
def zc(x,y,z0,z1,r,r0=0):
    w=cq.Workplane('XY').workplane(offset=z0).center(x,y).circle(r)
    if r0:w=w.circle(r0)
    return w.extrude(z1-z0)
def poly(p,z0,z1,r=0):return cq.Workplane('XY').workplane(offset=z0).polyline(rnd(p,r) if r else p).close().extrude(z1-z0)
RT,RD=44.8,135.                                  # crank throw, rod length
FO=[1,5,3,6,2,4];PH=[-120*FO.index(i+1)%720 for i in range(6)]       # crank angle since each cylinder's own firing point
PH=[(720-120*FO.index(i+1))%720 for i in range(6)]
TH=[math.radians(90-p) for p in PH]              # direction of each throw
CK_=[(RT*math.cos(t),RT*math.sin(t)) for t in TH]
PZ=[RT*math.cos(math.radians(p))+math.sqrt(RD**2-(RT*math.sin(math.radians(p)))**2) for p in PH]      # height of the piston pins
MR,CRr=30.,22.5                                  # main and rod journals
def part_(n,t,c,m,k='approximate',note='',bmw='',src=SI,**q):return part(n,t,A5,c,m,k,src,note=note,bmw=bmw,**q)
@part_('crankshaft','Crankshaft',St,'forged steel',note='Longer than the P1S bed. Counterweights drawn to clear the pistons.',bmw='11211404555' if 0 else '')
def _():
    o=[]
    for i,m in enumerate(MAINS):o.append(zc(0,0,m-12.2,m+12.2 if i else UF-.6,MR))
    for i,u in enumerate(COIL):
        x,y=CK_[i];o.append(zc(x,y,u-12.2,u+12.2,CRr))
        for a,b in((MAINS[i]-12,u+12),(u-12,MAINS[i+1]+12)):
            z0,z1=min(a,b),max(a,b)
            if z1-z0<6:continue
            t=TH[i];c,s=math.cos(t),math.sin(t);R=lambda p:[(c*v+s*w,s*v-c*w) for v,w in p]
            web=[(RT+27*math.cos(k),27*math.sin(k)) for k in np.linspace(-1.35,1.35,13)]+[(8,38)]+[(-62*math.cos(k),62*math.sin(k)) for k in np.linspace(1.02,-1.02,17)]+[(8,-38)]
            w=poly(R(web),z0+(12. if i==5 and b==MAINS[6]+12 else 1.2),z1-1.2);rim=zc(0,0,z0,z1,MR+4) if 0 else None;o+=[w,zc(0,0,z0-.2,z1+.2,MR+2.6),zc(x,y,z0+(12. if i==5 and b==MAINS[6]+12 else -.2),z1+.2,CRr+3)]
    o+=[zc(0,0,UR-18.,MAINS[-1]-12,45.),zc(0,0,MAINS[0]+6,UF-.2,25),zc(0,0,UF-.4,252.2,21.),zc(0,0,252.,279.7,18.5)]
    w=o[0]
    w=fuse(w,*o[1:]);ct=[zc(0,0,UR-19,UR-5.9,16.05),zc(0,0,UR-19,UR+6,11),zc(35*math.cos(.4),35*math.sin(.4),UR-19,UR-8,4.05)]+[zc(35*math.cos(k),35*math.sin(k),UR-19,UR+11,5.95) for k in np.arange(8)*math.pi/4]+[zc(48*math.cos(TH[5]+s),48*math.sin(TH[5]+s),MAINS[6]+21,MAINS[6]+33.5,3.05) for s in(math.pi-.75,math.pi,math.pi+.75)]
    for i,u in enumerate(COIL):x,y=CK_[i];ct+=[zc(x,y,u-1.8,u+1.8,CRr+1,CRr-.6)] if 0 else [cq.Workplane(cq.Plane(origin=(0,0,u),xDir=(0,0,1),normal=(math.cos(TH[i]),math.sin(TH[i]),0))).circle(2.6).extrude(90)]
    ct.append(zc(0,0,236,281,8.1));return EN(big(cut(w,*ct)))
def half(z0,z1,r1,r0,s,g=.12):return cut(zc(0,0,z0,z1,r1,r0),cq.Workplane('XY').box(4*r1,2*r1,3*(z1-z0)+9).translate((0,-s*(r1-g),(z0+z1)/2)))
@part_('main-bearing-shells','Main bearing shells',Al,'steel with bearing metal',note='14 half shells in one file; the upper halves have the oil groove.')
def _():
    o=[]
    for m in MAINS:
        a=half(m-10.6,m+10.6,32.45,30.05,1);a=cut(a,zc(0,0,m-2,m+2,31.3),cq.Workplane('XZ',origin=(0,0,m)).circle(2.6).extrude(-40));o+=[a,half(m-10.6,m+10.6,32.45,30.05,-1)]
    return EN(*o)
@part_('crank-thrust-washers','Thrust washers of the crankshaft',Al,'steel with bearing metal',note='Four half rings in one file, at the sixth main bearing.')
def _():
    m=MAINS[5];o=[]
    return EN(*[half(*z,40,33.,s) for z in((m-13.1,m-11.05),) for s in(1,)],*[half(m+11.05,m+12.0,40,33.4,s) for s in(1,)]) if 0 else EN(half(m-12.0,m-11.05,40,33.2,1),half(m-12.0,m-11.05,40,33.2,-1),half(m+11.05,m+12.0,40,33.2,1),half(m+11.05,m+12.0,40,33.2,-1))
def capm(m,i):
    w=poly([(-51,-.1),(51,-.1),(51,-26),(40,-34),(26,-46),(12,-50),(-12,-50),(-26,-46),(-40,-34),(-51,-26)],m-10.8,m+10.8,3) if 0 else poly([(-51,-.15),(51,-.15),(51,-27),(40,-31),(24,-47),(-24,-47),(-40,-31),(-51,-27)],m-10.8,m+10.8)
    w=cut(w,zc(0,0,m-12,m+12,32.5));rb=poly([(-10,-46),(10,-46),(8,-52),(-8,-52)],m-4,m+4);w=fuse(w,rb);n=poly([(-6,-47.5),(-6+2.4*0+12*.5*0,-47.5),(0,-47.5)],m,m+1) if 0 else None
    return cut(w,*[cq.Workplane('XZ',origin=(q,0,m)).circle(5.6).extrude(80) for q in(-42,42)],*[cq.Workplane('XZ',origin=(q,-27.2,m)).circle(10.6).extrude(40) for q in(-42,42)])
@part_('main-bearing-caps','Main bearing caps',Fe,'cast iron',note='Seven pieces in one file.')
def _():return EN(*[capm(m,i) for i,m in enumerate(MAINS)])
def lbolt(p,d,L,r,af,h,wr=0,wt=0,sock=False):
    """bolt: head sits on p, shank runs along d; optional washer"""
    p=np.array(p,float);d=unit(d);b=fuse(cyl(p-d*(wt+h),d,h,af*.56),cyl(p-d*wt-d*.4,d,L+wt+.4,r));b=cut(b,cq.Workplane(cq.Plane(origin=tuple(p-d*(wt+h+1)),normal=tuple(d))).polygon(6,af*.72).extrude(h*.7+1)) if sock else fuse(cq.Workplane(cq.Plane(origin=tuple(p-d*(wt+h)),normal=tuple(d))).polygon(6,af*1.155).extrude(h-1.6),cyl(p-d*(wt+1.6),d,1.6,af*.68),cyl(p-d*wt-d*.4,d,L+wt+.4,r))
    return fuse(b,cut(cyl(p-d*wt,d,wt-.05,wr),cyl(p-d*(wt+1),d,wt+3,r))) if wt else b
@part_('main-bearing-bolts','Main bearing bolts',Zn,'steel',note='14 pieces in one file, M10 or M11.')
def _():return EN(*[lbolt((q,-27.3,m),(0,1,0),62,4.9,14,9) for m in MAINS for q in(-42,42)])
# ---- rods and pistons, written upright at the origin (big end) and turned into place
def rod_():
    """rod body with its axis along +y from the big end; z along the crank"""
    w=fuse(poly([(-39,0),(39,0),(38,9),(30,22),(20,30),(12.5,44),(9.5,70),(9.5,104),(14,118),(-14,118),(-9.5,104),(-9.5,70),(-12.5,44),(-20,30),(-30,22),(-38,9)],-9,9),zc(0,RD,-10.8,10.8,17.6),zc(0,0,-11.3,11.3,31).intersect(cq.Workplane('XY').box(200,60,60).translate((0,30,0))),poly([(-39,0),(39,0),(39,10),(33,18),(-33,18),(-39,10)],-10.6,10.6))
    pk=poly([(-6.4,46),(6.4,46),(5.6,72),(5.6,103),(8.4,114),(-8.4,114),(-5.6,103),(-5.6,72)],0,20,2);w=cut(w,pk.translate((0,0,4)),pk.translate((0,0,-24)),zc(0,0,-20,20,24.1),zc(0,RD,-20,20,13.05),*[cq.Workplane('XZ',origin=(q,-1,0)).circle(4.6).extrude(-32) for q in(-30.5,30.5)],cq.Workplane('XZ',origin=(0,RD+8,0)).circle(1.6).extrude(-20))
    return big(w)
def rcap_():
    w=fuse(poly([(-39,-.1),(39,-.1),(39,-12),(33,-20),(16,-33),(-16,-33),(-33,-20),(-39,-12)],-10.6,10.6),poly([(-13,-32),(13,-32),(10,-36.4),(-10,-36.4)],-7,7));return big(cut(w,zc(0,0,-20,20,24.1),*[cq.Workplane('XZ',origin=(q,1,0)).circle(4.7).extrude(60) for q in(-30.5,30.5)],*[cq.Workplane('XZ',origin=(q,-17.5,0)).circle(9.2).extrude(40) for q in(-30.5,30.5)]))
def inplace(w,i):
    """from the rod's own frame to cylinder i"""
    x,y=CK_[i];a=math.degrees(math.atan2(-x,PZ[i]-y))*-1;return w.rotate((0,0,0),(0,0,1),-a if 0 else math.degrees(math.atan2(x-0,PZ[i]-y))).translate((x,y,COIL[i]))
@part_('connecting-rods','Connecting rods',Dk,'forged steel',note='Six pieces in one file. 135 mm between the eyes.')
def _():r=rod_();return EN(*[inplace(r,i) for i in range(6)])
@part_('connecting-rod-caps','Caps of the connecting rods',Dk,'forged steel',note='Six pieces in one file.')
def _():r=rcap_();return EN(*[inplace(r,i) for i in range(6)])
@part_('connecting-rod-bolts','Bolts of the connecting rods',Zn,'steel',note='Twelve pieces in one file, M9.')
def _():b=[lbolt((q,-17.55,0),(0,1,0),44,4.4,12,7.5) for q in(-30.5,30.5)];return EN(*[inplace(x,i) for i in range(6) for x in b])
@part_('rod-bearing-shells','Bearing shells of the connecting rods',Al,'steel with bearing metal',note='Twelve half shells in one file.')
def _():b=[half(-10.4,10.4,24.05,22.55,s) for s in(1,-1)];return EN(*[inplace(x,i) for i in range(6) for x in b])
CHt=211.4-RT-RD                                  # pin to crown edge
def piston_():
    """piston with the pin at the origin; crown with valve pockets"""
    R=43.05;top=CHt-.6;w=cq.Workplane('XY').polyline([(0,-24.5),(R,-24.5),(R,top-19.4),(R-3.6,top-19.4),(R-3.6,top-17.4),(R-.15,top-17.4),(R-.15,top-13.8),(R-3.8,top-13.8),(R-3.8,top-12.3),(R-.2,top-12.3),(R-.2,top-8.2),(R-3.8,top-8.2),(R-3.8,top-6.7),(R-.3,top-6.7),(R-.3,top),(30,top),(24,top+3.6),(0,top+4.2)]).close().revolve(360,(0,0,0),(0,1,0))
    ins=cq.Workplane('XY').polyline([(0,-30),(38.6,-30),(38.6,top-20),(32,top-10),(20,top-6.4),(0,top-6)]).close().revolve(360,(0,0,0),(0,1,0));boss=[cq.Workplane('XY').box(30,31,18).translate((0,1.4,s*23.4)) for s in(1,-1)];web=[cq.Workplane('XY').box(4.6,34,34).translate((x,4,s*29.4)) for s in(1,-1) for x in(-12,12)]
    ins=cut(ins,*[b for b in boss],*web);w=cut(w,ins)
    w=w.intersect(cq.Workplane('XZ',origin=(0,-60,0)).circle(43.05).extrude(-160))
    side=[cq.Workplane('XY').box(120,30,14).translate((0,-15-2,s*46)) for s in(1,-1)]                # skirt cut away at the pin ends
    vp=[]
    for sd,rv in((1,17.9),(-1,16.6)):
        for du in(-18,18):
            c=np.array((sd*VQ,VH-(RT+RD),du));d=np.array((sd*math.sin(VT),math.cos(VT),0));vp.append(cyl(c-d*2.4,d,20,rv))
    return big(cut(w,*side,zc(0,0,-60,60,11.02),*vp,*[zc(0,-90.2,z0,z1,73.4) for z0,z1 in((-60,-26),(26,60))]))   # skirt cut out over the counterweights
@part_('pistons','Pistons',Al,'cast aluminum',note='Six pieces in one file, 86.4 mm.')
def _():p=piston_();return EN(*[p.translate((0,PZ[i],COIL[i])) for i in range(6)])
@part_('piston-pins','Piston pins with their clips',St,'steel',note='18 pieces in one file: six pins and twelve round-wire clips.')
def _():
    p=[zc(0,0,-31,31,11,6.2)]+[cut(zc(0,0,s*32-.7,s*32+.7,11.4,9.9),cq.Workplane('XY').box(6,12,4).translate((0,-10,s*32))) for s in(1,-1)];return EN(*[x.translate((0,PZ[i],COIL[i])) for i in range(6) for x in p])
@part_('piston-rings','Piston rings',Dk,'steel',note='18 pieces in one file: two compression rings and one oil ring for each piston, gaps turned apart.')
def _():
    top=CHt-.6;o=[]
    for i in range(6):
        for j,(a,b,r0) in enumerate(((top-8.15,top-6.75,39.7),(top-13.75,top-12.35,39.7),(top-19.35,top-17.45,40.))):
            r=cq.Workplane('XZ').workplane(offset=-a).circle(43.18).circle(r0).extrude(-(b-a)) if 0 else cq.Workplane('XZ',origin=(0,a,0)).circle(43.18).circle(r0).extrude(-(b-a));k=math.radians(60+120*j);r=cut(r,cq.Workplane('XY').box(8,6,1.) .translate((41,(a+b)/2,0)).rotate((0,0,0),(0,1,0),math.degrees(k)));o.append(r.translate((0,PZ[i],COIL[i])))
    return EN(*o)
@part_('oil-spray-nozzles','Oil spray nozzles under the pistons',Zn,'steel',note='Six pieces in one file.',bmw='11421748199')
def _():
    o=[]
    for u in COIL:
        m=min(MAINS,key=lambda q:abs(q-(u-45.5)));a=(-54.,56.,u-24);o.append(fuse(cyl((-62,58,u-24),(1,-.25,0),9,4.4),tube([(-55,56.6,u-24),(-49.5,58.8,u-23.4),(-45,61.7,u-20),(-41.5,64.4,u-16)],1.5)))   # clear of webs and rods
    return EN(*o)
if __name__=='__main__':print('PH',PH,'PZ',np.round(PZ,1),'CH',CHt)
