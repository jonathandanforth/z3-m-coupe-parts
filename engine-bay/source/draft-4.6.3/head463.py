"""cylinder head 4.6.3: front end and underside after photos 2884, 2336 (underside, front) and 1918 (on the engine, exhaust side) of Brentford Racing's S52 head, one solved camera each.
The rim for the upper timing case stands at u 278.5 (was 283.5): photos 2336, 2884 and the older photo 2 agree there within 1.5 mm. Everything else is head462.py / head45.py."""
import sys;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','work']
import head462 as E
from head462 import *
H=E.H
from vcov63 import BI,BE
UR=278.5                                                                       # plane of the rim
def sh(q,h,du=-5.):                                                            # a point read off photo 2 on the plane u 283.5, moved along its line of sight to the plane u 283.5 + du
    C0=np.array((550.26,415.25,417.22));d=np.array((283.5,q,h))-C0;p=C0+d*((283.5+du-C0[0])/d[0]);return float(p[1]),float(p[2])
RO=[(163,353),(154,339.6),(141.5,331.5),(118.5,304.7),(107.5,301.2),(81,290.5),(62.5,290.),(54.5,287.6),(47,290.5),(6.5,290.8),(2,279.5),(-5.5,279.8),(-10.5,291.8),(-53,291.9),(-59.5,284.6),(-68.5,286.2),(-87.,290.),(-99.5,292.4),(-110.5,294.5),(-117.,303.),(-124.5,329.),(-133.5,333.5),(-138,340.),(-140,353)]
RI=[(124,360),(122.5,329),(91.5,309),(72,301.6),(42,300.5),(-49.5,300.9),(-71.,297.2),(-89.5,305.6),(-113,331),(-119.5,360)]
FS=[(110.3,310.6),(-1.,288.),(-60.8,293.),(-105.6,302.)]                       # studs
FX=dict(top_in=(143.4,344.1),top_ex=(-127.,343.),low=(56.5,294.4))             # two sleeve studs, one screw
SC=lambda u:188.9+(u-189.)*1.00506                                             # deck readings along the head, scaled to the 91 mm spacing of the bores
# ---- deck (q, u)
DK=[(-130,243.3),(-130,199.7),(-97,197.5),(-87,197),(-83.5,190),(-81.6,184),(-81.6,-347),(-79.5,-358),(-76.5,-371),(58,-371),(59,-357),(67,-355.8),(69,-351.4),(88,-351.4),(88.6,SC(-311)),(81.2,SC(-307)),(81.2,SC(-267)),(88.6,SC(-263)),(88.6,SC(-259)),(81.2,SC(-255)),(81.2,SC(-185)),(88.6,SC(-181)),(88.8,SC(13)),(81.2,SC(17)),(81.2,SC(40)),(89,SC(44)),(89.2,161),(83,167),(81,172),(81,212),(83,215),(121,215),(126,216),(131,219),(133.5,225),(133.2,269.5),(130.5,269.5),(130.5,247),(127,249),(120.5,256),(117,260),(113,262.6),(109,262.3),(106,260),(103,257),(71,256.3),(65,253),(62.5,245),(62,226),(58,222.5),(43,222.5),(41,224),(40.5,228),(40,232),(36.5,236.5),(32,240),(29,250),(28.5,252),(27,255),(24,254.8),(22,253),(-20,254),(-55,254.5),(-57.5,257),(-61,261.5),(-62.5,263.5),(-67,263.5),(-68.5,261.5),(-72,257),(-74,254.5),(-85,253.3),(-101,251),(-103,250),(-108,245.5)]
TU=[(25.8,224),(25.8,238.5),(23.5,244.5),(17.5,246.5),(-83,246.5),(-89.5,244.9),(-94.6,240.6),(-97.2,235),(-97.2,229),(-94.6,223.4),(-89.5,219.1),(-83,217.5),(-70.5,217.),(-67.5,214.3),(17.5,214.3),(23.5,216.5)]     # opening for the chain
CO=[(70.3,223),(70.3,249),(105,249),(109,245),(126,245),(126,223)]                             # opening for the coolant
TB=(232.2,232.2)                                                               # axis of the chain tensioner (u, h), 26 mm thread
LH=(-20.,268.5)                                                                # round hole in the front wall (q, h), radius 15
# tower over the tensioner: outlines (u, q) at heights h
S_=[(205.,[(190,-79),(195,-84),(198.5,-95),(200.5,-129),(243,-129),(245,-108),(250,-102),(251.5,-88),(253.5,-72),(253.5,-58),(190,-58)]),
 (232.,[(189,-80),(194.5,-88),(198,-100),(201,-112),(206,-123),(214,-130.5),(226,-132.5),(246.5,-132.5),(249,-120),(250,-104),(251.5,-88),(253.5,-72),(253.5,-58),(190,-58)]),
 (246.,[(188.5,-80),(194,-89),(197.5,-101),(200.5,-112),(206,-122.5),(215,-130.5),(228,-133.3),(249.5,-133.8),(252.,-122),(252.8,-104),(253.3,-88),(253.8,-72),(253.8,-58),(190,-58)]),
 (256.,[(188,-80.5),(193.5,-90),(197,-102),(200.5,-113),(206.5,-123),(216,-130.8),(229,-133.8),(251,-134.3),(256,-132.5),(257.4,-120),(258,-104),(258.3,-88),(258.5,-72),(258.5,-58),(190,-58)]),
 (265.,[(187.5,-81),(193,-91),(196.5,-103),(200.5,-114),(207,-123.5),(217,-131),(230,-134),(251.8,-134.6),(260.5,-131.5),(262.6,-120),(263.3,-104),(263.6,-88),(263.8,-72),(263.8,-58),(190,-58)]),
 (276.,[(187,-82.5),(192,-93),(196,-105),(200.5,-115),(207,-124),(217,-131.2),(230,-134.3),(252.2,-134.9),(263,-129),(267,-118),(268,-104),(268.2,-88),(268.3,-72),(268.3,-58),(190,-58)]),
 (290.,[(186,-89),(191,-99),(195.5,-109),(201,-117.5),(208,-125.5),(218,-131.8),(231,-134.8),(252.6,-135.3),(264.5,-128),(270,-118),(270.5,-104),(270.5,-88),(270.5,-72),(270.5,-58),(190,-58)]),
 (306.,[(184,-97),(190,-105.5),(195.5,-113.5),(202,-120.5),(210,-127.5),(220,-133.2),(233,-136.2),(253,-136.5),(265.5,-129.5),(271,-121),(271.5,-104),(271.5,-88),(271.5,-72),(271.5,-58),(190,-58)]),
 (325.,[(180,-107),(187.5,-113.5),(195,-120),(204,-126),(214,-132.3),(226,-137.2),(239,-140),(254.5,-140.5),(267.5,-135),(271.8,-126),(272,-104),(272,-88),(272,-72),(272,-58),(190,-58)]),
 (343.,[(176,-117.5),(186,-121.5),(197,-126.5),(210,-132.8),(227,-139.5),(248,-145.5),(262,-150),(271,-150),(276.8,-146),(UR,-139),(UR,-104),(UR,-88),(UR,-72),(UR,-58),(190,-58)]),
 (354.,[(169,-119.8),(187,-123.6),(198,-128),(209,-133.2),(227,-140.2),(248,-146.6),(262,-152),(271,-152.6),(277,-149),(UR,-142),(UR,-104),(UR,-88),(UR,-72),(UR,-58),(190,-58)])]
