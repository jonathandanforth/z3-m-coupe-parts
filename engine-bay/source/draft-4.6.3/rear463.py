"""rear end of the cylinder head 4.6.3, after photos 2905 (bare head from behind, camera solved to about 1 mm) and 1915 (rear corner on the engine, heater outlet mounted) of Brentford Racing's S52 head; top rim also from 2821.
Measured: outlines of the plate, its four pockets, lug holes, core plug, screw plug, flange and port of the heater outlet, half-round seats for the cover's tongues. Depth of the pockets 5 to 6 mm from both photos. Estimated: ribs in the small exhaust pocket, cast surface round the heater outlet."""
import sys;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','work']
import numpy as np,manifold3d as M
from sdfkit import *
from block45 import C
UP=-379.5;HS=299.2                                                             # milled upper plate, height of the step to the lower one
ul=lambda h:-372.8-.0605*(np.clip(h,212.8,HS)-212.8)                           # lower plate, leaning 3.5 degrees
KL=-.0605
EDGE=np.array([(60.5,281.),(62.7,282.9),(75.5,294.3),(90,307.9),(96.8,314.3),(112.7,329.3),(121.,330.2),(126.5,333.5),(129,339)])   # lower edge of the plate on the intake side
HB=212.8;HT=351.4
EAR_=(119.3,338.9);LUG=(-77.8,301.)
PK1=[(111.4,343.8),(109.1,345.6),(93.6,345.6),(91.8,343.8),(90,338.8),(86.4,334.3),(80.5,329.7),(73.6,326.5),(66.4,325.2),(60,327),(52.7,331.5),(48.2,336.5),(44.1,342),(40.5,344.3),(37.3,343.4),(30.9,336.5),(24.5,328.8),(14.1,317.5),(14.1,300.6),(19.1,300.2),(26.4,300.6),(32.3,297),(38.2,293.4),(45.9,289.7),(50,287.5),(54.5,283.2),(57.3,282.8),(62.7,287.9),(75.5,299.7),(86.4,309.7),(97.3,320.6),(108.2,331.5),(111.4,335.6)]
PK2=[(-39.4,345.2),(-40.6,346.6),(-42.9,345.8),(-44.7,337.6),(-51.2,330.9),(-57,328.2),(-70,326.2),(-71.4,324.6),(-70.9,300.5),(-70.6,293.5),(-64.1,297.6),(-57,300.3),(-51.2,300.8),(-50.6,312.3),(-46.5,322.9),(-41.8,335.2)]
PK3=[(-45.,283.4),(-49.5,284.3),(-52.7,287),(-59.5,287),(-62.7,289.3),(-66.4,287.5),(-67.4,281),(-66.2,256.5),(-64.,222.),(-63.5,219.),(-46.4,219.),(-46.,256)]
PK4=[(55.8,275),(44,280),(34,284.5),(32.5,277),(30,271.5),(26,268),(20,266.8),(11,266.5),(8.2,263),(7.2,240),(6.9,219.),(56.8,218.)]
LOW=[(62,282.5),(57,282.3),(50,287.2),(38,293.),(26.4,300.3),(19,300.),(14.1,300.4),(14.1,HS),(-50.8,HS),(-51.2,300.6),(-57,300.1),(-64,297.4),(-70.6,293.3),(-75,290.),(-125,289),(-125,200),(140,200),(140,250),(62,270)]
PLUG=(23.5,278.5);CORE=(-17.8,270.)
FLG=dict(port=(87.1,245.),bolts=((90.,259.5),(79.4,226.6)),u=-360.,t=10.)       # flange of the heater outlet, facing the rear
def cs(p,r=0.,ro=0.):
    p=np.array([(a,b) for a,b in p],float);a=np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1]);c=M.CrossSection([p if a>0 else p[::-1]])
    if r:c=c.offset(-r,M.JoinType.Round,2.,48).offset(r,M.JoinType.Round,2.,48)
    if ro:c=c.offset(ro,M.JoinType.Round,2.,48).offset(-ro,M.JoinType.Round,2.,48)
    return c
