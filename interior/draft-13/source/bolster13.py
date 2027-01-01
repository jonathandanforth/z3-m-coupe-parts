"""Both leather knee bolsters of the console as separate parts, draft 13: leather (1.5 mm), molded carrier (2.7 mm), stitches, three screw posts, two locating tabs. Drawn whole (the driver's own has broken posts).
Every section is made of two straight lines and three tangent arcs; the crest and the lower edge follow straight lines joined by one arc.
Lower edge = the seat in the console (bench-IMG_1009 to 1014); crest and rear end from bench-IMG_1014; bulge from scans 152141 and 162022; inside from the photos of the driver's one."""
from ccad import *
from trim13 import solids
from surfmesh import fmesh
from console13_sizes import CUPS
from scipy.interpolate import PchipInterpolator as PC
TC,TL=2.7,1.5
def arcl(P): return np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
BUL=[1.6,1.6,1.8,2.2,2.6,3.,3.4,3.6]      # fullness of the padding along the bolster, rear to front: outer edge of the passenger one on bench-IMG_1011 and 1012
DVO=[7.8,7.8,8.,7.6,6.8]      # how far outward the top of the roll sits, same two photos
def dense(P): l=arcl(P); q=np.linspace(0,l[-1],int(l[-1]*5)); return np.c_[np.interp(q,l,P[:,0]),np.interp(q,l,P[:,1])]
def inter(a,d,b,e): t=np.linalg.solve(np.c_[d,-np.array(e)],np.array(b)-np.array(a)); return tuple(np.array(a)+np.array(d)*t[0])
def paths(s):     # crest: beside the trim, beside the gauges, beside the radio (fitted to the stitched edge on bench-IMG_1014); driver side moved with the turned gauge panel
    dY=0 if s<0 else -9.8; rp,rd=(1432,482.0),(-1,.121); gp,gd=(1181.2+dY,567.3),(-.687,1); fp,fd=(1145.4+dY,748),(-.138,1)
    cr=Path([(1462,482.0-30*.121),inter(rp,rd,gp,gd),inter(gp,gd,fp,fd),(1145.4+dY-42*.138,790)],[90,190]).pts(60)
    if s<0: a,b,e=(1076.5,655),(1168.8,463.5),(1441,445.2)
    else: a,b,e=(1066,660.9),(1166.9,461.6),(1441,445)
    lin=lambda p,q,t:tuple(np.array(p)+(np.array(q)-np.array(p))*t)
    lo=Path([lin(b,e,1.1),b,lin(b,a,1.5)],[88]).pts(60); return cr,lo,dY
def stations(s,N=15):
    cr,lo,dY=paths(s); cr,lo=dense(cr),dense(lo); lc,ll=arcl(cr),arcl(lo); at=lambda P,l,q:np.array([np.interp(q,l,P[:,0]),np.interp(q,l,P[:,1])])
    near=lambda P,l,p:l[np.argmin(np.hypot(P[:,0]-p[0],P[:,1]-p[1]))]
    pair=[((1455,478),(1457,444)),((1375,487.6),(1375,449.6)),((1284,499.2),(1270,457.3)),((1217+dY*.3,525.5),(1193,470.8)),((1169.5+dY,594.5),(1128.3+dY,551.)),((1150+dY,662.),(1095.2+dY,628.5)),((1139.5+dY,748.),(1056.+dY,703.)),((1136.+dY,775),(1046.+dY,724.))]
    a=[near(cr,lc,p) for p,_ in pair]; b=[near(lo,ll,q) for _,q in pair]; f=PC(a,b); R=[]
    kn,vv=((0,1,4,6,8,10,12,14),(79.8,80.8,86.8,94.,104.9,111.8,114.7,115.7)) if s<0 else ((0,1,4,6,8,10,12,14),(80.6,82.3,92.3,98.7,101.,104.7,107.1,108.))      # lip face = side of the trim / gauge panel + 0.6 to 0.8 mm
    qs=np.linspace(a[0],a[-1],15); V0=PC(qs[list(kn)],vv)
    bl=PC(np.linspace(a[0],a[-1],len(BUL)),BUL); pr=PC([a[0],a[2],a[3],a[7]],[4.8,5.2,6.2,6.8]); dv=PC([a[0],a[1],a[3],a[4],a[7]],DVO)      # how far outward the top of the roll sits
    for q in np.linspace(a[0],a[-1],N):
        U=at(cr,lc,q); L=at(lo,ll,float(f(q))); c=L-U; uE=np.linalg.norm(c)-.8; c/=np.linalg.norm(c); E_=U+c*uE; vw=abs(float(wx(s,*E_)))
        R.append(dict(U=U,c=c,uE=uE,v0=float(V0(q)),vw=vw,b=float(bl(q)),dv=float(dv(q)),pr=float(pr(q))))
        for _ in range(6): P=outline(R[-1],0,0); R[-1]['pr']+=.6-(P[5][1][1]-P[5][2][1])      # rim just touches the wall: short straight end of 0.6 mm
    return R