def loft(u,q,Z):
    U,Q=u[:,:,0],q[:,:,0];hs=[a for a,_ in S_];d=[inpoly(U,Q,sm(p,2.2,6) if 0 else p).astype('f4') for _,p in S_];o=np.empty(u.shape,'f4')
    for k,z in enumerate(Z):
        i=int(np.clip(np.searchsorted(hs,z)-1,0,len(hs)-2));t=np.clip((z-hs[i])/(hs[i+1]-hs[i]),0,1);o[:,:,k]=d[i]*(1-t)+d[i+1]*t
    return gaussian_filter(o,(1.1,1.1,1.3)).astype('f4')
F=E.F;k0=F.index("    # box of the chains, rim for the timing cover");k1=F.index("    # camera") if "    # camera" in F else F.index("    # camshaft sensor seat on the left")
a="P,lo,n=grid((-394,-138,HB-3),(287,170,356),h)";assert a in F;F=F.replace(a,"P,lo,n=grid((-394,-153,HB-3),(282,170,356),h)");k0=F.index("    # box of the chains, rim for the timing cover");k1=F.index("    # camshaft sensor seat on the left")
a="b=np.maximum(big_(s,u.shape),np.maximum(rear-u,u-258)).astype('f4')";assert a in F
FRONT='''
    b=front(b,P,u,q,z,Q,Z,U,ip,ex,big_)
'''
F=F.replace(a,"b=np.maximum(big_(s,u.shape),np.maximum(rear-u,u-np.where(q<-60,193.,np.where(q<40,252.5,258.)))).astype('f4')");k0=F.index("    # box of the chains, rim for the timing cover");k1=F.index("    # camshaft sensor seat on the left");F=F[:k0]+FRONT+F[k1:]

