"""Left headlight, draft 3: shared sizes. mm, car axes. Outline, face, beam lens circles and depths measured from five photos of the car solved together and two scans (2026-12-29); the rest from seven lined-up photos of removed lamps (see README)."""
from lib import *
from scipy.spatial import cKDTree
from newface import YF,COVER
RIGHT=os.environ.get('SIDE')=='R'
def fair(p,sig=5.,step=.5):
    "even out small kinks in an outline; true corners stay as they are"
    from scipy.ndimage import gaussian_filter1d as g, uniform_filter1d as u
    q=p.exterior; n=int(q.length/step); st=q.length/n; P=np.array([q.interpolate(i*st).coords[0] for i in range(n)]); d=np.roll(P,-1,0)-P; h=np.arctan2(d[:,1],d[:,0]); t=np.abs((np.diff(h,append=h[:1])+np.pi)%(2*np.pi)-np.pi)
    c=np.where(u(t,int(8/st),mode='wrap')*int(8/st)>math.radians(38))[0]; i=np.arange(n); k=np.min([np.minimum(abs(i-j),n-abs(i-j)) for j in c],0)*st if len(c) else np.full(n,99.)
    w=np.clip((k-1)/(3*sig),0,1); w=(w*w*(3-2*w))[:,None]; G=np.c_[g(P[:,0],sig/st,mode='wrap'),g(P[:,1],sig/st,mode='wrap')]; return Polygon(P+w*(G-P))
L0=fair(Polygon(COVER),3.)
F=YF                                    # front face of the cover
st=lambda a:np.clip(a,0,1)**2*(3-2*np.clip(a,0,1))
HC=(388.,569.); LC=(537.5,564.); RH,RL=62.5,63.5             # beam centres and clear radii
ZBH,ZBL,ZT=518.,511.5,611.                                           # beam lenses are cut flat below and above
YH0,YL0=-545.,-480.                                       # front of each beam lens
YHV,YLV,FH,FL_=-495.,-429.,23.,24.                       # deepest point and focal length of each bowl
TB=(647.,566.); YTB=-374.                                 # turn signal bulb: centre and bottom of its base
def YB(x,z):                                              # black surround behind the cover
    x,z=np.asarray(x,float),np.asarray(z,float)
    a=SB(x); return a-2.*st((516-z)/6)
from scipy.interpolate import PchipInterpolator as PC
SB=PC([272,290,306,322,342,388,440,455,472,492,540,605,618,640,700,722],[-640,-596,-552,-523,-523,-525,-526,-522,-463,-459,-462,-468,-467,-440,-368,-350])
YW=PC([590,640,680,705,722],[-446,-412,-376,-350,-334])   # back wall behind the turn signal
YRF=lambda x:-472+(np.asarray(x,float)-480)*.3           # joint between front and rear housing
XR=604.                                                   # rear housing ends here
RP=rnd(L0.intersection(sbox(303,0,XR,900)),9.)            # outline of the rear housing
FB=PC([272,290,306,318,327,340,370,402,425,445,458,470,490,520,555,580,600,627,650,684,722],[-640,-596,-552,-530,-527,-531,-539,-545,-544,-525,-509,-498,-489,-493,-499,-499,-477,-449,-431,-426,-405])   # rear edge of the cover along the floor: two zigzags, from two photos of removed lamps
RO=PC([255,287,330,360,380,400,442,480,520,560,600,640,670,700,730],[71,72,70,61,55.5,52,46,40,34.5,30.5,28.5,30,35,46,50])   # depth of the cover's top, front fold to rear edge: four photos of a removed lamp solved together (2026-12-30), 2 to 5 mm
def DEPTH(x,z):                                           # how far back the cover's walls reach
    x,z=np.asarray(x,float),np.asarray(z,float); lo=np.full(np.broadcast(x,z).shape,512.); x,z=np.broadcast_arrays(x,z); fl=FB(np.clip(x,272,722))-F(x,lo); fl=np.where(x>684,np.interp(x,[684,722],[float(FB(684.)-F(684.,512.)),50.]),fl); ro=RO(x); w=st((z-520)/75); return fl*(1-w)+ro*w
_b=np.array([L0.exterior.interpolate(t).coords[0] for t in np.arange(0,L0.length,.25)]); _k=cKDTree(_b)
def edge(x,z,p=None):
    k=_k if p is None else cKDTree(np.array([p.exterior.interpolate(t).coords[0] for t in np.arange(0,p.length,.3)])); s=np.shape(x); return k.query(np.c_[np.ravel(x),np.ravel(z)])[0].reshape(s)