def outline(r,o,deep,rb=4.6):   # section moved inward by o, as five tangent pieces and a closing line
    v0,uE=r['v0'],r['uE']; rt=r['dv']-.6; r1=rt+1.; Cc=np.array([uE,r['vw']+r['pr']]); F=np.array([rt,v0+r['dv']]); l=np.linalg.norm(Cc-F); R=l*l/(8*r['b'])+r['b']/2
    E1=np.array([F[0]+np.sqrt((r1-rt)**2-(v0+r1-F[1])**2),v0+r1]); t0=F+(F-E1)/np.linalg.norm(F-E1)*(rt-o)
    def cross(C1,r1,C2,r2):     # crossing of two circles, the one further inside
        d=np.linalg.norm(C2-C1); e=(C2-C1)/d; x=(d*d+r1*r1-r2*r2)/(2*d); h=np.sqrt(r1*r1-x*x); q=[C1+e*x+g*h*np.array([-e[1],e[0]]) for g in(1,-1)]; return min(q,key=lambda p:p[1])
    Q=cross(F,R-rt,Cc,R)
    ub=uE-rb; G=np.array([ub,Q[1]+np.sqrt((R-rb)**2-(ub-Q[0])**2)]); uo=lambda F:(F-Q)/np.linalg.norm(F-Q)
    t1,t2=F+uo(F)*(rt-o),G+uo(G)*(rb-o); mid=lambda C,rr,p,q:C+rr*((p-C)/np.linalg.norm(p-C)+(q-C)/np.linalg.norm(q-C))/np.linalg.norm((p-C)/np.linalg.norm(p-C)+(q-C)/np.linalg.norm(q-C))
    lp=E1[0]+1.5; lip=lp+deep*1.; A=np.array([lip,v0+o]); a1=np.array([E1[0],v0+o]); b1=np.array([uE-o,G[1]]); D=np.array([uE-o,r['vw']+.35-deep*1.])
    P=[('l',A,a1),('a',a1,mid(E1,r1-o,a1,t0),t0),('a',t0,mid(F,rt-o,t0,t1),t1),('a',t1,mid(Q,R-o,t1,t2),t2),('a',t2,mid(G,rb-o,t2,b1),b1),('l',b1,D)]
    if deep: P+=[('l',D,A)]
    else: g,h=np.array([lp,v0+TL+TC+.4]),np.array([uE-TL-TC-.4,r['vw']+.35]); P+=[('l',D,h),('l',h,g),('l',g,A)]
    return P
def body(R,o,deep):
    W=[]
    for r in R:
        f=lambda p:Vector(-p[1],*(r['U']+r['c']*p[0])); W.append(Wire.combine([Edge.make_line(f(q[1]),f(q[2])) if q[0]=='l' else Edge.make_three_point_arc(*[f(p) for p in q[1:]]) for q in outline(r,o,deep)],tol=1e-3)[0])
    return Solid.loft(W,False)
def side(s,g=0.):       # rear end rounded below, straight front edge, seen from the side
    d=0 if s<0 else -9.8; k=.357; y0=1443.6-g*1.06; z0=445.75
    p=[(y0,z0),(y0-(560-z0)*k,560),(1262,600),(1262,900),(1200+d,900),(1148.5+d-g*.7+30,726.-g*.7+29.6),(1079.2+d-g*.7,657.5-g*.7),(1000,549.9),(900,400),(1380,400),(1380,z0+(y0-1380)*.0673)]
    return rz_x(p,[13.5-g]+[0]*10)
def rz_x(p,r): return Solid.extrude(Face(rwire(p,r,lambda y,z:(-240,y,z))),Vector(230,0,0))
def quick(s):    # outside shape only, to compare with photos
    return (body(stations(s),0,0)&side(s)).solids()[0]