# ---- rear end (rear463.py): plate at u -379.5, casting under it on the intake side, no more bosses at the two corners
import rear463 as R_,intake463 as I_
E.H.SI[:]=I_.SIB
a="b=np.maximum(big_(s,u.shape),np.maximum(rear-u,";assert a in F
i0=F.index(a);i1=F.index("\n",i0);old=F[i0:i1];fr_=old[old.index("np.maximum(rear-u,")+len("np.maximum(rear-u,"):old.rindex(")).astype")]
assert 'inpoly(Q,Z,SI+SE)' in F;F=F.replace('inpoly(Q,Z,SI+SE)','inpoly(Q,Z,[(a,b+60. if b>350 else b) for a,b in SI+SE])')
a='((114.4,227.6,12.,91),(24.5,222.5,10.,90.5),(-38.,217.,6.6,91))';assert a in F;F=F.replace(a,'((114.4,227.6,12.,97.5),(24.5,222.5,10.,96.),(-38.,217.,6.6,94.))')
F=F.replace(old,"s_=np.maximum(big_(s,u.shape),"+fr_+");b=np.where(q<0,smax(s_,R_.UP-u,12.),smax(s_,R_.UP-u,5.)).astype('f4')").replace("Q,Z=q[0],z[0];","Q,Z=q[0],z[0];Z_=z[0,0];Qq=q[0,:,0];")
a=F[F.index("    for sg in(1,-1):\n        for c in BU:"):F.index("    b=front(b,P,u,q,z")];F=F.replace(a,"""    for c,y in BI:b=smin(b,seg(P,(c,108.,346),(c,90,300),13.,6.),5.) if c>-340 else b
    for c,y in BI+BE:b=smin(b,np.maximum(np.maximum(np.hypot(u-c,np.maximum(np.abs(q)-np.abs(y)-1.,0))-12.5,np.where(q*y>0,np.abs(z-341.5)-9.5,1e3)),z-HT-1),4.)
""")
a="for sg in(1,-1):b=smin(b,np.maximum(np.hypot(q-sg*108,z-336)-9.4,np.maximum(-390.5-u,u+360)),3.)";assert a in F;F=F.replace(a,"b=smin(b,I_.wedge(u,q,z),1.)")
def front(b,P,u,q,z,Q,Z,U,ip,ex,big_):
    pl2=lambda pts:inpoly(u[:,:,0],q[:,:,0],[(y,x) for x,y in pts]).astype('f4')[:,:,None]
    dk=pl2(DK);z1=z[0,0]
    # wall behind the lattice, leaning 5 degrees, and the box of the chains on the intake half
    lw=254.+.09*(z-213.)+np.clip(z-292.,0,6)*2.6;BX=[(-75,HB-2),(-75,353),(128,353),(123,330),(114,300),(100,285),(88,262),(88,HB-2)]
    b=smin(b,np.maximum(big_(ip(BX),u.shape),np.maximum(186-u,u-np.where(q<40,lw,np.minimum(258.+np.clip(z-285,0,12),270)))),3.)
    b=smin(b,np.maximum(loft(u,q,z1),z-353.4),1.2)
    # ribs of the tower, boss of the tensioner
    for h_ in(246.8,255.4,264.4):
        f=lambda y:np.interp(y,[246,256,265,276],[253.,258.,263.3,267.8]);b=smin(b,seg(P,(f(h_)+.2,-118.,h_),(f(h_)+.9,-76.,h_-.6),2.3,1.9),1.6)
    b=smin(b,np.maximum(np.hypot(u-TB[0],z-TB[1])-17.2,np.maximum(-133.2-q,q+98)),3.)
    # ridge from hole A up to the rim
    r_=np.clip((z-213)/50.,0,1.6);b=smin(b,np.maximum(np.hypot(np.maximum(np.abs(q+64.6)-.6,0)*1.05,np.maximum(u-(254.6+7.*r_),0))-8.6,np.maximum(240-u,z-294.)),2.2)
    # oil gallery across the front wall, its thick end, small bosses, round hole with its collar
    b=smin(b,seg(P,(261.5,52,287.5),(261.5,-26,287.),10.,10.),3.);b=smin(b,np.maximum(seg(P,(262.5,-20.,282.5),(262.5,-50.,281.5),14.,13.6),q+28.),1.5)
    b=smin(b,seg(P,(256.5,-45.,274.5),(258.5,-45.,274.5),6.6,5.6),2.);b=smin(b,seg(P,(257.,-59.,271.),(263.5,-53.5,268.),9.,7.5),3.)
    b=smin(b,np.maximum(np.hypot(q-LH[0],z-LH[1])-18.6,np.maximum(250-u,u-262.6)),1.6)
    # rim for the upper timing case, web between rim and thermostat flange
    b=smin(b,smax(big_(ip(RO),u.shape),np.maximum(u-UR,np.where(q<-66,262.,UR-9.)-u),np.where(u>274,.5,2.2)),2.);b=smin(b,ex(ip([(-121,353),(-117,331),(-103,300),(-60,296),(60,296),(114,308),(123,330),(128,353)]),250,UR-2),3.)
    W_=[(80,295),(109,302),(141,332),(153,339),(146,325),(127,266),(105,258)];b=smin(b,ex(ip(W_),250,269.),1.5)
    # casting round the thermostat and the coolant elbow: both stand clear of the deck, only the sealing strip comes down to it
    b=smax(b,-np.maximum(np.maximum(-big_(dk,u.shape)+0.,z-234.),np.maximum(34-q,222.-u)),1.)
    b=smin(b,np.maximum(np.hypot(q-TH[0],z-TH[1])-37.5,np.abs(u-228)-34),4.)
    PL=[(290,62),(290,159.5),(269.5,159.5),(257,159.2),(241,158),(226,155),(213,150.5),(201,143),(189.5,132.5),(179,118),(169,101.5),(162,88),(159,78),(150,62)]
    pl=inpoly(u[:,:,0],q[:,:,0],sm(PL,16,8)).astype('f4')[:,:,None];roof=z-243-27*np.clip(-pl/46,0,1)**1.5;el=smax(smax(big_(pl,u.shape),roof,5.),216.6+np.clip(u-240,0,30)*-.05-z,15.);el=smax(el,u-269.5,1.)
    b=smin(b,el,3.)
    st=smax(big_(dk,u.shape),z-226.,2.);st=np.where(z>222,st,np.minimum(st,1e3));b=smin(b,np.where((u>160)|(q<-80),np.maximum(big_(dk,u.shape),z-np.where(q>34,224.,217.)),1e3),1.6)
    b=smin(b,np.maximum(np.maximum(np.abs(big_(pl,u.shape)+.6)-2.,np.abs(z-239.)-2.),np.maximum(u-268.,80-q)),1.2)
    b=smin(b,ex(ip(TF),256.5,269.5,1.),2.);b=smax(b,-np.maximum(np.maximum(-big_(dk,u.shape)+.6,z-np.where(u>255,HB+2.,HB+1.1+np.clip(big_(dk,u.shape),0,5)*.5)),-50-q),.5)
    # bosses of the studs on the rim
    for a,c,r in(FX['top_in']+(10.5,),FX['top_ex']+(10.5,))+tuple(f+(8.2,) for f in FS)+(FX['low']+(7.2,),):b=smin(b,np.maximum(np.hypot(q-a,z-c)-r,np.maximum(252-u,u-UR)),2.)
    return b