# section coordinates (q,h) -> u grows forward: x->q, y->h, z->u (q,h,u is right handed: q x h = -u ... mirrored below)
def ext(c,u0,u1,k=0.,h0=HB):
    """extrude a (q,h) section from u0 to u1; k leans it along h"""
    e=M.Manifold.extrude(c,u1-u0)                                              # x=q,y=h,z=0..d
    T=np.array([[0,k,1.,u0-k*h0],[1,0,0,0],[0,1,0,0]],float);return e.transform(T)
def solid(f,lo,h,n,nt):
    """closed fine mesh of a local field, as a solid"""
    f=np.pad(f,1,constant_values=3.).astype('f4');lo=np.array(lo,float)-h;n=tuple(np.array(f.shape));m=mesh(f,lo,h,n);m=polish(m,f,lo,h,n);m=decimate(m,nt) if len(m.faces)>nt else m;return man(m)
P_=11.4
def lat_(x,y,w,zones,d,ht,wd=1.0):
    """crossed ribs at 45 degrees on the floor at depth d, tapered: field, negative inside"""
    o=None
    for (x0,y0),mask in zones:
        a=((x-x0)+(y-y0)+P_/2)%P_-P_/2;b=((x-x0)-(y-y0)+P_/2)%P_-P_/2;l=smin(np.abs(a)*.7071,np.abs(b)*.7071,1.2);k=smax(l-wd-.13*(w-(d-ht)),(d-ht)-w,.5);k=np.maximum(k,mask);o=k if o is None else np.minimum(o,k)
    return o
def pk(p,u0,d,k=0.,foot=0.,ribs=None,discs=(),bars=(),h=.4,nt=30000,r=1.2):
    """one cast pocket cut from the plate: sloping walls, rounded floor edge, ribs, casting marks. k leans it with the lower plate"""
    q=np.array(p);lo=(-1.6,q[:,0].min()-1.2,q[:,1].min()-1.2);hi=(d+1.,q[:,0].max()+1.2,q[:,1].max()+1.2);G,lo,n=grid(lo,hi,h);w,x,y=G[...,0],G[...,1],G[...,2];X,Y=x[0],y[0];wp=np.maximum(w,0)
    c=cs(p,r,r);pol=c.to_polygons();pol=max(pol,key=len);a=inpoly(X,Y,pol).astype('f4')[None];c=smax(np.broadcast_to(a+.14*wp,w.shape),w-d,1.8)
    if foot:b=q[:,1].min();c=smax(c,((b+foot*wp/d)-y)*.5,1.2)
    c=np.maximum(c,-1.5-w);t=None
    if ribs:t=lat_(x,y,w,[(o,np.broadcast_to(m(X,Y)[None],w.shape)) for o,m in ribs],d,d-.9)
    for (cq,ch),rr,bar in discs:
        e=np.hypot(x-cq,y-ch);g=smax(e-rr,(d-1.1)-w,.4);g=np.maximum(g,-np.maximum(np.abs(e-rr+1.)-.35,(w-(d-.75))));g=smin(g,seg(np.stack([w,x,y],-1),(d-1.3,*bar[0]),(d-1.3,*bar[1]),1.6),.7);t=g if t is None else smin(t,g,.5)
    for (a_,b_,rr) in bars:g=seg(np.stack([w,x,y],-1),(d+.2,*a_),(d+.2,*b_),rr);t=g if t is None else smin(t,g,.6)
    if t is not None:c=smax(c,-t,.9)
    m=solid(c,lo,h,n,nt);return m.transform(np.array([[1,0,k,u0-k*HB],[0,1,0,0],[0,0,1,0]],float))
