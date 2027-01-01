"""Side marker (front bumper corner) and side turn signal (front fender), left side, every part on its own. mm, car axes.
Outlines measured 2026-12-29 from photos with solved cameras; insides and sockets approximate."""
import sys; sys.path.insert(0,'work/w')
from h2 import *
which=sys.argv[1:]
def smin(a,b,k=1.2): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def lines(P):   # signed distance inside a convex outline, one value per edge
    P=np.array(P,float); Q=np.roll(P,-1,0); d=Q-P; L=np.linalg.norm(d,axis=1); n=np.c_[-d[:,1],d[:,0]]/L[:,None]; c=P.mean(0)
    s=np.sign(((c-P)*n).sum(1)); n*=s[:,None]; return lambda x,z:[(x-p[0])*q[0]+(z-p[1])*q[1] for p,q in zip(P,n)]
def fine(p,s): a,b,c,d=p.bounds; return dict(X=np.arange(a-.5,c+.6,s),Z=np.arange(b-.5,d+.6,s))
class Frame:
    def __init__(s,pre,A): s.pre,s.A=pre,np.array(A,float)
    def out(s,n,k,tol=.004,multi=False):
        k=k.simplify(tol); ps=sorted(T(k).split(only_watertight=False),key=lambda q:-abs(q.volume)); L=[abs(p.volume) for p in ps]
        if len(L)>1 and not multi: print(n,'pieces',[round(v,1) for v in L[:5]])
        m=trimesh.util.concatenate([p for p in ps if abs(p.volume)>.02]) if multi else ps[0]; save(s.pre+'_'+n,None,M(m).transform(s.A))
def bulb(F,x,z,y0,L=20.5,r=5.):   # wedge bulb, tip at y0, axis into the car
    F.out('bulb_glass',turnp([(0,0),(1.7,.25),(3.3,1.2),(4.5,2.8),(r,5.2),(r,L-6),(4.6,L-4.6),(4.6,L-4.6),(3.9,L-4.6),(4.3,L-6),(r-.7,5.4),(3.9,3.4),(2.9,1.9),(1.5,1.),(0,.8)],(x,y0,z),72)+(bxm(x-4.4,x+4.4,y0+L-5,y0+L+3.6,z-1.15,z+1.15)+bxm(x-3.6,x+3.6,y0+L-5.1,y0+L-3.6,z-3.4,z+3.4)),.003)
    c=[]
    for q in (helix((x-2.6,y0+7.2,z),(1,0,0),.42,.55,5.2,.09),tube([(x-2.6,y0+7.2,z+.42),(x-2.9,y0+9.5,z),(x-1.9,y0+L-4.8,z)],.17),tube([(x+2.6,y0+7.2,z+.42),(x+2.9,y0+9.5,z),(x+1.9,y0+L-4.8,z)],.17)):
        v,f=q.tessellate(.01,.3); m=trimesh.Trimesh([p.toTuple() for p in v],f); m.merge_vertices(digits_vertex=4); m.update_faces(m.nondegenerate_faces()); c.append(M(m))
    F.out('bulb_filament',add(*c),.002,True)
    F.out('bulb_contacts',add(*[bxm(x+a-.35,x+a+.35,y0+L-1.5,y0+L+4.1,z+b*1.16-.22,z+b*1.16+.22)+bxm(x+a-.35,x+a+.35,y0+L+3.62,y0+L+4.1,z-1.4,z+1.4) for a,b in ((-2.4,1),(2.4,-1))]),.001,True)
