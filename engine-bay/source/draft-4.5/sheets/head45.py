"""cylinder head of the S52 after photos 1 and 2 of the taken-apart engine (cameras: fr123.py). Coordinates u forward, q to the intake side, h up the bores.
Read off the photos: intake flange, ports and studs, wall with its rib pattern, thermostat flange (front plane u 269.5), rim for the timing cover (u 283.5), duct
for the coolant, camshaft sensor seat, rear edge. Not in any photo: exhaust side (kept to the manifold of the scan) and the inside."""
import sys;sys.path[:0]=['project/w/cad3/sheets','work']
from block45 import *
from block45 import C
HB=212.8;HT=351.4;VT=np.radians(19);VQ,VH=19.27,219.66;CQ,CH=61.5,342.3
FL=82.2;PH_=268.2                                                              # intake flange and port height
EF=-100.;EP=262.                                                             # exhaust flange as on the scanned manifold
TH=(72.2,251.5)                                                                # thermostat bore
SI=[(85.6,HB),(85.6,231.4),(FL,233),(FL,290.5),(88,292),(96,299),(115.5,337),(118,341),(118,353)]
SE=[(-118,353),(-118,342),(-112,332),(-94,300),(-94,227),(-86,HB)]
RO=[(166,353),(158,341),(146,333.5),(124,307),(113.4,303.6),(88,293.5),(70,293),(62,290.4),(55,293),(14,293.5),(8.4,283.6),(1,284),(-3,294.5),(-46,294.2),(-53,287.5),(-62,289),(-81,292),(-94,294),(-105,295),(-127,340),(-134,353)]
RI=[(128.5,360),(128,331),(97,311.5),(78,304.4),(49,303.4),(-41,303.4),(-62,299.8),(-80,308),(-107,332),(-110.5,360)]
TF=[(37.1,281),(40.6,218),(46,HB),(152,HB),(159,219),(158.5,241),(153,247),(153,265.5),(139,266),(112,263.5),(103,272),(97.4,282),(91,297),(80,297.5),(64.6,291),(52,296.4),(39.5,293)]
PS=[(115.6,257.5),(145,245.7),(143.5,221.5),(132,219.4),(114,220.2)]
BU=[166.8,-15.5,-196.2,-363.];ST=[(187.5,273.5),(98,256.5),(6.5,278.5),(-84,256.5),(-175,278.5),(-266,256.5),(-357.5,272.5)]
FS=[(115.9,312.9),(5.3,290.5),(-53.9,294.8),(-97.,304.)]                      # studs of the timing cover
CSA=np.array((0,.863,-.506));CSF=np.array((229.4,127.,305.6));CSS=np.array((219.,133.2,314.6))
def field(h=1.2):
    P,lo,n=grid((-394,-138,HB-3),(287,170,356),h);u,q,z=P[...,0],P[...,1],P[...,2];Q,Z=q[0],z[0];U=u[:,0,0];big_=np.broadcast_to
    ip=lambda pts:inpoly(Q,Z,pts).astype('f4')[None];ex=lambda d,u0,u1,r=1.8:smax(big_(d,u.shape),big_(np.maximum(u0-U,U-u1)[:,None,None],u.shape),r).astype('f4')
    rear=-361.-np.clip(z-287,0,None)*.33
    s=gaussian_filter(inpoly(Q,Z,SI+SE),1./h).astype('f4')[None]
    b=np.maximum(big_(s,u.shape),np.maximum(rear-u,u-258)).astype('f4')
    # rib pattern on the two leaning walls, columns under the cover bolts
    for sg in(1,-1):
        for c in BU:
            b=smin(b,seg(P,(c,sg*107,346),(c-1.5,sg*90,300),13.,6.),5.);b=smin(b,np.maximum(np.maximum(np.hypot(u-c,q-sg*111)-13.5,np.abs(z-346.5)-6),z-HT-1),2.5)
    # box of the chains, rim for the timing cover, web between rim and thermostat flange
    CB=[(88,HB),(88,262),(100,285),(114,300),(123,330),(128,353),(-129,353),(-122,332),(-106,293),(-103,262),(-103,HB)]
    b=smin(b,ex(ip(CB),186,259),5.);b=smin(b,ex(ip(RO),262,286.),2.);b=smin(b,ex(ip(CB[2:9]),250,276),3.)
    W_=[(80,297),(113,304),(146,334),(158,341),(150,325),(127,266),(105,258)];b=smin(b,ex(ip(W_),250,269.),1.5)
    b=smin(b,ex(ip(TF),255,269.5),2.);b=smin(b,np.maximum(np.maximum(np.hypot(q-TH[0],z-TH[1])-37.5,np.abs(u-228)-34),HB-z),4.)
    # duct for the coolant from the thermostat housing down into the timing case
    PL=[(269.5,96),(269.5,159),(258,159.5),(238,156),(214,145.5),(193,128),(177,109),(168,96),(164,80),(230,70)]
    pl=inpoly(u[:,:,0],q[:,:,0],sm(PL,16,8)).astype('f4')[:,:,None];roof=z-243-27*np.clip(-pl/46,0,1)**1.5;b=smin(b,smax(big_(pl,u.shape),roof,5.),3.);b=smin(b,np.maximum(np.abs(big_(pl,u.shape)+.6)-2.,np.abs(z-239.)-2.),1.2)
    fr=np.hypot(np.maximum(np.maximum(u-175,-336-u),0),np.maximum(np.abs(z-261.7)-.5,0))-28.2;b=smin(b,np.maximum(fr,np.maximum(q-(FL+1.4),60-q)),.6)       # raised face of the intake flange, round at the front
    # bosses: copper lined pilots of the timing cover, studs, oil hole, ribs in front
    for a,c,r,u0 in((148.4,345.4,10.5,252),(-128,343,10.5,252),(115.9,312.9,8.4,256),(5.3,290.5,7.6,256),(-53.9,294.8,7.6,256),(-97,304,8.4,256),(61.9,297.2,7,262),(.5,271.,15.5,252)):
        b=smin(b,np.maximum(np.hypot(q-a,z-c)-r,np.maximum(u0-u,u-(283.5 if a!=.5 else 272))),2.)
    b=smin(b,np.maximum(np.hypot(u-257,q+57)-9.5,np.maximum(z-262,HB-z)),3.)
    # camshaft sensor seat on the left
    r=P-CSF;t=r@CSA.astype('f4');perp=np.sqrt(np.maximum((r*r).sum(-1)-t*t,0));b=smin(b,np.maximum(perp-13.,np.maximum(t,-34-t)),3.);r2=P-CSS;t2=r2@CSA.astype('f4');b=smin(b,np.maximum(np.sqrt(np.maximum((r2*r2).sum(-1)-t2*t2,0))-7.,np.maximum(t2,-24-t2)),4.)
    # rear corner bosses, bosses under the flange, pads of the exhaust ports
    for sg in(1,-1):b=smin(b,np.maximum(np.hypot(q-sg*108,z-336)-9.4,np.maximum(-390.5-u,u+360)),3.)
    for a,c,r_,q1 in((114.4,227.6,12.,91),(24.5,222.5,10.,90.5),(-38.,217.,6.6,91)):b=smin(b,np.maximum(np.hypot(u-a,z-c)-r_,np.maximum(q-q1,60-q)),2.)
    for uc in BORE:
        b=smin(b,np.maximum(np.maximum(np.hypot(np.maximum(np.abs(u-uc)-8,0),z-EP)-19.5,q+70),EF+6-q),5.);d=np.maximum(np.maximum(np.abs(u-uc)*.8+np.abs(z-EP)*0-32,np.abs(z-EP)-0*q-23.5),np.maximum(EF-q,q+90))
        for a,c in((-31,21),(31,-21)):b=smin(b,np.maximum(np.hypot(u-uc-a,z-EP-c)-9.6,np.maximum(EF-q,q+70)),4.)
        b=smin(b,np.maximum(np.hypot(np.maximum(np.abs(u-uc)-9,0),np.maximum(np.abs(z-EP)-3,0))-21.5,np.maximum(EF-q,q+86)),3.)
    return b,P,lo,h,n
