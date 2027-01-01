"""cover, painted cover floor, beam lenses, turn signal lens and reflector, reflector, front housing"""
from h2 import *
which=sys.argv[1:]; want=lambda n:not which or n in which
W=2.4; IN=sq(L0,W)
def teeth(p,h,floor):   # sawtooth strips along x just inside the outline
    pass
if want('cover'):
    a,b,c,d=L0.bounds; back=lambda x,z:F(x,z)+DEPTH(x,z)
    solid=vol(L0,F,back,2.,2.)-roundcut(L0,F,2.2); hole=vol(IN,lambda x,z:F(x,z)+2.6,-200.,2.,2.); raw=solid-hole; shell=slope(raw)
    low=lambda x:np.interp(x,[286,640,668,690,703,722],[517.5,517.5,522,538,560,592])
    fp=Polygon([(262,490),(262,517.5),*[(x,float(low(x))) for x in range(268,723,4)],(730,490)]); fl_=fp.intersection(L0).difference(IN)
    # the diagonal inner side is clear, the floor is painted
    cut=prism(fl_.buffer(.02),-900,-150)-vol(L0.buffer(3),-900.,lambda x,z:F(x,z)+3.2,3.,3.); paint=prism(fl_.buffer(.06),-900,-150)-vol(L0.buffer(3),-900.,lambda x,z:F(x,z)+3.15,3.,3.)   # the paint reaches 0.05 into the clear plastic, so the joint shows as one clean line
    X=np.arange(300,684,1.7); zf=np.array([IN.intersection(LineString([(x,400),(x,560)])).bounds[1] for x in X]); rib=[]
    for x,z in zip(X,zf): rib.append(bxm(x-.42,x+.42,float(F(x,z))+4.,float(F(x,z)+DEPTH(x,z))-4,z-.3,z+.38))
    side_=Polygon([(255,517.3),(285,517.3),(347,582),(347,640),(250,640)]).intersection(L0).difference(sq(L0,2.45)); fr_=lambda g:vol(L0.buffer(3),-900.,lambda x,z:F(x,z)+g,3.,3.)   # the sloping inner side is plain and black behind the front face
    sp=slope(raw^(prism(side_.buffer(.05),-900,-150)-fr_(3.15))); sc=slope(raw-(prism(side_,-900,-150)-fr_(3.2)))
    floor=(shell^paint)+sp+(add(*rib)-m3.Manifold.batch_boolean([],m3.OpType.Add) if 0 else add(*rib)); out('headlight_cover_floor',floor,.003)
    # two bands of fine ribs along the roof and down the sloping inner side: each band is one sweep, its ends run out smoothly and follow the front face
    P,N,_=loop(IN,.35); keep=(P[:,1]>579)&(P[:,0]>347.6)&(P[:,0]<706); i=np.where(keep)[0]; g_=np.where(np.diff(i)>1)[0]; i=np.r_[i[g_[0]+1:],i[:g_[0]+1]] if len(g_) else i; P,N=P[i],N[i]
    from scipy.ndimage import gaussian_filter1d as g1
    N=np.c_[g1(N[:,0],8,mode='nearest'),g1(N[:,1],8,mode='nearest')]; N/=np.linalg.norm(N,axis=1)[:,None]; t=np.arange(len(P))*.35; e=np.clip(np.minimum(t,t[-1]-t)/2.,0,1); hh=(1-np.abs(2*((t/2.1)%1.)-1))**.85*e; y=F(P[:,0],P[:,1]); D=DEPTH(P[:,0],P[:,1]); R=[]
    Y0=lambda x,z:F(x,z)+2.6; PO,NO,_=loop(L0,.35); W_=2.4+.03
    A,B=[],[]; dc=np.minimum(DC(P[:,0]),D-9); dm=np.minimum(DM(P[:,0]),dc-3.6); BD=[(3.2,dm-.45,0),(dm+.45,dc-.9,1),(dc+.9,D-1.6,1)]; up_=st((P[:,0]-359)/3.)[:,None]
    for a_,b_,w_ in BD:                                      # three bands of ribs, one on each slope; the fold, the crease and the rear edge stay plain and catch the light
        for s_ in (0,.03,.08,.2,.4,.6,.8,.92,.97,1.):
            q=y+a_*(1-s_)+b_*s_; k=math.sin(min(1.,min(s_,1-s_)/.08)*math.pi/2); I=P-N*(W_-.35); O=P-N*(W_-.03+(.8*hh*k)[:,None]*(up_ if w_ else 1)); A.append(np.c_[I[:,0],q,I[:,1]]); B.append(np.c_[O[:,0],q,O[:,1]])
    rib_=slope(grid((np.array(A),np.array(B))),1.6)
    zone=Polygon([(347,582)]+[(x_,z_) for x_,z_ in ((347,640),(730,640),(730,612),(712,596))]+[(690,590),(400,590)]).difference(sq(L0,2.45)); bk=slope(vol(zone.intersection(L0.buffer(3)),Y0,-200.,2.,2.))
    roof=(shell^bk)+rib_; out('headlight_cover_roof',roof,.002)
    out('headlight_cover',(sc-cut)-slope(vol(zone.intersection(L0.buffer(3)).buffer(.02),lambda x,z:Y0(x,z)-.05,-200.,2.,2.)),.002)
