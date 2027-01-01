"""right engine mount arm, BMW 11811138249. Flange, cup and sizes from two photos of a used one (older number 1136540), top side after BMW's drawing. Frame: f forward, o car left, z up; origin: rear low bolt on the block face"""
from armL2 import *
OFFR=np.array([10.,-95.,20.]); WR,HR=78.,60.
MT=foz(np.array([21.3,-228.4,118.])-OFFR)[0]; MF,MO,MZ=MT; KO=MO/-169.8; DZ=MZ-23.8; FO=MF-11.1
def so(p,i=1): return [tuple(v*(KO if k==i else 1)+(FO*min(1,max(0,-q[1]/170)) if (i==1 and k==0) else 0) for k,v in enumerate(q)) for q in p]   # lengths across the car fitted to the block
RH=P  # engine axes -> frame
def cs(pts):
    p=np.array(pts,float)[:,:2];a=np.sum(p[:,0]*np.roll(p[:,1],-1)-p[:,1]*np.roll(p[:,0],-1));return M.CrossSection([p if a>0 else p[::-1]])
def side(pts,f0=-60,f1=150):   # profile (o,z) across the width
    return cs(pts).extrude(f1-f0).transform(np.array([[0,0,1,f0],[1,0,0,0],[0,1,0,0]],float))
def polyz(z,pts,h): return cs(pts).extrude(h).translate([0,0,z])
def crv(pts,n=60):
    from scipy.interpolate import PchipInterpolator as PI
    p=np.array(pts,float);t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];s=np.linspace(0,t[-1],n);return np.c_[PI(t,p[:,0])(s),PI(t,p[:,1])(s)].tolist()
TOPR=crv(so([(-34,61.5),(-48,61.8),(-60,60.2),(-71,54.5),(-85,46.5),(-102,42),(-118,41),(-131,42.8),(-140,48),(-146,56),(-149,MZ+45)],0))
BOT=crv(so([(-154,MZ-.5),(-120,13.3),(-80,8.8),(-45,5.6),(-20,4),(-4,3.2)],0),30)
FR=crv(so([(66,-196),(66,-140),(65,-119),(64.5,-88),(66.5,-71),(71,-62),(76,-54),(79,-42),(82,-30),(86,-18),(88,-6),(88.5,20)]))
RE=crv(so([(31,-196),(31,-136),(31,-112),(31,-84),(29,-70),(22,-55),(13,-46),(2,-40),(-7,-34),(-9,-20),(-9,20)]))
def plan(d=0,z0=-60,z1=120):
    f=off(FR,d,1);r=off(RE,d,-1); return polyz(z0,[tuple(p) for p in f]+[tuple(p) for p in r[::-1]],z1-z0)
def belowtop(d=0): return side([(40,61.5-d),(-34,61.5-d)]+[(o,z-d) for o,z in TOPR]+[(-149,-90),(40,-90)])
def abovebot(d=0): return side([(40,3.2+d)]+[(-154,200),(40,200)][1:][::-1][:0]+[(40,200),(-230,200),(-230,MZ+d)]+[(o,z+d) for o,z in BOT]) 
def qslab(q0,q1,pts): return tm(slab0(pts,q0,q1))
def rr(u0,h0,u1,h1,r,n=6):
    o=[]
    for cx,cy_,a in((u1-r,h1-r,0),(u0+r,h1-r,90),(u0+r,h0+r,180),(u1-r,h0+r,270)):
        for k in range(n+1): t=np.radians(a+90*k/n);o.append((cx+r*np.cos(t),cy_+r*np.sin(t)))
    return o