def ribs(o,ex,ey,zone,x0,y0,p,sl,wd,ht):
    """crossed ribs on a flat wall: o origin, ex/ey directions in the wall, zone polygons, one crossing at (x0,y0), pitch p along ex, slope sl"""
    ex,ey=np.array(ex,float),np.array(ey,float);en=np.cross(ex,ey);en/=np.linalg.norm(en);Z_=M.CrossSection(zone[0]);lo=np.min([np.min(q,0) for q in zone[0]],0);hi=np.max([np.max(q,0) for q in zone[0]],0)
    for q in zone[1]:Z_=Z_-q
    L=None;w=wd/2*np.hypot(1,sl)/sl;H_=hi[1]-lo[1]+4;yc=lo[1]-2
    for s in(1,-1):
        for i in range(-90,91):
            x=x0+i*p+s*(yc-y0)/sl
            if x<lo[0]-H_/sl-5 or x>hi[0]+H_/sl+5:continue
            q=np.array([(x-w,yc),(x+w,yc),(x+w+s*H_/sl,yc+H_),(x-w+s*H_/sl,yc+H_)]);k=M.CrossSection([q]);L=k if L is None else L+k
    L=L^Z_;T=np.c_[ex,ey,en,np.array(o,float)];return M.Manifold.extrude(L,ht*.6+2).translate((0,0,-2)).transform(T)+M.Manifold.extrude(L.offset(-.35,M.JoinType.Miter),ht+2).translate((0,0,-2)).transform(T)