def fl(x,p,h,x0=0): u=((x-x0)/p)%1.; return h*(1-(2*u-1)**2)
S=-1 if RIGHT else 1   # low beam pattern faces the same way on both sides of the car: turned round for the right lamp, which is drawn on the left
def low_pat(x,z):   # x, z on the lens; read off the photos of both lamps of one car
    u=(x-LC[0])*S; v=z-LC[1]
    h=np.where(v>25,np.where(u>-28,fl(u,2.6,.62),.0),0.)                                  # fine ribs along the top
    h=np.where((v>4)&(v<=25)&(abs(u+7)<=26),fl(u+7,5.2,.95),h)                              # over the bulb
    h=np.where((v<=4)&(v>-5)&(abs(u+7)<=26),fl(u+7,5.2,.75),h); h=np.where((v<=-5)&(v>-15)&(abs(u+7)<=26),fl(u,2.6,.62),h)
    h=np.where((v<=4)&(u<=-33),fl(u,2.6,.68),h); h=np.where((v<=-15)&(u>-33)&(u<=20),fl(u,2.6,.5),h)   # ribbed block below on one side
    fan=u-(v+4)*.10*np.clip((u-20)/30,0,1); h=np.where((v<=25-.27*(u-20)*0)&(u>19),fl(fan,9.8,.36),h); return h
def high_pat(x,z):
    u=x-HC[0]; v=z-HC[1]
    h=np.where(v>18.5,np.where(u>14,fl(u,5.7,1.),np.where(u<-24,fl(u,5.,.85),fl(u,4.,.4))),0.)
    h=np.where((v<=18.5)&(v>=-3)&(abs(u)<=16.5),fl(u,5.5,1.05),h)                                      # tall flutes over the bulb
    w=np.where(abs(u+0)<17,fl(u,4.,.42),fl(u,6.3,.95)); h=np.where((v<-23)&(u>-39.5)&(u<42.5),w,h); return h