def socket(F,x,z,yw,y0,L):   # yw: back wall of the housing; bulb seat inside, cable plug behind
    ys=y0+L-1.6; k=turnp([(0,ys+6.4),(5.4,ys+6.4),(5.4,ys),(7.3,ys),(7.3,yw+2.6),(10.6,yw+2.6),(11.2,yw+3.2),(11.2,yw+5.6),(10.6,yw+6.2),(7.2,yw+6.2),(7.2,yw+9),(0,yw+9)],(x,0,z),96)-bxm(x-4.7,x+4.7,ys-1,ys+5.6,z-1.7,z+1.7)-bxm(x-4.7,x+4.7,ys-1,ys+2.2,z-4.2,z+4.2)
    k=k+add(*[bxm(-1.9,1.9,yw-1.9,yw-.5,6.6,9.5).rotate([0,a,0]).translate([x,0,z]) for a in (0,120,240)])   # bayonet lugs
    k=k+(bxm(x-8,x+8,yw+8.8,yw+20,z-5.2,z+5.2)-bxm(x-6.6,x+6.6,yw+10.6,yw+21,z-3.8,z+3.8))+bxm(x-2.4,x+2.4,yw+11,yw+16,z+5,z+6.8)+add(*[bxm(x-1.6+a,x+1.6+a,yw+4,yw+8.6,z-10.9,z+10.9)^cyy((x,z),10.9,10.9,yw+4,yw+9) for a in (0,)])
    k=k-bxm(x-4.7,x+4.7,ys-1,ys+5.6,z-1.7,z+1.7)   # the grip bar must not fill the bulb's slot
    F.out('socket',k,.004); F.out('socket_pins',add(*[bxm(x+a-1.4,x+a+1.4,yw+9.5,yw+17.5,z-.35,z+.35) for a in (-3,3)]),.001,True)
    F.out('socket_seal',turnp([(7.4,yw+.15),(10.2,yw+.15),(10.4,yw+1.2),(10.2,yw+2.5),(7.4,yw+2.5)],(x,0,z),96),.003)
    p=bxm(x-6.4,x+6.4,yw+10.9,yw+26,z-3.6,z+3.6)+bxm(x-8,x+8,yw+20.2,yw+30,z-5.2,z+5.2)-add(*[bxm(x+a-1.8,x+a+1.8,yw+10,yw+19,z-.8,z+.8) for a in (-3,3)])-add(*[cyy((x+a,z),1.15,1.15,yw+25,yw+31) for a in (-3,3)])+bxm(x-2.2,x+2.2,yw+10.95,yw+24,z+5.25,z+6.2)*1 if 0 else (bxm(x-6.4,x+6.4,yw+10.9,yw+26,z-3.6,z+3.6)+bxm(x-8,x+8,yw+20.2,yw+30,z-5.2,z+5.2))-add(*[bxm(x+a-1.8,x+a+1.8,yw+10,yw+19,z-.8,z+.8) for a in (-3,3)])-add(*[cyy((x+a,z),1.15,1.15,yw+25,yw+31) for a in (-3,3)])
    F.out('cable_plug',p,.003)
    F.out('cable',add(*[M(tess(tube([(x+a,yw+25.3,z),(x+a,yw+36,z),(x+a+2,yw+44,z-5),(x+a*.8+6,yw+50,z-18)],1.05),.03,.3)) for a in (-3,3)]),.002,True)