def rz(f0,o0,f1,o1,r,z0,z1): return (polyz(z0,rr(f0,o0,f1,o1,r),z1-z0))
def rough():
    half_=tm(slab0([(-300,-300),(400,-300),(400,300),(-300,300)],-400,0))
    beam=plan(0)^belowtop(0)^abovebot(0)^half_
    fl=qslab(-10.5,0,rr(-11,-10.5,WR+11,HR+11,10.5))
    # end block with the cup
    zt=MZ+33.
    blk=rz(MF-16.5,MO-19,66.5+FO,MO+20,15,MZ,zt)
    neck=(polyz(MZ,so([(20,-159.8),(66,-159.8),(66,-140),(31,-140),(31,-141.8),(24,-148.8)]),26))^plan(0)+(polyz(MZ,so([(32,-165),(32,-117),(31,-125),(30.2,-132),(27.5,-139),(22.5,-144.8),(15,-148.6),(8,-150.2),(8,-165)]),zt-MZ-2))
    lip=side(so([(-144,41),(-149.8,41),(-153.4,MZ+45.5),(-148.6,MZ+45.5),(-145.4,56)],0),32+FO,65.5+FO)
    lipf=side(so([(-148,36),(-158,36),(-158,zt-1),(-152,zt+4),(-148,zt+4)],0),32+FO,65.5+FO)
    b=beam+fl+blk+neck+lip+lipf
    # hollow toward the block
    inn=(plan(5.2)^belowtop(6.2)^abovebot(5.4)^side(so([(60,-90),(60,200),(-88,200),(-96,-90)],0)))-qslab(-60,20,[(-60,-60),(200,-60),(200,9.5),(-60,9.5)])-qslab(-9.5,20,[(-60,HR-4),(200,HR-4),(200,200),(-60,200)])-qslab(-9.5,20,[(-60,-60),(6,-60),(6,200),(-60,200)])-qslab(-9.5,20,[(WR-6,-60),(200,-60),(200,200),(WR-6,200)])
    b=b-(inn-tm(cy(P(WR,20,HR),-Qd,80,14.8)))
    # channel on the underside, open downwards, running out toward the block
    ch=side(so([(-99,-60),(-99,8),(-112,23),(-125,33),(-136,35.5),(-144,36),(-155,36),(-155,-60)],0),37.3+FO,61+FO)
    b=b-ch
    # pockets in the end block
    b=b-rz(MF-11.5,MO-14,39.5+FO,MO+15,10.5,MZ+6.2,zt+30)
    tri=lambda d,z0,z1:(polyz(z0,[(f+FO,MO+o) for f,o in((61.8,-6.2),(60.5,-10.7),(57,-13.8),(52,-14.4),(44.6,-14.4),(57.5,17.3),(61.8,17.3))],z1-z0))
    b=b-tri(0,zt-14,zt+30)
    b=b-rz(40+FO,MO-13,61+FO,MO+8,5,-60,MZ+9)+tm(cy((62+FO,MO+12,MZ-1.2),(0,0,1),6,5.2))
    b=b-tm(cq.Workplane('XY').box(40,60,20,centered=False).val().translate(V(38.5+FO,MO-42,MZ-20+2.6)))+tm(cy((62+FO,MO+12,MZ-.2),(0,0,1),6,5.2))
    # bosses for the bolts, on the outer side and inside
    for u in(0,WR):
        for h in(0,HR): b=b+tm(cy(P(u,-12.,h),Qd,12,10.,9.6))
    # access for the bolt heads through the flanks
    for u,h in((0,0),(WR,0),(0,HR),(WR,HR)): b=b-tm(cy(P(u,-12.,h),-Qd,60,10.4))
    # small rib on the outer face over the lower edge (photo from below)
    b=b+tm(cy(P(WR*.66,-14,3),-Hd,9,4.2,3.4))^side([(-300,-200),(300,-200),(300,200),(-300,200)])
    # tab on the front side
    zt1=33.5;T0=(80.5+FO*.66,-112.8*KO)
    tb=rz(60,T0[1]-9.2,T0[0]+8.5,T0[1]+9.3,2.5,zt1-8.5,zt1)+tm(cy((*T0,zt1-9.5),(0,0,1),5,7.4))-(polyz(-90,[(20,-130),(62.5+FO*.66,-130),(62.5+FO*.66,-95),(20,-95)],200))
    return b+tb
def tools():
    H=[cy(P(u,-60,h),Qd,90,4.6) for u in(0,WR) for h in(0,HR)]
    H+=[cq.Workplane('XY').workplane(offset=MZ-20).center(MF,MO).slot2D(14,10.6,90).extrude(30).val(),cy((80.5+FO*.66,-112.8*KO,0),(0,0,1),60,3.4)]
    H+=[cy((f+FO*.3,o*KO,z),(0,.0,1),30,4.6) for f,o,z in((27,-53,59.3),(54,-53,59.3),(55.5,-101,39.9))]
    fl=slab0([(-300,-300),(400,-300),(400,300),(-300,300)],0,60);se=cq.Workplane('XY').workplane(offset=MZ-40).center(MF+11,MO).rect(62,60).extrude(41.2).val()
    sp=[cy(P(u,-12.,h),-Qd,45,9.3) for u in(0,WR) for h in(0,HR)]
    cf=cy((MF,MO,MZ+6.2),(0,0,1),20,10.2)
    return H,[fl,se,cf]+sp
def pins(): return [fuse(cy((f,o,z-5),(0,0,1),4.4+5,r),cy((f,o,z+4.4),(0,0,1),.6,r,r-.6)) for f,o,z,r in((MF+2,MO+23.5,MZ+33,0.,),) if r>0]
def armR(rin=2.4,rout=1.1,h=.7):
    b=rough();d=sorted(b.decompose(),key=lambda q:-q.volume());print('rough',[round(q.volume()) for q in d][:4]);t=cast(unman(d[0]),rin,rout,h);k=man(t);H,F=tools();k=k-U_(*H)-U_(*F);d=sorted(k.decompose(),key=lambda q:-q.volume());print('pieces',[round(q.volume()) for q in d][:5]);return unman(d[0])
def tocarR(t):
    v=CARV(uqh(t.vertices)+OFFR);t=trimesh.Trimesh(v,t.faces,process=False)
    if t.volume<0:t.invert()
    return t
if __name__=='__main__':
    import time;t0=time.time();print('mount at',MT.round(1))
    if len(sys.argv)>1 and sys.argv[1]=='rough': t=unman(rough());t.export('work/aR_rough.stl');print(t.is_watertight,t.bounds.round(0).tolist(),time.time()-t0);sys.exit()
    t=armR(h=float(sys.argv[1]) if len(sys.argv)>1 else 1.);print(t.is_watertight,len(t.faces),round(t.volume),round(time.time()-t0))
    t.export('work/aR_raw.stl');t=even(t);print(len(t.faces),t.is_watertight);t.export('work/aR.stl')
