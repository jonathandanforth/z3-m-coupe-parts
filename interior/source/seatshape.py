"""Shape of the seat's backrest and cushion, measured in three photos of one car matched together (eight seam corners seen from up to four sides, 3 px on average) and in the console scan.
Backrest frame: u sideways from the middle, s up along the backrest from where its insert meets the cushion, n forward out of it."""
import numpy as np, math
from scipy.interpolate import PchipInterpolator as Pc, CubicSpline
from scipy.ndimage import gaussian_filter1d as g1
CX=354.; SHIFT=np.array([0,18.,-35.])            # the photographed driver's seat stood 35 mm higher (height motor) and 18 mm further forward than the one in the scan
TH=math.radians(23.14); O0=np.array([1819.,371.])+SHIFT[1:]; ES=np.array([math.sin(TH),math.cos(TH)]); EN=np.array([-math.cos(TH),math.sin(TH)])
def car(P):                                       # (u,s,n) -> car
    P=np.asarray(P,float); q=O0+P[...,1:2]*ES+P[...,2:3]*EN; return np.concatenate([CX+P[...,:1],q],-1)
ST=1.*np.array([-64,0,40,80,120,167,219,274,330,385,440,500,560,600,640,680,740,790,816,832])
T={ # u,n at each station: insert seam, panel or bolster, crest (upper part: seam between panel and edge), stitched roll, widest side, rear corner
 'S':[(150,-4),(145,0),(143,13),(139,19),(136,22),(134,24),(136,20),(149,14),(120,-8),(121,-20),(126,-13),(131,-7),(118,-9),(97,-2),(93,14),(86,27),(72,24),(50,6),(32,-14),(15,-33)],
 'M':[(170,2),(168,12),(168,42),(166,62),(163,72),(163,76),(162,66),(171,36),(149,14),(160,14),(168,17),(170,15),(152,9),(127,9),(114,14),(104,24),(88,20),(62,1),(40,-18),(18,-35)],
 'P':[(188,6),(190,26),(198,72),(204,102),(206,116),(210,119),(205,105),(192,58),(178,29),(193,36),(203,36),(200,30),(182,19),(160,12),(135,9),(119,13),(103,9),(73,-7),(47,-23),(20,-37)],
 'R':[(200,0),(208,22),(221,72),(228,100),(238,114),(245,114),(243,98),(237,68),(224,33),(217,9),(215,9),(209,8),(191,0),(170,-5),(147,-7),(132,-9),(115,-12),(83,-22),(54,-32),(23,-41)],
 'W':[(206,-24),(218,-18),(237,0),(249,30),(260,48),(265,50),(262,38),(253,14),(241,-14),(232,-34),(225,-38),(215,-40),(196,-40),(177,-41),(156,-42),(141,-43),(122,-45),(90,-46),(58,-46),(25,-46)]}
N0=[0,0,-2,0,3,1,-5,-5,-8,-13,-11,-8,-11,-6,20,33,30,12,-9,-32]
RB=[-88,-90,-92,-94,-95,-95,-95,-95,-95,-95,-94,-93,-92,-91,-90,-88,-84,-76,-66,-54]
F_={k:(Pc(ST,[p[0] for p in v]),Pc(ST,[p[1] for p in v])) for k,v in T.items()}; n0=Pc(ST,N0); rb=Pc(ST,RB)
def even(f,s,w=9.):                               # a little smoothing along the backrest
    d=np.linspace(-1.5*w,1.5*w,7); k=np.exp(-(d/w)**2*1.2); q=np.clip(np.asarray(s,float)[...,None]+d,ST[0],ST[-1]); return (f(q)*k).sum(-1)/k.sum()
def back_ctrl(s):
    g={k:(float(even(a,s)),float(even(b,s))) for k,(a,b) in F_.items()}; r=float(even(rb,s)); n=float(even(n0,s)); S,M,P,R,W=[g[k] for k in 'SMPRW']; wr=r+max(4,.16*W[0])
    return [(0,r),(.3*W[0],r),(.62*W[0],r+1.5),(.87*W[0],min(wr,W[1]-6)),(W[0],W[1]),R,P,M,S,(.70*S[0],S[1]+.62*(n-S[1])),(.36*S[0],S[1]+.93*(n-S[1])),(0,n)]