D1=((66.6,311.6),10.7,((75.6,308.5),(58.2,315.5)));D2=((41.5,326.),9.,((48.9,327.1),(33.7,324.8)));D3=((29.8,308.3),11.,((39.6,308.),(20.4,311.3)))       # read on the plate's plane, moved back to their real depth
def holes_(X,Y):return np.maximum.reduce([rr+.2-np.hypot(X-c[0],Y-c[1]) for c,rr,_ in(D1,D2,D3)])
def pockets():
    L=[((103.6,337.5),lambda X,Y:np.maximum(holes_(X,Y),73.5-X)),((54.5,302.),lambda X,Y:np.maximum.reduce([holes_(X,Y),X-73.,(Y-316.)+np.clip(38-X,0,9)*1.2])),((31.4,332.9),lambda X,Y:np.maximum.reduce([holes_(X,Y),X-44.,317.-Y+(X-31.)*.9]))]
    return [pk(PK1,UP,6.,ribs=L,discs=(D1,D2,D3),nt=70000),pk(PK2,UP,5.5,ribs=[((-57.5,311.),lambda X,Y:-np.ones(X.shape))],nt=16000),
        pk(PK3,-372.8,5.2,KL,foot=8.5,bars=(((-46,265.3),(-64.5,265.3),1.5),((-46,240.6),(-63.5,240.6),1.5)),nt=16000),pk(PK4,-372.8,5.2,KL,foot=8.5,bars=(((25.,247.),(23.4,233.),1.7),),nt=16000)]
def recess(h=.5):
    """everything the casting leaves free behind the head on the intake side, under the plate's sloping edge"""
    G,lo,n=grid((-390.,57.,206.),(-350.,136.,346.),h);u,q,z=G[...,0],G[...,1],G[...,2];c=smax(60.2-q,u-floor_(q[0],z[0])[None],5.)
    c=np.maximum(c,8.35-np.hypot(q-EAR_[0],z-EAR_[1]));return solid(c,lo,h,n,30000)
def boss(h=.5):
    """flange of the heater outlet with the cast neck that carries it"""
    f=FLG;G,lo,n=grid((-361.,50.,211.),(-322.,113.,276.),h);u,q,z=G[...,0],G[...,1],G[...,2];e=np.maximum(u-(f['u']+7.),0);x=q+.95*e
    ci=lambda Q,d:np.hypot(Q-86.,z-244.)-19.6+d;pl=smin(smin(ci(q,0),np.hypot(q-f['bolts'][1][0],z-f['bolts'][1][1])-9.5,8.),inpoly(q,z,[(90.,271.6),(93.5,270.2),(107.,239.),(105.,231.),(99.,226.),(80,240),(80,262)]),2.)
    c=smax(pl,np.maximum(f['u']-u,u-f['u']-f['t']),.8);c=smin(c,np.maximum(ci(x,1.5)+.28*e,np.maximum(f['u']+2-u,u+324.)),3.);c=np.maximum(c,u+324.);return solid(c,lo,h,n,24000)
def rim():
    """top rim behind the chain room, same outline as the valve cover"""
    from vcov63 import outline
    o=outline().copy();o[:,0]=np.where(o[:,0]<-378.5,o[:,0]-.5,o[:,0]);return M.Manifold.extrude(cs(o).offset(-.3,M.JoinType.Round,2.,48)^M.CrossSection.square((186-UP,400)).translate((UP,-200)),7.).translate((0,0,HT-7.))
def adds():
    a=[rim()]
    # ear with the tapped hole
    a.append(ext(M.CrossSection.circle(8.4,96).translate(EAR_)+cs([(121,345.8),(110,346),(108,331),(114,329.8),(119.3,330.5)]),UP,UP+9.5))
    return a
def tube(P,r,n=40):
    g=M.Manifold();P=[np.array(p,float) for p in P]
    for i in range(len(P)-1):g=g+M.Manifold.batch_hull([M.Manifold.sphere(r,n).translate(tuple(P[i])),M.Manifold.sphere(r,n).translate(tuple(P[i+1]))])
    return g