# ---------------------------------------------------------------- side turn signal; local x = car Y, local y = -car X
if not which or 'signal' in which:
    F=Frame('side_repeater',[[0,-1,0,0],[1,0,0,0],[0,0,1,0]])
    XS_=lambda y,z:-(794.6-np.maximum(z-525,0)**1.45*.0435+np.where(z<525,(z-525)*-.05,0))   # skin of the front fender here (local y)
    q=lambda u,v:(411.5+(u-190)/8.9,563-(v-75)/9.05); pg=lambda L,r:rnd(Polygon([q(*p) for p in L]),r)
    GO=pg([(183,75),(835,75),(872,80),(905,103),(1052,256),(1068,285),(1050,312),(1010,331),(440,331),(375,305),(190,112)],1.6); GO=fair(GO,3.); LO_=[(208,107),(842,107),(1030,300),(1000,336),(425,336),(212,120)]; LO=pg([(208,107),(808,107),(842,112),(868,128),(1008,274),(1026,298),(1012,322),(965,334),(900,337),(520,335),(430,322),(372,292),(210,120)],1.4); LO=fair(LO,3.); fl=lines([q(*p) for p in LO_])
    def pr(x,z):   # how far the lens stands out from the skin
        d=fl(x,z); t,rr,rb,bo,fr,ft=d; m=11.2-(552.3-z)*.32; m=smin(m,3.4+t*1.02,1.); m=smin(m,3.2+rr*.62,1.); m=smin(m,2.6+bo*2.6,1.4); m=smin(m,2.6+rb*2.2,1.2); m=smin(m,2.8+fr*1.9,1.2); m=smin(m,3.+ft*2.,1.); return smin(m,2.4+edge(x,z,LO)*2.4,1.2)
    f=lambda x,z:XS_(x,z)-np.maximum(pr(x,z),2.)
    IN=sq(LO,2.); fi=lines(np.asarray(orient(Polygon([q(*p) for p in LO_])).exterior.coords)[:-1])
    def rib(x,z):   # on the inside: slanting ribs on the big face, fine upright ribs on the bevel above it, wide ones at the rear
        e=st((edge(x,z,IN)-.8)/1.2); u=((x-411.5)*.742+(z-563)*.67)*1.0; main=fl_(u,1.55,.12+.2*st((x-440)/25)); top=fl_(x,1.15,.12)*st((x-426)/8); ridge=st((552.2-z)/.5+.5); d=fl(x,z); rear=st((7.2-d[1])/.6+.5); w=fl_(u,3.1,.22); return e*((main*(1-rear)+w*rear)*ridge+top*(1-ridge)*st((d[0]-3.5)/1.))
    fl_=lambda u,p,h:h*(1-(2*((u/p)%1.)-1)**2)
    g=fine(LO,.36); k=vol(LO,f,lambda x,z:XS_(x,z)-.4,**g)-vol(IN,lambda x,z:f(x,z)+2.1+rib(x,z),-700.,**g)
    # flange that sits in the housing
    k=k+(vol(sq(LO,1.2),lambda x,z:XS_(x,z)-1.,lambda x,z:XS_(x,z)+2.2,1.,1.)-prism(sq(LO,2.6),-900,-700)); F.out('lens',k,.003)
    ga=GO.buffer(0); kk=vol(ga,lambda x,z:XS_(x,z)-np.minimum(3.2,1.1+edge(x,z,ga)*1.6),lambda x,z:XS_(x,z)-.05,.5,.5)-prism(sq(LO,-.25),-900,-700)+vol(sq(ga,.4).difference(sq(LO,3.3)),lambda x,z:XS_(x,z)-.38,lambda x,z:XS_(x,z)-.05,1,1); F.out('gasket',kk,.004)
    HO=sq(LO,2.75); yb=-772.; bx_,bz_=q(690,215); bz_=547.6
    k=vol(HO,lambda x,z:XS_(x,z)-.2,yb,1.,1.)-(vol(sq(HO,1.6),-900.,yb-1.8,1.5,1.5))            # tub
    k=k+(vol(sq(LO,1.3).difference(sq(LO,2.8)),lambda x,z:XS_(x,z)+2.3,lambda x,z:XS_(x,z)+3.9,1,1))      # seat under the lens flange
    a,b,c,d=HO.bounds
    for x0 in (c-20,): k=k+(bxm(x0,x0+6,-783,-777.6,b+1.6,d-1.6)*1 if 0 else bxm(x0,x0+1.4,-786,yb-1,b,d)^prism(sq(HO,.4),-900,-700))
    k=k-cyy((bx_,bz_),7.5,7.5,-800,-700)-add(*[bxm(-2.2,2.2,-900,-700,6,9.8).rotate([0,ang+38,0]).translate([bx_,0,bz_]) for ang in (0,120,240)])
    hook=prism(Polygon([(a+9,541),(a+15,541),(a+15,556),(a+9,556)]),yb-.5,yb+3)+bxm(a+3.,a+15,yb+3,yb+4.4,543,554); k=k+hook; F.out('housing',k,.006)
    F.out('reflector',vol(sq(HO,1.75).difference(disc((bx_,bz_),8.2)),lambda x,z:np.minimum(yb-2.0-np.minimum(((x-bx_)**2+(z-bz_)**2)/90.,6.),yb-2.),lambda x,z:np.full(np.shape(x),yb-1.85),1.,1.),.004)
    # spring clip at the rear end
    F.out('clip',m3.Manifold.batch_boolean([polyz([(c-13,yb+.1),(c-6,yb+.1),(c-1.2,yb-4.),(c+1.4,yb-9.5),(c+2.1,yb-9.2),(c-.4,yb-3.4),(c-5.6,yb+.8),(c-13,yb+.8)],541.,550.)],m3.OpType.Add),.002)
    y0=float(f(np.array(bx_),np.array(bz_)))+4.6; LB=min(23.2,yb-y0+3.4); print("bulb",F.pre,round(yb-y0,1),round(LB,1)); bulb(F,bx_,bz_,y0,LB); socket(F,bx_,bz_,yb,y0,LB)
    np.savetxt('lights/draft-3/for-car-model/side_signal_gasket_outline_yz.csv',np.asarray(GO.exterior.coords),fmt='%.2f',delimiter=',',header='y,z',comments='')
    np.savetxt('lights/draft-3/for-car-model/side_signal_hole_in_fender_yz.csv',np.asarray(HO.buffer(.8).exterior.coords),fmt='%.2f',delimiter=',',header='y,z',comments='')