def lattice():
    P2=lambda *p:[np.array(q if np.sum(np.array(q)[:,0]*np.roll(np.array(q)[:,1],-1)-np.roll(np.array(q)[:,0],-1)*np.array(q)[:,1])>0 else q[::-1],float) for q in p]
    # intake wall, x = -u, y along the wall from the ledge up. Fields and gaps as in the flattened photo
    Z_=P2([(-158,0),(-66,0),(-77,21),(-77,27.5),(-158,27.5)],[(-46,0),(-29,0),(-29,27.5),(-58,27.5),(-58,22)],[(27,0),(112,0),(107,27.5),(27,27.5)],[(137,0),(147,0),(152,14),(152,27.5),(122,27.5),(122,19)],[(208,0),(290,0),(287,27.5),(208,27.5)],[(311,0),(349,0),(349,27.5),(307,27.5)])
    o=(0,96.,299.);ey=(0,16.5/41.4,38/41.4);ey=(0,19.5/42.7,38/42.7);k=ribs(o,(-1,0,0),ey,(Z_,[]),-145.5,27.8,11.,1.27,2.1,1.25)
    V=P2([(-158,27.5),(-128,27.5),(-128,38),(-158,38)],[(-110,27.5),(-29,27.5),(-29,38),(-110,38)],[(-9.6,27.5),(5,27.5),(5,38),(-9.6,38)],[(27,27.5),(187,27.5),(187,38),(27,38)],[(208,27.5),(349,27.5),(349,38),(208,38)])
    k=k+ribs(o,(-1,0,0),ey,(V,[]),-145.5,27.8,11.,1.85,2.1,1.1)
    for a,b in((-127,-111),(-28,-10)):k=k+M.Manifold.extrude(M.CrossSection([sm([(a,31),(b,31),(b,44.5),(a,44.5)],1.5)]),3.).translate((0,0,-2)).transform(np.c_[(-1,0,0),ey,np.cross((-1,0,0),ey),o])
    c=lambda q,h,r:M.CrossSection.circle(r,64).translate((q,h))
    F_=P2([(-43,215),(40,215),(40,288),(-14,288),(-43,262)]);return k+ribs((258.9,0,0),(0,1,0),(0,0,1),(F_,[c(.5,271,18.5),c(TH[0],TH[1],38.5),M.CrossSection(P2([(38,280),(46,212),(60,212),(60,300),(38,300)]))]),6.,240.,12.5,1.2,2.2,1.7)