G=dict(E.G);G.update(H.__dict__);G.update(R_=R_,I_=I_,BI=BI,BE=BE,exhaust=E.exhaust,EF=EF,EP=EP,front=front,FS=FS);exec(F,G);field=G['field']
def chamber(h=.45):
    """roof of one chamber: two planes square to the valves, walls 30 degrees, flat squish strips where the roof runs out at the deck"""
    P,lo,n=grid((-45,-40,207),(45,40,229),h);u,q,z=P[...,0],P[...,1],P[...,2];w=np.maximum(z-HB,0);r=np.hypot(u,q)
    side=smax(r-42.3+w*.5,smax(-37.6-q,q-37.1,.2)+w*.35,3.);roof=(z-226.2)*np.cos(VT)+np.sqrt(q*q+9.)*np.sin(VT)-.9;d=smax(side,roof,3.2)
    m=mesh(d,lo,h,n);return man(decimate(polish(m,d,lo,h,n),9000))
def cs_(pts):
    p=np.array([(y,x) for x,y in pts],float);a=np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1]);return M.CrossSection([p if a>0 else p[::-1]])
def up(c,h0,h1):return M.Manifold.extrude(c,h1-h0).translate((0,0,h0))
def chainroom():
    c=cs_([(-60,214.3),(25.8,214.3),(25.8,246.5),(-60,246.5)]).offset(-8,M.JoinType.Round,2.,64).offset(8,M.JoinType.Round,2.,64)+cs_([(-83,217.5),(-67.5,217.5),(-67.5,214.3),(-40,214.3),(-40,246.5),(-83,246.5)])+M.CrossSection.circle(14.5,128).translate((232.,-83.));return up(c,HB-5,262.)