IDX=dict(W=4,R=5,P=6,M=7,S=8)
def half(ctrl,t):                                 # smooth symmetric closed curve through the control points
    c=np.array(ctrl,float); m=c[-2:0:-1]*[-1,1]; k=np.r_[c,m]; cs=CubicSpline(np.arange(len(k)+1),np.r_[k,k[:1]],bc_type='periodic'); return cs(t),cs(t,1)
PLE=[(251,274,150),(187,219,136),(130,158,134),(66,98,137),(9,39,143)]             # stitched pleats: height at the middle, height at the seam, half width there
def groove(d,w=2.4): return np.exp(-(d/w)**2)
def seam_u(L,s): L=np.array(L,float); return np.interp(s,L[:,1],L[:,0])
HSEAM=[(0,579),(40,580),(72,583),(88,587),(97,592),(112,612),(136,637)]              # lower edge of the headrest panel
def dist(u,s,P):
    P=np.array(P,float); q=np.stack([u,s],-1); b=np.full(np.shape(u),1e9)
    for a,c in zip(P[:-1],P[1:]): d=c-a; t=np.clip(((q-a)@d)/(d@d),0,1); b=np.minimum(b,np.linalg.norm(q-(a+t[...,None]*d),axis=-1))
    return b
_s=np.linspace(276,640,60); PANEL=np.c_[even(F_['P'][0],_s),_s]; _s2=np.linspace(276,592,50); INS=np.c_[even(F_['S'][0],_s2),_s2]; _s0=np.linspace(-20,276,50); INL=np.c_[even(F_['S'][0],_s0),_s0]
HTOP=np.array([(136,637),(127,658),(118,684),(110,715),(101,746),(82,775),(56,797),(28,808),(0,811)],float)
def ssmooth(P,w): return P
class Skin:                                       # closed rings along an axis v; each ring a periodic spline through control points (p,q)
    def __init__(s,ctrl,v0,v1,nv=240,w=0.):
        s.v=np.linspace(v0,v1,nv); C=np.array([ctrl(v) for v in s.v]); s.m=C.shape[1]
        if w: C=g1(C,w/(s.v[1]-s.v[0]),axis=0,mode='nearest')
        s.C=CubicSpline(s.v,C,axis=0)
    def ring(s,v,t):                              # v scalar -> points (p,q) at control indices t, and outward normals
        c=s.C(v); cs=CubicSpline(np.arange(s.m+1),np.r_[c,c[:1]],bc_type='periodic'); return cs(t),cs(t,1)
    def grid(s,vs,t): return np.array([s.ring(v,t)[0] for v in vs])
    def warped(s,vs,t,off):                       # rings whose height bends along the ring: off(v,t,p) gives the shift
        d=s.v; G=s.grid(d,t); I=[CubicSpline(d,G[:,j],axis=0) for j in range(len(t))]; o=np.zeros((len(vs),len(t),3)); p0=G
        P0=np.array([[I[j](v)[0] for j in range(len(t))] for v in vs]); W=off(np.asarray(vs)[:,None]*np.ones(len(t)),np.asarray(t)[None,:]*np.ones((len(vs),1)),P0); V=np.clip(np.asarray(vs)[:,None]+W,d[0],d[-1])
        for j in range(len(t)): q=I[j](V[:,j]); o[:,j,0]=q[:,0]; o[:,j,1]=V[:,j]; o[:,j,2]=q[:,1]
        return o
def normals(G):                                   # outward normals of a ring grid (r,k,3), closed in k
    a=np.gradient(G,axis=0); b=np.roll(G,-1,1)-np.roll(G,1,1); n=np.cross(a,b); n/=np.linalg.norm(n,axis=2)[...,None]; c=G.mean(1,keepdims=True); sg=np.sign((n*(G-c)).sum(2).mean()); return n*sg