def vol(p,fa,fb,dx=1.5,dz=1.5,X=None,Z=None):
    "solid between two depth surfaces y=fa(x,z) and y=fb(x,z), cut to the outline p"
    o=[]
    for q in geoms(p):
        a,b,c,d=q.bounds; xx=np.linspace(a-1,c+1,int((c-a+2)/dx)+2) if X is None else X; zz=np.linspace(b-1,d+1,int((d-b+2)/dz)+2) if Z is None else Z
        x,z=np.meshgrid(xx,zz,indexing='ij'); f=lambda g:np.broadcast_to(np.asarray(g(x,z) if callable(g) else g,float),x.shape)
        A_,B_=f(fa),f(fb); st_=lambda y:np.stack([x,y,z],-1)   # where the surfaces cross, each half space keeps the solid the right way out
        k=grid((st_(A_),st_(B_))) if (B_-A_).min()>.02 else grid((st_(A_),st_(np.full(x.shape,-100.))))^grid((st_(np.full(x.shape,-960.)),st_(B_)))
        o.append(k^prism(q,-900,-150))
    return add(*o)
def loop(p,step=.6):
    "evenly spaced points on an outline with smooth inward directions"
    q=p.exterior; n=int(q.length/step); P=np.array([q.interpolate(i*q.length/n).coords[0] for i in range(n)]); d=np.roll(P,-1,0)-np.roll(P,1,0); d/=np.linalg.norm(d,axis=1)[:,None]; N=np.c_[-d[:,1],d[:,0]]
    if not p.contains(Point(*(P[0]+N[0]*.3))): N=-N
    return P,N,q.length/n
def inset(p,P,N,d):
    if d<=0: return P+N*d
    e=max(geoms(p.buffer(-d,quad_segs=16)),key=lambda g:g.area).exterior; return np.array([e.interpolate(e.project(Point(*v))).coords[0] for v in P])
def roundcut(p,f,r,step=.5,n=9):
    "tool that rounds the front edge of a solid with outline p and front y=f(x,z), one clean sweep all the way round"
    P,N,_=loop(p,step); a=np.linspace(0,math.pi/2,n); sec=[(-1.5,r+6.),*[(r*(1-math.cos(t))+.03,r*(1-math.sin(t))+.012) for t in a],(r+.6,-.05),(r+.6,-2.),(-1.5,-2.)]; R=[]
    for d,y in sec: q=inset(p,P,N,d); R.append(np.c_[q[:,0],f(q[:,0],q[:,1])+y,q[:,1]])
    m,k=len(P),len(sec); v=np.concatenate(R); i=np.arange(m); j=(i+1)%m; fa=[]
    for a_ in range(k): b_=(a_+1)%k; fa+=[np.c_[a_*m+i,a_*m+j,b_*m+j],np.c_[a_*m+i,b_*m+j,b_*m+i]]
    t=trimesh.Trimesh(v,np.concatenate(fa),process=False)
    if t.volume<0: t.invert()
    return M(t)
def disc(c,r): return Point(*c).buffer(r,quad_segs=60)
def cyy(c,r0,r1,y0,y1,n=300): return m3.Manifold.cylinder(y1-y0,r0,r1,n).rotate([-90,0,0]).translate([c[0],y0,c[1]])
def XS(pr):
    q=np.array(pr,float); a=np.sum(q[:,0]*np.roll(q[:,1],-1)-np.roll(q[:,0],-1)*q[:,1]); return m3.CrossSection([(q if a>0 else q[::-1]).tolist()])
def turnp(pr,at,n=160): return m3.Manifold.revolve(XS(pr),n).rotate([-90,0,0]).translate([at[0],at[1],at[2]])   # (radius, depth) turned about y
def turnz(pr,at,n=160): return m3.Manifold.revolve(XS(pr),n).translate(list(map(float,at)))
def bxm(x0,x1,y0,y1,z0,z1): return m3.Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def polyz(P,z0,z1): 
    q=orient(Polygon(P).buffer(0)); return m3.Manifold.extrude(m3.CrossSection([np.asarray(q.exterior.coords)[:-1].tolist()]),z1-z0).translate([0,0,z0])