def port(intake,h=.9):
    """one port as a closed body: mouth, fork, two throats down to the valve seats. Centered on u = 0"""
    s=1 if intake else -1;P,lo,n=grid((-34,-6 if intake else -118,206),(34,104 if intake else 6,292),h);u,q,z=P[...,0],P[...,1],P[...,2]
    if intake:
        t=np.clip((q-46)/38,0,1);d=np.hypot(np.maximum(np.abs(u)-15.6,0),z-(256.5+11.7*t))-(12.7);b=np.maximum(d,46-q);p1=np.array((17.,50,256.))
    else:
        t=np.clip((-q-44)/40,0,1);k=np.hypot(np.maximum(np.abs(u)-7.5,0),np.maximum(np.abs(z-(255+7*t))-3.,0))-12.;b=np.maximum(k,q+44);p1=np.array((15.,-46,255.))
    for sg in(1,-1):
        a=np.array((sg*p1[0],p1[1],p1[2]));v=np.array((sg*18.6,s*VQ,VH));dv=np.array((0,s*np.sin(VT),np.cos(VT)));m=v+dv*17;r=12.4 if intake else 11.4
        e=smin(seg(P,a,m,r),seg(P,m,v+dv*3,r+.4,14.4 if intake else 13.2),6.);b=smin(b,e,7.)
    m=mesh(b,lo,h,n);return man(decimate(polish(m,b,lo,h,n),7000))