def rb(pts,r,h0,h1):                                                          # (q,u) outline up from the deck, corners rounded
    p=np.array([(y,x) for x,y in pts],float);a=np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1]);p=p if a>0 else p[::-1];c=M.CrossSection([p]).offset(-r,M.JoinType.Round,2.,48).offset(r,M.JoinType.Round,2.,48) if r else M.CrossSection([p]);return M.Manifold.extrude(c,h1-h0).translate((0,0,h0))
def lattice_front():
    c=lambda q,h,r:M.CrossSection.circle(r,64).translate((q,h-213.));P2=lambda p:np.array(p if sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))>0 else p[::-1],float)
    t=np.hypot(1,.09);return ribs((254.,0,213.),(0,1,0),(.09/t,0,1/t),([P2([(-53,3),(20,3),(36,24),(36,58),(-30,58),(-53,40)])],[c(*LH,19.5),c(-45,274.5,8.5),c(-58,270,11)]),6.,27.,12.5,1.2,2.2,1.5)
H_LAT=H.lattice
def lattice():
    s=src0[src0.index('def lattice('):src0.index('def port(')];a=s[s.index("    F_=P2("):];s=s.replace(a,"    return k\n");g=dict(H.__dict__);exec(s,g);return g['lattice']()
src0=open(H.__file__).read()
def deckholes():
    V=(0,0,1);c=[];cy=lambda q,u,r,L=16.,n=40:c.append(C((SC(u),q,HB-5),V,L+5,r,n=n))
    for u in(170.8,115.5,80.3,25.3,-10.6,-65.7,-101.4,-157.,-192.7,-247.7,-283.):cy(-47.5,u,5.85)
    for u in(115.6,79.9,25.6,-10.2,-100.8,-155.9,-191.7,-246.6,-282.1):cy(48.7,u,5.85)
    for u0,u1 in((157.8,172.),(-64.4,-54.5)):c.append(rb([(42.8,SC(u0)+2.5),(42.8,SC(u1)-1.5),(44.5,SC(u1)),(53,SC(u1)),(55.4,SC(u1)-2.5),(55.4,SC(u0)+1.5),(53.7,SC(u0)),(45,SC(u0))],1.6,HB-5,HB+16))        # kidneys beside bolts
    for u in(189.7,99.,8.7,-82.8,-173.6,-263.7):cy(-22.3,u,2.3,12)
    cy(-25.3,-354.4,3.25);cy(26.4,-353.3,3.25);cy(-64.5,254.,3.3,24);cy(32.7,230.,3.2,24);cy(112.5,253.5,3.2,20)
    for u,r in((97.9,7.4),(7.3,6.4),(-83.6,7.2),(-174.9,6.1),(-265.1,6.7)):c.append(C((SC(u),-60.5,HB-5),V,95,r,n=56) if r<7 else C((SC(u),-60.5,HB-5),V,15,r,n=56)+C((SC(u),-60.5,HB-5),V,95,6.4,n=56))
    c.append(rb([(-65.6,SC(-46.4)),(-49.8,SC(-46.4)),(-49.8,SC(-30.4)),(-65.6,SC(-30.4))],3.,HB-5,HB+13))
    c.append(rb([(46.2,SC(-340.8)),(68.9,SC(-340.8)),(68.9,SC(-317)),(46.2,SC(-317))],6.,HB-5,HB+15))
    for (q,u,r,L),(q2,u2) in(((63.5,187.8,7.8,18.),(53.5,180.5)),((62.5,-82.,8.7,16.),(54.,-72.))):
        cy(q,u,r,L,56);a=np.array((q,SC(u)));b=np.array((q2,SC(u2)));d=(b-a)/np.linalg.norm(b-a);n=np.array((-d[1],d[0]))*3.5;c.append(M.Manifold.extrude(M.CrossSection([np.array([(p[1],p[0]) for p in(a+n,a-n,b-n,b+n)])[::-1]]),15.).translate((0,0,HB-5)));cy(*b.tolist()[:1],u2,3.5,10)
    cy(64.,-171.3,6.2,14)
    for q,u,r in((-65,138,6.8),(64.5,140.5,6.8),(62.5,53,7.),(64,-37.7,7.),(-64.5,-129.5,7.),(62.5,-218.5,7.),(-65.5,-305,6.8),(64.2,-306.8,6.8)):       # casting plugs, flush: a fine groove round each
        c.append(C((SC(u),q,HB-5),V,5.5,r,n=56)-C((SC(u),q,HB-6),V,8,r-.45,n=56))
    for q,u in((44.,98.3),(-43.8,189.),(43.8,189.)):c.append(C((SC(u),np.sign(q)*43.5,HB-5),V,15.,6.7,n=56))                                                                                                          # locating sleeves
    return c