def back_ring(s): c=back_ctrl(s); return c+[(-u,n) for u,n in c[-2:0:-1]]
BACK=Skin(back_ring,ST[0],ST[-1],300,11.); BM=12         # control 0 rear middle, 11 front middle
_e=Pc([-64,-30,9,66,130,187,251,330,420,500,540,579,640,700,760,832],[0,12,30,32,28,32,24,4,0,3,14,40,26,8,0,0])      # how much higher a line lies at the seam than in the middle
def back_off(v,t,p):
    fr=np.clip((np.minimum(t,22-t)-4.8)/1.6,0,1); fr=fr*fr*(3-2*fr); w=np.clip(np.abs(p)/140.,0,1.); ex=np.where(v>480,2.9,1.8); return fr*_e(v)*w**ex
def tgrid(n_side): 
    a=np.r_[np.linspace(0,4,max(5,n_side//5))[:-1],np.linspace(4,8.4,int(n_side*.45))[:-1],np.linspace(8.4,11,n_side-max(5,n_side//5)-int(n_side*.45)+2)]; return np.r_[a,(22-a[-2:0:-1])],len(a)-1
def back_grid(vs,n=60,fine=True):
    t,h=tgrid(n); G=BACK.warped(vs,t,back_off); N=normals(G); u=np.abs(G[...,0]); s=G[...,1]; v=np.asarray(vs)[:,None]*np.ones(len(t)); fr=(t>4.6)&(t<17.4); fr=fr[None]*np.ones(v.shape,bool); dd=np.zeros(v.shape)
    if fine:
        _ss=np.linspace(ST[0],ST[-1],200); S_=np.interp(s,_ss,BACK.C(_ss)[:,8,0]); k=fr*np.clip((S_+3-u)/9,0,1)*(np.minimum(t,22-t)>7.6)[None]
        for m,e,w in PLE: q=v-m; dd-=k*3.4*(groove(q-2.7)+groove(q+2.7)); dd+=k*2.4*np.exp(-((np.abs(q)-27)/15)**2)
        for L_,dp,w_ in((PANEL,2.,4.),(INS,2.4,4.),(INL,3.2,4.5),(HTOP,1.8,4.)): dd-=np.where(fr,dp*np.exp(-(dist(u,s,L_)/w_)**2),0)
        dd-=np.where(fr&(np.minimum(t,22-t)>5.9),3.4*np.exp(-((v-579)/4.5)**2),0)
    G=G+N*dd[...,None]; G[0,:,1]=vs[0]; G[-1,:,1]=vs[-1]; return G,h
def back_vs(fine=True):
    if fine: return np.unique(np.round(np.r_[np.arange(-20,600,5.),[m+g for m in(9,66,130,187,251) for g in(-7.5,-5,-2.7,0,2.7,5,7.5)],[579+g for g in(-9,-6,-3,0,3,6,9)],np.linspace(600,800,38),832-32*np.cos(np.linspace(0,np.pi/2*.97,16))],2))
    return np.unique(np.round(np.r_[np.arange(-20,600,13.),[m+g for m in(9,66,130,187,251) for g in(-6,-2.7,0,2.7,6)],[579+g for g in(-7,0,7)],np.linspace(600,800,18),832-32*np.cos(np.linspace(0,np.pi/2*.95,9))],2))
def on_back(U_of,ss):                             # surface point and outward normal at a control index t (float or function of s)
    P=[];N=[]
    for s in ss:
        t=U_of(s) if callable(U_of) else U_of; p,d=BACK.ring(s,np.array([float(t)])); q=np.array([-d[0,1],d[0,0]]); q/=np.linalg.norm(q); P.append((p[0,0],s,p[0,1])); N.append((q[0],0,q[1]))
    return np.array(P),np.array(N)
def t_at(s,u):                                    # control index on the front where the half width is u
    t=np.linspace(4.6,11,700); p,_=BACK.ring(s,t); i=np.where(p[:,0]>=u)[0]; return float(t[i[-1]]) if len(i) else 4.6

# ---- cushion: rings across the car, u to the outer side (door), y rearward, z up, in the photographed seat's frame
YS=[1313,1318,1326,1338,1355,1386,1430,1475,1517,1580,1637,1690,1730,1774,1810.5]
ZC=[384,394,404,414,422,419,410,398,388,373,360,348,338,314,352]                    # top along the middle
So=[(70,384),(92,392),(108,398),(124,398),(134,392),(140,388),(146,382),(150,374),(150,366),(146,346),(143,332),(142,322),(141,314),(142,304),(143,322)]
Mo=[(78,379),(104,386),(122,392),(140,393),(152,389),(172,404),(184,420),(192,429),(194,429),(190,414),(184,396),(176,368),(170,347),(168,332),(167,335)]
Eo=[(84,370),(114,376),(134,380),(152,379),(166,378),(199,402),(218,426),(232,440),(236,444),(233,434),(226,417),(214,386),(204,362),(198,346),(195,340)]
Wo=[(86,362),(119,363),(141,362),(161,360),(184,362),(214,374),(233,390),(243,402),(247,404),(245,396),(239,382),(228,360),(219,342),(212,330),(208,326)]
Bo=[(82,350),(112,344),(134,340),(154,338),(178,340),(207,344),(226,348),(235,350),(238,350),(237,348),(232,342),(222,330),(213,318),(206,312),(202,312)]
Si=[(-72,384),(-98,393),(-118,400),(-136,402),(-150,398),(-166,393),(-174,386),(-175,378),(-170,369),(-155,350),(-146,340),(-140,328),(-137,320),(-139,303),(-140,322)]
Mi=[(-80,378),(-110,387),(-132,395),(-152,398),(-170,398),(-192,412),(-204,432),(-208,446),(-206,450),(-194,440),(-182,408),(-172,366),(-168,344),(-168,326),(-168,332)]
Ei=[(-86,370),(-120,377),(-144,383),(-166,385),(-186,390),(-220,424),(-236,454),(-243,473),(-244,484),(-236,481),(-224,452),(-212,398),(-208,374),(-206,356),(-204,350)]
Wi=[(-88,362),(-124,363),(-150,363),(-174,364),(-198,370),(-228,394),(-244,418),(-251,434),(-252,440),(-246,432),(-236,408),(-222,368),(-216,348),(-213,336),(-211,332)]
Bi=[(-84,350),(-118,344),(-144,340),(-166,338),(-190,340),(-219,344),(-236,348),(-243,350),(-244,350),(-239,346),(-230,338),(-218,326),(-211,316),(-207,312),(-205,312)]
ZU=[348,342,338,336,335,333,328,322,316,307,299,293,289,277,280]                    # underside in the middle: dished
_f=lambda L:(Pc(YS,[p[0] for p in L]),Pc(YS,[p[1] for p in L])); _C={k:_f(v) for k,v in dict(So=So,Mo=Mo,Eo=Eo,Wo=Wo,Bo=Bo,Si=Si,Mi=Mi,Ei=Ei,Wi=Wi,Bi=Bi).items()}; zc=Pc(YS,ZC); zu=Pc(YS,ZU)
def cush_ring(y):
    g={k:(float(a(y)),float(b(y))) for k,(a,b) in _C.items()}; c=float(zc(y)); b=float(zu(y)); f=lambda s,k:(s[0]*k,s[1]+(c-s[1])*(1-k**2.2)); kb=lambda s:(s[0]*.62,b+(s[1]-b)*.12)
    return [(0,b),kb(g['Bo']),g['Bo'],g['Wo'],g['Eo'],g['Mo'],g['So'],f(g['So'],.66),f(g['So'],.33),(0,c),f(g['Si'],.33),f(g['Si'],.66),g['Si'],g['Mi'],g['Ei'],g['Wi'],g['Bi'],kb(g['Bi'])]
CUSH=Skin(cush_ring,YS[0],YS[-1],300,9.); CP=[1520,1573,1628,1684,1737]                    # stitched pleats along the middle
def cush_off(v,t,p):
    k=np.clip((np.minimum(t-5.,13.-t))/1.,0,1); w=np.clip(np.where(p>0,p/150.,-p/172.),0,1.); a=np.clip((v-1420)/70,0,1)*np.clip((1790-v)/45,0,1); return -k*a*np.where(p>0,11.,20.)*w**1.8
PAD=[(-90,1312),(-95,1350),(-96,1395),(-86,1430),(-62,1450),(-30,1458),(0,1457),(30,1448),(52,1428),(66,1396),(70,1355),(66,1312)]
_P=np.array(PAD,float); _t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(_P,axis=0),axis=1))]; PAD=CubicSpline(_t,_P)(np.linspace(0,_t[-1],70))
def in_pad(u,y):
    import shapely; g=shapely.Polygon(np.r_[PAD,[(66,1200),(-90,1200)]]); return shapely.contains(g,shapely.points(u,y))