def big(k,n=1): 
    ps=sorted(T(k).split(only_watertight=False),key=lambda q:-abs(q.volume)); print('pieces',[(round(float(p.volume)/1e3,2),p.bounds.round().tolist() if k_ else 0) for k_,p in enumerate(ps[:6]) if abs(p.volume)>1]); return ps[0] if n==1 else trimesh.util.concatenate([p for p in ps if abs(p.volume)>1])
def out(n,k,tol=.01,multi=False): save(n,None,big(k.simplify(tol),2 if multi else 1))
WT=rnd(sq(L0,5.6).intersection(sbox(570,516.,800,611.5)).difference(disc(LC,79.5)),2.)   # turn signal lens outline
TF=lambda x,z:np.maximum(-465.2+(np.asarray(x,float)-613)*.82-.12*(600-np.asarray(z,float)),F(x,z)+3.6)                                     # its front
ADJ={'inner':(463.4,592.4,-447.,-337.),'outer':(599.,591.,-429.,-322.),'lower':(451.,531.5,-498.,-411.)}   # x, z, ball, rear end
VENT=[('high',349.,592.),('low',558.,516.),('turn',693.,560.)]
SCREW=[(624.,596.),(694.,597.),(686.,530.)]                   # turn signal unit, screwed on from behind
CLIP=[(443,1),(632,1),(352,0),(498.5,0),(667,0)]
CATCH={378.:-493.,526.:-451.}                                  # catches along the floor: x and depth
ZHB=-463.                                                   # rear rim of the high beam bowl

# the cover's top rises toward the rear in two slopes with a crease between them. Depth and rise of the crease, rise of the rear edge
DC=PC([255,330,380,442,480,520,560,600,640,670,700,730],[30,31,29,26,21,16,13,12,13.5,17,21,22]); RC=PC([255,274,300,330,380,442,480,520,560,600,640,670,700,730],[0,0,3.5,7,7.5,7.3,8.3,9.8,10.6,10.8,8.4,5.,3.,3.]); RS=PC([255,274,300,330,380,442,480,520,560,600,640,670,700,730],[0,0,6,11,12,9,9.6,11.2,12,13,13.6,13.6,14,14])
DM=lambda x:2.2+(DC(x)-2.2)*.52                               # a second, lower crease: between the two the top is steeper and catches the light
def rise(x,d):
    o=0.
    for e in (-1.2,-.4,.4,1.2):
        a=np.asarray(d,float)+e; dc,D=DC(x),RO(x); o=o+np.where(a<=2.2,0,np.where(a<dc,RC(x)*np.where(a<DM(x),.3*(a-2.2)/(DM(x)-2.2),.3+.7*(a-DM(x))/(dc-DM(x))),RC(x)+(RS(x)-RC(x))*np.clip((a-dc)/(D-dc),0,1)))
    return o/4
def push(x,z,d):
    "how far a point of the top wall moves sideways and up, from the straight cut to the real slope"
    x,z,d=[np.asarray(a,float) for a in (x,z,d)]; q=st((x-342)/46); nx=-.80*(1-q); nz=.60+.40*q; n=np.hypot(nx,nz); inn=st((9-edge(x,z))/7) if len(np.shape(x)) else 1.
    lo=np.interp(x,[300,400,600,690],[516,560,560,560]); hi=np.interp(x,[300,400,600,690],[538,590,590,604]); r=rise(x,d)*st((z-lo)/(hi-lo))*inn; return r*nx/n,r*nz/n
def slope(k,step=1.4):
    "bend a straight-cut solid to the sloped top"
    def f(v): v=np.asarray(v,float).copy(); a,b=push(v[:,0],v[:,2],v[:,1]-F(v[:,0],v[:,2])); v[:,0]+=a; v[:,2]+=b; return v
    return k.refine_to_length(step).warp_batch(f)
_a=np.array([L0.exterior.interpolate(t).coords[0] for t in np.arange(0,L0.length,.5)]); _p=np.array(push(_a[:,0],_a[:,1],RO(_a[:,0]))).T
L1=Polygon(_a+_p).buffer(0)                                # outline of the cover at its rear edge
def ztop(p,x): return float(p.intersection(LineString([(x,560),(x,700)])).bounds[3])
_x=np.arange(346,703,1.); ZS=PC(_x,[ztop(L1,a) for a in _x])        # height of the rear edge
YS=lambda x:F(x,612.)+RO(x)                                # and its depth
EYE=[(405.2,-493.,651.5),(578.5,-392.,650.)]                 # eyes of the two top brackets
LEV=(488.,-413.)                                           # centre of the level