def beam(n,c,r,yf,pat):
    ang=math.radians(14); ZB=ZBL if 'low' in n else ZBH; cut=lambda g:sbox(0,ZB+g,900,ZT-g); dome=lambda x,z:np.maximum(yf+((x-c[0])**2+(z-c[1])**2)/(2*430.),F(x,z)+4.); L=70.
    outer=cyy(c,r+.6,r+.6+L*math.tan(ang),yf-1,yf-1+L)^vol(disc(c,r+22).intersection(cut(0)).intersection(sq(L0,3.8)),dome,lambda x,z:YB(x,z)+4.2)
    inner=cyy(c,r-1.6,r-1.6+L*math.tan(ang),yf-1,yf-1+L)^vol(disc(c,r+22).intersection(cut(2.)).intersection(sq(L0,5.8)),lambda x,z:dome(x,z)+2.2,-300.,3,3)
    X=np.arange(c[0]-r-2,c[0]+r+2.1,.55); Z=np.unique(np.round(np.r_[np.arange(ZB-1,ZT+1.6,.8),*[[c[1]+q-.02,c[1]+q+.02] for q in ((25,4,-5,-15) if 'low' in n else (18.5,-3,-23))]],3))
    rim=lambda x,z:st((r-1.2-np.hypot(x-c[0],z-c[1]))/2.2)*st((ZT-1.6-z)/1.8)*st((z-ZB-1.6)/1.8)
    sg=S if 'low' in n else 1; X=np.unique(np.round(np.r_[np.arange(c[0]-r-2,c[0]+r+2.1,.45),*[[c[0]+sg*q-.02,c[0]+sg*q+.02] for q in ((-33,-28,19,20) if 'low' in n else (-39.5,-24,-17,-16.5,14,16.5,17,42.5))]],3))
    opt=vol(disc(c,r-1.2).intersection(cut(1.6)).intersection(sq(L0,5.4)),lambda x,z:dome(x,z)+2.,lambda x,z:dome(x,z)+2.2+pat(x,z)*rim(x,z),X=X,Z=Z)
    lip=disc(c,r+12.).intersection(sbox(0,ZB-4,900,ZT+2.5)).intersection(sq(L0,3.8)).difference(WT.buffer(1.4)); hol=vol(lip,lambda x,z:YB(x,z)+2.4,lambda x,z:YB(x,z)+4.2,2.,2.)-inner
    hol=hol-(cyy(c,r-1.6,r-1.6+L*math.tan(ang),yf-1,yf-1+L)^vol(disc(c,r+22).intersection(cut(2.)).intersection(sq(L0,5.8)),-900.,-300.,3,3)); out(n,outer-inner+opt+hol,.004)
    if RIGHT: return
    # bright lining of the side wall, where it stands clear of the black surround
    t_=math.tan(ang); r2=r-1.75; a_=cyy(c,r2,r2+L*t_,yf-1,yf-1+L)-cyy(c,r2-.8,r2-.8+L*t_,yf-1.01,yf-1+L+.01); reg=disc(c,r+20).intersection(sq(L0,6.8)).intersection(sbox(0,ZB+3.,900,ZT-3.)); a_=a_^vol(reg,lambda x,z:dome(x,z)+4.2,lambda x,z:np.maximum(dome(x,z)+4.6,YB(x,z)+3.),1.5,1.5); a_=a_^bxm(c[0]+4,c[0]+99,-900,-200,0,900); out('headlight_beam_ring'+('_low' if 'low' in n else '_high'),a_,.004)
if want('beam_low'): beam('headlight_beam_lens_low'+('_right' if RIGHT else ''),LC,RL,YL0,low_pat)
if want('beam_high'): beam('headlight_beam_lens_high',HC,RH,YH0,high_pat)
if want('turn_lens'):
    P_,B_=2.3,9.9; z0=WT.bounds[1]
    def pt(x,z): u=((z-z0)/B_)%1.; v=((x-600)/P_)%1.; return 2.2+1.5*np.where(u<.86,.15+.85*u/.86,1-(u-.86)/.14*.85)+1.0*(1-(2*v-1)**2)*st((u-.02)/.06)*st((.56-u)/.06)
    a,b,c,d=WT.bounds; X=np.arange(a-1,c+1.01,P_/5); Z=np.concatenate([z0+B_*(k+np.array([0,.02,.05,.08,.3,.5,.53,.56,.7,.86])) for k in range(-1,11)]); Z=Z[(Z>b-3)&(Z<d+B_)]
    k=vol(WT,TF,lambda x,z:TF(x,z)+2.2+(pt(x,z)-2.2)*st((edge(x,z,WT)-.3)/1.6),X=X,Z=Z)+(vol(WT,TF,lambda x,z:TF(x,z)+13.,2,2)-prism(sq(WT,2.),-900,-150))
    out('headlight_turn_lens',k-roundcut(WT,TF,.9,.5,6),.004)
if want('turn_reflector'):
    TR=sq(WT,.6); yr=lambda x,z:np.maximum(TF(x,z)+13.4,np.minimum(YW(x)-4.5,-374-((x-TB[0])**2+(z-TB[1])**2)/46.))
    k=(vol(TR,yr,lambda x,z:yr(x,z)+1.7)+(vol(TR,lambda x,z:TF(x,z)+13.4,lambda x,z:yr(x,z)+1.7,2,2)-prism(sq(TR,1.6),-900,-150)))-cyy(TB,12.5,12.5,-500,-300)
    # three posts that take the screws from behind
    for x,z in SCREW: k=k+(cyy((x,z),4.2,4.2,float(yr(x,z))+.6,float(YW(x))-.4)-cyy((x,z),1.3,1.3,float(yr(x,z))+3,-200))
    out('headlight_turn_reflector',k)