def bolster(s):
    R=stations(s); F0,F1,F1c,F2=[body(R,o,k) for o,k in((0,0),(TL,1),(TL,0),(TL+TC,1))]; say('bodies',[f.is_valid for f in(F0,F1,F1c,F2)])
    S0,S1,S2=side(s),side(s,TL),side(s,TL+TC); cov=one((F0&S0)-(F1&S1)); car=one((F1c&S1)-(F2&S2)); nb=Pos(-(80+87.6)/2,1434,454.5)*Box(7.6,20,29)+Pos(-83.1 if s<0 else -81.9,1430,460)*Box(6.,9.6,34.4)+Pos(-(110.5 if s<0 else 103),1139+(0 if s<0 else -9.8),686)*Box(13,14,13.2); cov,car=one(cov-nb),one(car-nb); say('bolster',s,cov.is_valid,car.is_valid,round(cov.volume/1e3,1),round(car.volume/1e3,1))
    w=lambda y,z,o:np.array([-(abs(float(wx(s,y,z)))-o),y,z]); ys=lambda y:y+(0 if s>0 else 11*max(0,min(1,(1290-y)/120))); add=[]
    def nr(y,z): gy=(w(y+2,z,0)-w(y-2,z,0))/4; gz=(w(y,z+2,0)-w(y,z-2,0))/4; n=np.cross(gy,gz); n/=np.linalg.norm(n); return n*np.sign(n[0])
    def keep(p,tip): return sorted(solids(p-cov),key=lambda q:q.distance_to(Vector(*tip)))[0]
    for k,(y,z,a,b) in enumerate(CUPS):       # posts: a round core with four ribs, hole for the self-tapping screw
        y=ys(y); n=nr(y,z); tip=w(y,z,0)+n*(11.7-(1.7 if k==1 else 0)); pl=Plane(origin=tuple(tip),z_dir=tuple(-n)); q=pl*Cylinder(4.3,60,align=(Align.CENTER,Align.CENTER,Align.MIN))+pl*Pos(0,0,31)*Box(15,1.8,58)+pl*Pos(0,0,31)*Box(1.8,15,58)
        add.append((keep(one(q),tip),pl*Pos(0,0,-.1)*Cylinder(1.7,14,align=(Align.CENTER,Align.CENTER,Align.MIN))))
    for y,z,u,v in((1117,602.5,4.1,5.),(1318,466.5,4.2,4.6)):
        y=ys(y); n=nr(y,z); tip=w(y,z,0)+n*11.; pl=Plane(origin=tuple(tip),x_dir=(0,1,0),z_dir=tuple(-n)); add.append((keep(one(pl*Pos(0,0,30)*Box(2*u,2.,60)+pl*Pos(0,0,31)*Box(2.,2*v,58)),tip),None))
    for p,h in add: car=one(car+p)
    for p,h in add:
        if h is not None: car=one(car-h)
    say('carrier',car.is_valid,len(solids(car)),round(car.volume/1e3,1))
    sp=[]; RS=stations(s,40)
    for i,r in enumerate(RS):
        u=float(np.interp(i/39,[0,.35,.55,.7,1],[3,3,4,6,6])); P=outline(r,0,0); t1=P[2][3]; q=P[2] if u<=t1[0] else P[3]; A_,M_,B_=q[1:]; K=np.linalg.solve(2*np.array([M_-A_,B_-A_]),[M_@M_-A_@A_,B_@B_-A_@A_]); rr=np.linalg.norm(A_-K); sp.append(Vector(-(K[1]+np.sqrt(rr*rr-(u-K[0])**2)-.1),*(r['U']+r['c']*u)))
    C=Spline(*sp); L=C.length; st=[]; S=side(s,2.5)
    for q in np.arange(4.,L-4,4.6):
        a,b=C@(q/L),C@((q+3.2)/L)
        if a.Y>1426 or not (S.is_inside(Vector(-100,a.Y,a.Z)) and S.is_inside(Vector(-100,b.Y,b.Z))): continue
        st.append(Plane(origin=a,z_dir=(b-a))*Cylinder(.45,(b-a).length,align=(Align.CENTER,Align.CENTER,Align.MIN)))
    say('stitches',len(st)); return cov,car,Compound(st)
if __name__=='__main__':
    import sys
    O='work/w/c13/out/'
    for s,n in((-1,'passenger'),(1,'driver')):
        if len(sys.argv)>1 and sys.argv[1]!=n: continue
        for q,m in zip(bolster(s),('cover','carrier','stitches')):
            if s>0: q=q.mirror(Plane.YZ)
            export_step(q,f'{O}bolster_{m}_{n}.step'); fmesh(q,.06,.15).export(f'{O}bolster_{m}_{n}.stl')
    say('saved')