def cush_t(n):
    k=n/60; a=np.r_[np.linspace(0,2,int(6*k)+1)[:-1],np.linspace(2,6.4,int(26*k)+1)[:-1],np.linspace(6.4,9,int(26*k)+1)]; return np.r_[a,18-a[-2:0:-1]],len(a)-1
def cush_grid(vs,n=60,fine=True):
    t,h=cush_t(n); G=CUSH.warped(vs,t,cush_off); N=normals(G); u=G[...,0]; y=G[...,1]; v=np.asarray(vs)[:,None]*np.ones(len(t)); top=((t>4.6)&(t<13.4))[None]*np.ones(v.shape,bool); dd=np.zeros(v.shape)
    if fine:
        _yy=np.linspace(YS[0],YS[-1],200); so=np.interp(y,_yy,CUSH.C(_yy)[:,6,0]); si=np.interp(y,_yy,CUSH.C(_yy)[:,12,0]); k=top*np.clip((so+3-u)/9,0,1)*np.clip((u-si+3)/9,0,1)
        for m in CP: q=v-m; dd-=k*3.6*(groove(q-2.7)+groove(q+2.7)); dd+=k*3.*np.exp(-((np.abs(q)-26)/14)**2)
        _y=np.linspace(1316,1772,60); SO=np.c_[CUSH.C(_y)[:,6,0],_y]; SI=np.c_[CUSH.C(_y)[:,12,0],_y]
        for L_ in(SO,SI): dd-=np.where(top,3.*np.exp(-(dist(u,y,L_)/4.5)**2),0)
        d_=dist(u,y,PAD); ins=in_pad(u,y); sg=np.where(ins,d_,-d_); dd-=np.where(top,2.6*np.exp(-((d_)/6.5)**2),0); dd+=np.where(top,6.*(lambda q:q*q*(3-2*q))(np.clip((sg+1.)/30,0,1)),0); dd-=np.where(top,3.*np.exp(-((v-1774)/5.)**2)*np.clip((so-u)/9,0,1)*np.clip((u-si)/9,0,1),0)
    G=G+N*dd[...,None]; G[0,:,1]=vs[0]; G[-1,:,1]=vs[-1]; return G,h
def cush_vs(fine=True):
    if fine: return np.unique(np.round(np.r_[1313+26*(1-np.cos(np.linspace(0,np.pi/2,9))),np.arange(1341,1808,5.),[m+g for m in CP for g in(-7.5,-5,-2.7,0,2.7,5,7.5)],[1774+g for g in(-8,-4,0,4,8)],1810.4],2))
    return np.unique(np.round(np.r_[1313+26*(1-np.cos(np.linspace(0,np.pi/2,6))),np.arange(1346,1804,14.),[m+g for m in CP for g in(-6,-2.7,0,2.7,6)],1774.,1810.4],2))
def ccar(P): P=np.asarray(P,float); return P*[1,1,1]+[CX,0,0]+SHIFT
def on_cush(t,vs):
    P=[];N=[]
    for v in vs:
        p,d=CUSH.ring(v,np.array([float(t(v)) if callable(t) else float(t)])); q=np.array([-d[0,1],d[0,0]]); q/=np.linalg.norm(q); c=CUSH.C(v).mean(0); q*=np.sign(q@(p[0]-c)) or 1; P.append((p[0,0],v,p[0,1])); N.append((q[0],0,q[1]))
    return np.array(P),np.array(N)