# ---------------------------------------------------------------- side marker; local x runs along the bumper corner, front to rear
if not which or 'marker' in which:
    a_=np.array([704.2,-539.]); u_=np.array([83.8,140.]); LM=163.; u_=u_/np.linalg.norm(u_); n_=np.array([u_[1],-u_[0]])
    F=Frame('side_marker',[[u_[0],-n_[0],0,a_[0]-n_[0]*500],[u_[1],-n_[1],0,a_[1]-n_[1]*500],[0,0,1,0]])
    sk=PC([-10,5,20,35,50,65,80,95,110,125,140,155,170],np.array([-13.8,-10.6,-8,-5.9,-4.4,-3.4,-2.8,-2.7,-2.9,-3.5,-4.5,-5.9,-7.7])+np.interp([-10,5,20,35,50,65,80,95,110,125,140,155,170],[0,163],[9.5,4.8])); 
    S_=lambda x,z:-500-(sk(np.clip(x,-10,170))-((z-438)/18)**2*.9*np.clip(abs(z-438)/18,0,1))          # skin of the bumper (local y)
    P0=[(0,414.),(163,415.6),(163,447.8),(0,447.)]; O=rnd(Polygon(P0),3.2); d4=lines(P0)
    W=Polygon([(10.5,420.4),(152.5,421.6),(152.5,441.8),(10.5,441.)]); W=rnd(W,1.6); dw=lambda x,z:edge(x,z,W)*np.where((x>10.5)&(x<152.5)&(z>420.4+(x-10.5)*.0085)&(z<441+(x-10.5)*.0056),1,-1)
    def pr(x,z):   # rim slopes up from the edge, then a shallow window
        b,r,t,l=d4(x,z); h=smin(smin(2.2+b*.75,2.2+t*.75,.8),smin(2.2+l*.42,2.2+r*.42,.8),.8); h=smin(h,6.2,1.); return h-.9*st(dw(x,z)/1.1+.2)
    f=lambda x,z:S_(x,z)-pr(x,z); g=fine(O,.42); ribs=lambda x,z:.45*(1-(2*((z/1.55)%1.)-1)**2)
    endz=lambda x,z:st((8.8-np.minimum(d4(x,z)[3],d4(x,z)[1]))/.8)*st((edge(x,z,O)-.7)/.7)
    IN=sq(O,2.1); fr=lambda x,z:f(x,z)+endz(x,z)*ribs(x,z)
    inner=lambda x,z:f(x,z)+2.2+st((edge(x,z,W)-.6)/1.)*(dw(x,z)>0)*st((92-x)/16.)*.6*(1-(2*((x/2.05)%1.)-1)**2)
    k=vol(O,fr,lambda x,z:S_(x,z)-.35,**g)-vol(IN,inner,-300.,**g)+(vol(sq(O,1.3),lambda x,z:S_(x,z)-1.,lambda x,z:S_(x,z)+2.4,1,1)-prism(sq(O,2.8),-900,-300)); F.out('lens',k,.003)
    F.out('gasket',vol(sq(O,.35).difference(sq(O,1.25)),lambda x,z:S_(x,z)-.33,lambda x,z:S_(x,z)-.02,1,1)+0*0 if 0 else vol(sq(O,.35).difference(sq(O,1.25)),lambda x,z:S_(x,z)-.33,lambda x,z:S_(x,z)-.02,1,1),.002)
    HO=sq(O,2.95); yb=-478.; bx_,bz_=41.,431.
    k=vol(HO,lambda x,z:S_(x,z)-.2,yb,1.5,1.)-vol(sq(HO,1.6),-900.,yb-1.8,2,2)+vol(sq(O,1.4).difference(sq(O,3.)),lambda x,z:S_(x,z)+2.5,lambda x,z:S_(x,z)+4.1,1,1)
    k=k+add(*[bxm(x0,x0+1.4,yb-9,yb-1,410,452)^prism(sq(HO,.4),-900,-300) for x0 in (72,104,136)])
    k=k-cyy((bx_,bz_),7.5,7.5,-520,-400)-add(*[bxm(-2.2,2.2,-600,-300,6,9.8).rotate([0,ang+38,0]).translate([bx_,0,bz_]) for ang in (0,120,240)])
    k=k+bxm(6,14,yb-.5,yb+3,424,438)+bxm(-3,14,yb+3,yb+4.4,426,436); F.out('housing',k,.006)
    F.out('reflector',vol(sq(HO,1.75).difference(disc((bx_,bz_),8.2)),lambda x,z:yb-2.-np.minimum(((x-bx_)**2+(z-bz_)**2)/110.,5.),lambda x,z:np.full(np.shape(x),yb-1.85),1.2,1.),.004)
    c=160.; F.out('clip',polyz([(c-14,yb+.1),(c-6,yb+.1),(c-1.,yb-5.),(c+1.6,yb-12),(c+2.3,yb-11.8),(c-.2,yb-4.4),(c-5.6,yb+.8),(c-14,yb+.8)],425.,437.),.002)
    y0=float(f(np.array(bx_),np.array(bz_)))+4.4; LB=min(23.2,yb-y0+3.4); print("bulb",F.pre,round(yb-y0,1),round(LB,1)); bulb(F,bx_,bz_,y0,LB); socket(F,bx_,bz_,yb,y0,LB)
    P=lambda pg,o:np.array([[*(a_+u_*x-n_*(-1)*0+n_*float(-S_(np.array(x),np.array(z))-500)),z] for x,z in np.asarray(pg.exterior.coords)])
    D='lights/draft-3/for-car-model/'; np.savetxt(D+'side_marker_outline.csv',P(O,0),fmt='%.2f',delimiter=',',header='x,y,z',comments=''); np.savetxt(D+'side_marker_hole_in_bumper.csv',P(HO.buffer(.8),0),fmt='%.2f',delimiter=',',header='x,y,z',comments='')