if want('reflector'):
    ph=lambda x,z:YHV-((x-HC[0])**2+(z-HC[1])**2)/(4*FH); pl=lambda x,z:YLV-((x-LC[0])**2+(z-LC[1])**2)/(4*FL_)
    br=lambda x,z:SB(x)+8.; inH=lambda x,z:np.hypot(x-HC[0],z-HC[1])<RH; inL=lambda x,z:np.hypot(x-LC[0],z-LC[1])<RL
    s=lambda x,z:np.where(inH(x,z),np.maximum(ph(x,z),-535.),np.where(inL(x,z),np.maximum(pl(x,z),-471.5),br(x,z)))
    dh=rnd(disc(HC,RH-.5).intersection(sbox(0,ZBH+3.4,900,ZT-3.)).intersection(sq(L0,6.4)),2.); dl=rnd(disc(LC,RL-.5).intersection(sbox(0,ZBL+3.4,900,ZT-3.)).intersection(sq(L0,6.4)),2.)
    sh=lambda x,z:np.maximum(ph(x,z),-535.); sl_=lambda x,z:np.maximum(pl(x,z),-471.5); k=vol(dh,sh,lambda x,z:sh(x,z)+2.,1.1,1.1)+vol(dl,sl_,lambda x,z:sl_(x,z)+2.,1.1,1.1); front=vol(dh,-900.,lambda x,z:sh(x,z)+1.,1.1,1.1)+vol(dl,-900.,lambda x,z:sl_(x,z)+1.,1.1,1.1); pol=dl
    # web behind the black surround that joins the two bowls
    wb=rnd(sbox(405,528,515,602),4.); k=k+(vol(wb,lambda x,z:br(x,z),lambda x,z:br(x,z)+np.interp(x,[448,456,472,480],[2.2,5,5,2.2]),1.1,1.1)-front)
    k=k-cyy(HC,11.4,11.4,-600,-300)-cyy(LC,11.4,11.4,-600,-300)
    ox,oz=ADJ['outer'][:2]; k=k+(bxm(579,595.5,-471,-440,oz-8,oz+7.6)-vol(pol,-900.,lambda x,z:s(x,z)+1.,2,2))+bxm(579,ox+4,-443,-440,oz-8,oz+7.6)
    for n,(x,z,yb,ye) in ADJ.items():   # clips for the white ball sockets
        y0=float(s(np.array(x),np.array(z))); y0=-443. if n=='outer' else y0; k=k+(cyy((x,z),8.2,8.2,y0+.5,yb-1.)-cyy((x,z),6.9,6.9,y0+2.5,yb+1)-bxm(x-1.2,x+1.2,y0+6,yb+1,z-12,z+12))
    for c,yv,f in ((HC,YHV,FH),(LC,YLV,FL_)):   # posts for the ring screws
        for a_ in (20,140,260):
            x,z=c[0]+21*math.sin(math.radians(a_)),c[1]+21*math.cos(math.radians(a_)); k=k+(cyy((x,z),3.2,3.2,yv-441/4/f+1.,yv+2.8)-cyy((x,z),1.1,1.1,yv-441/4/f+2.6,yv+3))
    out('headlight_reflector',k,.008)
if want('shield_low'):
    y=YLV-46; k=turnp([(0,0),(9.6,0),(12.2,1.8),(13.,5),(13.,21),(12.1,21),(12.1,5.2),(11.5,2.7),(9.2,.95),(0,.95)],(LC[0],y,LC[1])); L=[]
    for q in (-1,1): L+=[tube([(LC[0]+q*7.6,y+18.,LC[1]-10.2),(LC[0]+q*8.6,y+14.,LC[1]-19),(LC[0]+q*12,y+4,LC[1]-31),(LC[0]+q*17.5,-478.,LC[1]-40.5)],1.05),cyl(3.4,(LC[0]+q*17.5,-480.4,LC[1]-40.5),2.2),cyl(1.7,(LC[0]+q*17.5,-481.8,LC[1]-40.5),1.6)]
    if RIGHT: pass
    k=k+mm(L); print('clear of bowl',[round(float(YLV-((q*17.5)**2+40.5**2)/82),1) for q in (1,)]); out('headlight_shield_low',k,.004)