def cuts():
    F=(1,0,0);c=[]
    c.append(ext(cs(LOW),-420.,-372.8,KL))     # lower plate
    c+=pockets()
    # seats of the cover's half-round tongues, with the thin turned relief below
    for s in(1,-1):c+=[C((-400,s*67.3,362.2),F,40,23.7,n=160),C((-382,s*67.3,356.7),F,3.1,23.6,n=160)]
    c+=[C((-395,*EAR_),F,36,3.35,n=48),C((UP-.01,*EAR_),F,.9,4.2,3.35,n=48),C((-395,*LUG),F,30,2.5,n=40),C((UP-.01,*LUG),F,.7,3.2,2.5,n=40)]
    c+=[C((-395,*CORE),F,33,12.5,n=128),C((ul(CORE[1])-.3,*CORE),F,1.6,14.1,12.5,n=128)]
    c+=[C((-395,*PLUG),F,395+ul(PLUG[1])+.8,10.7,n=96),C((-395,*PLUG),F,38,5.4,n=64)]
    f=FLG;c+=[C((-395,*b),F,45.3,2.55,n=40) for b in f['bolts']]
    c.append(C((-395,*f['port']),F,395-352.,10.,n=96)+tube([(-356,*f['port']),(-347,84,245),(-338,70,246),(-331,50,248),(-322,36,250)],8.6))
    return c
def floor_(q,z):
    """rear boundary of the casting on the intake side below the plate"""
    d=np.interp(q,EDGE[:,0],EDGE[:,1])-z;f=np.interp(d,[-1.,0.,1.2,4.5],[-400.,-381.,-376.,-365.]);g=np.interp(z,[258.,270.],[-357.,-362.4]);return np.where(d<4.5,f,np.maximum(-365.+(d-4.5)*1.1,0*d-365.)*(d<11)+(d>=11)*g).astype('f4') if 0 else np.minimum(np.where(d<4.5,f,-365.+(d-4.5)*1.1),g).astype('f4')
BOR=[143.4-91*i for i in range(6)];QT=-.4                                       # tubes stand 0.4 mm off the bores' plane (photo 2821)
SB=[(-346.,-1.2,0),(-161.,-2.,2),(3.,-2.2,None)]                                # small tapped bosses for coils and cover: u, q, tube they are joined to
def valley():
    """room between the six spark plug tubes: floor at h 305 (estimated), side walls fall away above the seats of the bearing ledges (photo 2821 shows free-standing tubes)"""
    w=M.CrossSection.square((40.,70.),True).translate((0,340.)).offset(-5.,M.JoinType.Round,2.,64).offset(5.,M.JoinType.Round,2.,64)     # q,h ; floor 305, corners r 5
    w=w+cs([(-22.,314.6),(22.,314.6),(22.,380.),(-22.,380.)])
    a=ext(w,-366.45,164.5);b=ext(M.CrossSection.square((39.8,80.),True).translate((0,345.)).offset(-4.,M.JoinType.Round,2.,64).offset(4.,M.JoinType.Round,2.,64),-370.4,-360.);return a+b
def tubes():
    o=[];top=HT
    for u in BOR:
        r=20.2;pr=[(0,290.),(r,290.),(r,304.9)]+[(r+3.-3.*np.sin(t),308.-3.*np.cos(t)) for t in np.linspace(np.pi/2*0,np.pi/2,9)]+[(r,top),(0,top)]
        t=M.Manifold.revolve(M.CrossSection([pr]),160).translate((u,QT,0));o.append(t^M.Manifold.cube((60,39.9,100)).translate((u-30,-19.95,285))+M.Manifold.cylinder(top-314.,r,r,160).translate((u,QT,314.)))
    for u,q,i in SB:
        c=M.CrossSection.circle(7.2,96).translate((u,q))
        if i is not None:
            t={0:BOR[5],2:BOR[3]}[i];c=(c+M.CrossSection.circle(20.15,160).translate((t,QT))+M.CrossSection.hull(M.CrossSection.circle(4.2,48).translate((u,q))+M.CrossSection.circle(4.2,48).translate((t-12,QT)))).offset(4.,M.JoinType.Round,2.,64).offset(-4.,M.JoinType.Round,2.,64)
        o.append(M.Manifold.extrude(c,top-300.).translate((0,0,300.)))
    return o
def wells():
    c=[]
    for u in BOR:c.append(M.Manifold.revolve(M.CrossSection([[(0,266.),(11.2,266.),(11.2,272.),(14.4,278.),(14.4,356.),(0,356.)]]),144).translate((u,0,0)))
    for u,q,_ in SB:c+=[M.Manifold.cylinder(30.,3.35,3.35,48).translate((u,q,331.4)),M.Manifold.cylinder(1.,3.35,4.35,48).translate((u,q,350.45))]
    return c