def cuts():
    G2=dict(H.__dict__);pe=E.XP.solid(9000);s=E.src[E.src.index('def headcuts('):E.src.index('HOR=[(38.')]
    def rep(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a);s=s.replace(a,b)
    rep("        c+=[C((uc+a,EF-2,EP+b),Qp,26,3.6) for a,b in((-31,21),(31,-21))]\n","        c+=[C((uc+a,EF-2,EP+b),Qp,17.,3.55,n=40) for a in(-STX,STX) for b in(-STZ,STZ)]\n")
    rep("c.append(prism(sm(PS,4),0,243,290))","c.append(prism(sm(PS,4),0,256,290))")
    k=s.index("g=[PS_(s,30.4,0)");e=s.index("c.append(prism(sm(g,1.6)",k);g=s[k:e]
    s=s[:k]+g+"\n        if s<0:g=[PS_(s,30.4,0),PS_(s,30.4,3),(s*19.4,HT+6),(s*109,HT+6),(s*106,338),(s*92.6,312.5),(s*85.4,298.5),(s*82.4,292.6),(s*78.5,290.2),PS_(s,-28.4,-2.4),PS_(s,-28.4,0)]\n        "+s[e:]
    rep("pi,pe=port(True),port(False)","pi,pe=PI,PE");rep("bx((283.5,-200,150),(360,250,420))","bx((UR,-200,150),(360,250,420))")
    rep("ch=M.CrossSection([[(0,0),(43,0),(41,3),(30,10),(12,14),(0,14)]]).revolve(96).translate((uc,0,212.))","ch=CH_.translate((uc,0,0))")
    rep("c+=[prism(sm([(27,200),(27,294),(42,303.5),(92,311),(113,331),(118,362),(-119,362),(-113,331),(-99,300),(-97,262),(-97,200)],4),0,204.5,247)","c+=[chainroom(),prism(sm([(25.8,254),(25.8,292),(42,303.5),(92,311),(113,331),(118,362),(-119,362),(-113,331),(-101,300),(-97.2,272),(-94,254)],4),0,205.5,247)")
    rep("c.append(prism(sm([(105,234),(141,232),(141,219),(119,218.5),(118,209),(105,209)],3),0,216,250));c.append(prism(sm([(216,70),(247,70),(247,117),(216,117)],5),2,HB-4,215.6))","c.append(M.Manifold.batch_hull([rb([(100,226),(124,226),(124,242),(100,242)],4.,HB+2,238.),prism(sm(PS,4),0,256,258)]));c.append(rb(CO,5.,HB-5,238.))")
    k=s.index("    for i in range(5):c.append(C((97.9-91*i,-61,HB-5)");e=s.index("    c+=[C((x,FL-24,z),Qp,40,3.42)");s=s[:k]+"    c+=[C((-333,-58,HB-4),H,92,11.4)]+deckholes()\n"+s[e:]
    rep("C((264,a,z),F,40,3.42) for a,z in FS","C((258,a,z),F,40,3.42) for a,z in FS");rep("C((262,61.9,297.2),F,40,3.4),C((262,148.4,345.4),F,40,5.6,n=40),C((262,-128,343),F,40,5.6,n=40),C((246,.5,271),F,40,10.8,n=48)","C((258,*FX['low']),F,40,3.4),C((262,*FX['top_in']),F,40,5.6,n=40),C((262,*FX['top_ex']),F,40,5.6,n=40),C((240,*LH),F,39,15.1,n=72),C((261.4,*LH),F,1.3,15.1,16.4,n=72)")
    rep("prism(sm([a for a in RI],2),0,244,300)","prism(sm([a for a in RI],2),0,244,300)")
    rep("c+=[C((252,a,z),F,40,3.4) for a,z in((86.4,289.5)","c+=[C((256.8,a,z),F,40,3.4) for a,z in((86.4,289.5)")
    rep("(s*(98 if s>0 else 97),312),(s*90,297),(s*87,291.5),(s*80,290.2)","(s*(98 if s>0 else 97),312),(s*92.6,302.),(s*87.5,298.4),(s*80,296.4)")
    i=s.index("    for uc in(97.9,-84.1,-266.1):c.append(prism(sm([(uc-13,270.5)");s=s[:i]+s[s.index("\n",i)+1:]
    rep("[C((x,FL-24,z),Qp,40,3.42) for x,z in ST]","[]")
    assert s.count('-356.,222.5')==1,s.count('-356.,222.5')
    s=s.replace("-356.,222.5","-366.5,222.5")
    rep("    for x in BU:\n        for s in(1,-1):c.append(C((x,s*111,334),H,40,2.75))\n","    for x,y in BI+BE:c.append(C((x,y,331.),H,40,2.75))\n")
    rep("    for s in(1,-1):c.append(C((-400,s*108,336),F,30,3.4))\n","")
    k=s.index("    c+=[C((-380,q,h),F,30,3.4) for q,h in HOR[1:]]");e=s.index("\n",k);s=s[:k]+s[e+1:]
    G2.update(BI=BI,BE=BE,PI=I_.port2());G2.update(PE=man(pe),EF=EF,EP=EP,STX=STX,STZ=STZ,UR=UR,FS=FS,FX=FX,RI=RI,TU=TU,CO=CO,LH=LH,rb=rb,deckholes=deckholes,chainroom=chainroom,CH_=chamber());exec(s,G2);c=G2['headcuts']()
    Qp=(0,1,0)
    for i in(0,3,5):c.append(C((BORE[i],EF-2,225.3),Qp,13.,6.75,n=64))
    for _,x in BS:c+=[C((x,-112,308.1),Qp,16.6,7.,n=64),C((x,-112,308.1),Qp,4.2,10.9,n=64),C((x,-107.8,308.1),Qp,1.4,8.3,7.,n=64)]
    # tensioner: milled face at q -130 below the cast wall, thread bore into the chain room, small threaded hole beside it
    mf=[(190,205),(190,219),(200,221.5),(210,231),(213,243),(221,250.5),(232,252.),(237,254.5),(246,265.5),(252.3,277.),(262,277.5),(275,277.5),(275,205)];c.append(prism([(q_,h_) for q_,h_ in((-165,200),(-130,200),(-130,300),(-165,300))],0,180,285)^M.Manifold.extrude(M.CrossSection([np.array(mf,float)]),60).rotate((90,0,0)).translate((0,-125,0)))
    c.append(prism([(-101,289.5),(44,289.5),(44,304),(-101,304)],0,205.5,252.5))
    c+=[C((TB[0],-140,TB[1]),Qp,52.,12.35,n=96),C((TB[0],-131,TB[1]),Qp,2.2,13.4,12.35,n=96),C((207.6,-140,222.8),Qp,26.,3.4,n=40),C((207.6,-130.5,222.8),Qp,1.,4.3,3.4,n=40)]
    for i,x in enumerate(c):
        b=x.bounding_box()
        if b[0]>-350 and b[3]<-318 and b[4]<-45 and b[5]>295:
            p=G2['PE'].translate((BORE[5],0,0));g=p
            for d in((4,0,0),(-4,0,0),(0,4,0),(0,-4,0),(0,0,4),(0,0,-4),(-2.9,0,-2.9),(-2.9,0,2.9),(-2.9,-2.9,0),(-2.9,2.9,0)):g=g+p.translate(d)
            c[i]=x-g;print('passage',round(x.volume()),round(c[i].volume()))
    return c