def headcuts():
    c=[];H=(0,0,1);F=(1,0,0);Qp=(0,1,0);bx=lambda a,b:M.Manifold.cube([float(y-x) for x,y in zip(a,b)]).translate([float(x) for x in a])
    c+=[bx((-450,-200,HB-60),(320,200,HB)),bx((-450,-200,HT),(320,200,HT+60)),bx((283.5,-200,150),(360,250,420)),bx((FL*0-420,FL,233.4),(203,FL+1.2,289.8)) if 0 else bx((-420,170,150),(320,260,420))]
    pi,pe=port(True),port(False)
    for uc in BORE:
        c+=[pi.translate((uc,0,0)),pe.translate((uc,0,0))]
        for sd,rv in((1,16.9),(-1,15.65)):
            dv=np.array((0,sd*np.sin(VT),np.cos(VT)))
            for du in(-18.6,18.6):
                p=np.array((uc+du,sd*VQ,VH));c+=[C(p-dv*12,dv,13.6,rv+.15,n=64),C(p+dv*1.5,dv,8.,rv-.3,n=64),C(p+dv*18,dv,50,5.55,n=40),C(p+dv*60,dv,70,16.9,n=72)]
        ch=M.CrossSection([[(0,0),(43,0),(41,3),(30,10),(12,14),(0,14)]]).revolve(96).translate((uc,0,212.));c+=[ch,C((uc,0,222),H,22,6.6),C((uc,0,243),H,30,11.2),C((uc,0,262.6),H,120,11.2)]
        c+=[C((uc+a,EF-2,EP+b),Qp,26,3.6) for a,b in((-31,21),(31,-21))]
    # trough on each side for the bearing ledges, room for the chains with its open front
    # trough on each side with the leaning seat of the bearing ledge, gutter for the oil outside it, ridge with the spark plug wells in the middle
    Sn,Cs=np.sin(VT),np.cos(VT);PS_=lambda s,a,b:(s*(CQ-(40.-b)*Sn-a*Cs),CH-(40.-b)*Cs+a*Sn)
    for s in(1,-1):
        g=[PS_(s,30.4,0),PS_(s,30.4,3),(s*19.4,HT+6),(s*(110.5 if s>0 else 109),HT+6),(s*(108.5 if s>0 else 106),337),(s*(98 if s>0 else 97),312),(s*90,297),(s*87,291.5),(s*80,290.2),PS_(s,-28.4,-2.4),PS_(s,-28.4,0)];c.append(prism(sm(g,1.6),0,-356.,222.5))
    c+=[prism(sm([(27,200),(27,294),(42,303.5),(92,311),(113,331),(118,362),(-119,362),(-113,331),(-99,300),(-97,262),(-97,200)],4),0,204.5,247),prism(sm([a for a in RI],2),0,244,300)]
    for s in(1,-1):c.append(C((238,s*61.5,342.3),F,18.5,53.2,n=110))                                                             # room for the camshaft chain under both sprockets
    c.append(C((224,-61.5,342.3),F,15,52.,n=110))
    # thermostat, coolant passage and its opening above the timing case
    c+=[C((222,*TH),F,60,31.2,n=110),C((264,*TH),F,20,33.6,n=110),C((222-9,*TH),F,9.1,20,31.2,n=110)]
    c.append(prism(sm(PS,4),0,243,290));c.append(prism(sm([(105,234),(141,232),(141,219),(119,218.5),(118,209),(105,209)],3),0,216,250));c.append(prism(sm([(216,70),(247,70),(247,117),(216,117)],5),2,HB-4,215.6))
    # head bolts, studs, small holes
    for x in BP:
        for s in(1,-1):c+=[C((x,s*43.5,HB-5),H,160,5.6),C((x,s*43.5,290.),H,70,9.6)]
    for i in range(5):c.append(C((97.9-91*i,-61,HB-5),H,95,6.8))
    c+=[C((-333,-58,HB-4),H,92,10.6),C((-333.5,56,HB-4),H,14,9.)]
    for x,q,r in((178.4,53,3.3),(-74.6,52,3.3),(-358.6,-25.5,3.)):c.append(C((x,q,HB-4),H,24,r))
    for b in BORE:c+=[C((b+d,q,HB-4),H,16,1.9,n=20) for d in(-27,27) for q in(50.5,-47.5)]
    c+=[C((x,FL-24,z),Qp,40,3.42) for x,z in ST]+[C((264,a,z),F,40,3.42) for a,z in FS]+[C((262,61.9,297.2),F,40,3.4),C((262,148.4,345.4),F,40,5.6,n=40),C((262,-128,343),F,40,5.6,n=40),C((246,.5,271),F,40,10.8,n=48)]
    c+=[C((252,a,z),F,40,3.4) for a,z in((86.4,289.5),(43.7,291.2),(48.4,219.1),(98.5,219.4),(146.3,259.))]
    for uc in(97.9,-84.1,-266.1):c.append(prism(sm([(uc-13,270.5),(uc+13,270.5),(uc+12,300),(uc-12,300)],2.5),1,FL-9,FL+4))                       # recessed squares between the ports
    for x in BU:
        for s in(1,-1):c.append(C((x,s*111,334),H,40,2.75))
    c+=[C((114.4,70,227.6),Qp,40,6.05),C((24.5,70,222.5),Qp,40,6.05),C((-38,72,217.),Qp,40,2.6)]
    c+=[C(CSF-CSA*70,CSA,90,8.85),C(CSS-CSA*18,CSA,40,2.96)]
    for s in(1,-1):c.append(C((-400,s*108,336),F,30,3.4))
    c+=[C((-380,q,h),F,30,3.4) for q,h in HOR[1:]]+[C((-380,*HOR[0]),F,60,8.6)]                                                                 # heater outlet on the rear face
    return c
HOR=[(38.,262.),(36.,276.4),(40.,247.6)]                                    # small elbow of photo 4: its two screws stand about 29 mm apart
if __name__=='__main__':
    import time;t0=time.time();hh=float(sys.argv[1]) if len(sys.argv)>1 else 1.8
    b,P,lo,h,n=field(hh);print('field',round(time.time()-t0),n,flush=True);m=mesh(b,lo,h,n);m=polish(m,b,lo,h,n);del P;print('mesh',len(m.faces),round(time.time()-t0),flush=True)
    if hh<1.5:m=decimate(m,260000)
    k=man(m)+lattice()
    for c in headcuts():
        k=k-c
        if k.status()!=M.Error.NoError:print('bad cut');break
    d=sorted(k.decompose(),key=lambda x:-x.volume());print([round(x.volume()/1e3,2) for x in d[:6]]);t=unman(d[0]);t.export('work/head_loc.stl');print('head',t.is_watertight,len(t.faces),t.bounds.round(1).tolist(),round(t.volume/1e3),round(time.time()-t0),flush=True)
    if hh<1.5:save(tocar(t),'cylinder-head',19400,fine=110000);print(round(time.time()-t0))