if __name__=='__main__':
    import time;t0=time.time();from sharp63 import crisp;F_='work/h463_field.stl'                                             # head463.py 0.9 : all; head463.py tools : only the exact cuts again
    if sys.argv[1:]!=['tools']:
        hh=float(sys.argv[1]) if len(sys.argv)>1 else 1.8;b,P,lo,h,n=field(hh);print('field',round(time.time()-t0),n,flush=True);m=mesh(b,lo,h,n);m=crisp(polish(m,b,lo,h,n),hh);del P;print('mesh',len(m.faces),round(time.time()-t0),flush=True)
        if hh<1.5:m=decimate(m,330000)
        m.export(F_)
    else:m=trimesh.load(F_)
    k=man(m)+lattice()+lattice_ex()+lattice_front()
    k=k-R_.recess()
    for x in R_.adds()+[R_.boss()]:k=k+x
    u_,s_=I_.ST_[-1];k=k+C(I_.pt(u_,s_,-22.),I_.DIR,21.,8.6,n=96)+C(I_.pt(u_,s_,-1.),I_.DIR,1.,8.6,8.,n=96)          # boss of the last stud stands out behind the flange (photo 1917)
    cc=cuts()
    for i,c in enumerate(cc):k=k-c
    k=k-R_.valley()
    for x in R_.tubes():k=k+x
    cc=R_.cuts()+R_.wells()+I_.cuts();print('tools',len(cc),round(time.time()-t0),flush=True)
    for i,c in enumerate(cc):
        k=k-c
        if k.status()!=M.Error.NoError:print('bad cut',i);break
    d=sorted(k.decompose(),key=lambda x:-x.volume());print([round(x.volume()/1e3,2) for x in d[:6]]);t=unman(d[0]);t.export('work/h463_raw.stl');print('head',t.is_watertight,len(t.faces),t.bounds.round(1).tolist(),round(t.volume/1e3),round(time.time()-t0),flush=True)
