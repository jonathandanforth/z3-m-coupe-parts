"""All dashboard parts as named solids in the master car axes."""
from pods import *;from brep import *;import pickle,time,json,os,sys
from shapely.ops import unary_union
from shapely import affinity
from OCP.BRepTools import BRepTools
T0_=time.time(); d,p=pickle.load(open('pods.pkl','rb')); PARTS={}
ONLY=set(os.environ.get('ONLY','').split(','))-{''}
def put(n,title,s,col,pair=False,src='photo',keep=.02):
    if ONLY and n not in ONLY: return
    s=s()
    q=main(s,keep) if not isinstance(s,list) else [x for y in s for x in main(y,keep)]
    PARTS[n]=dict(title=title,solids=q,col=col,src=src); print(f'{time.time()-T0_:6.1f}',n,len(q),[round(vol(x)/1e3,1) for x in q],all(BRepCheck_Analyzer(x).IsValid() for x in q),flush=True)
def flat(g,P): a,b,_=g.to(np.asarray(P,float)); return np.c_[a,b]
def poly(g,P): return Polygon(flat(g,P)).buffer(0)
def px(g,uv,n=0,k='linear'):
    uv=np.array(uv,float)
    if n: 
        from scipy.interpolate import CubicSpline
        c=np.r_[uv,uv[:1]]; s=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; uv=CubicSpline(s,c,bc_type='periodic')(np.linspace(0,s[-1],n+1)[:-1])
    P,ok=g.hit(uv); assert ok.all(),uv[~ok]; return P
rnd=lambda P,r:P.buffer(-r,quad_segs=10).buffer(2*r,quad_segs=10).buffer(-r,quad_segs=10)
LOC=type('G',(),{'Q':np.array([0,1.,0]),'D':np.array([0,0,1.])})
class Plane:  # best plane through 3D points, x along the car's width, z out of the skin
    def __init__(s,P,out=(0,.8,.6)):
        P=np.asarray(P,float); s.o=P.mean(0); n=np.linalg.svd(P-s.o)[2][2]; n=n if n@np.array(out)>0 else -n; u=np.cross([0,0,1.],n); u/=np.linalg.norm(u); s.u=u;s.n=n;s.v=np.cross(n,u); s.t=gp_Trsf(); s.t.SetTransformation(gp_Ax3(P3(s.o),gp_Dir(*map(float,n)),gp_Dir(*map(float,u))),gp_Ax3())
    def to(s,P): q=np.asarray(P)-s.o; return np.c_[q@s.u,q@s.v]
    def pr(s,poly,z0,z1): return [mv(x,s.t) for x in prism(LOC,poly,z0,z1)]
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakePolygon,BRepBuilderAPI_MakeFace
def sharp(poly,h0,h1):   # exact straight-sided prism along local z
    polys=[poly] if poly.geom_type=='Polygon' else list(poly.geoms); o=[]
    for P in polys:
        P=P.simplify(.01)
        def wire(r):
            m=BRepBuilderAPI_MakePolygon(); [m.Add(gp_Pnt(float(x),float(y),float(h0))) for x,y in list(r.coords)[:-1]]; m.Close(); return m.Wire()
        from shapely.geometry.polygon import orient
        P=orient(P); f=BRepBuilderAPI_MakeFace(wire(P.exterior))
        for q in P.interiors: f.Add(wire(q))
        o.append(pos(BRepPrimAPI_MakePrism(f.Face(),gp_Vec(0,0,float(h1-h0))).Shape()))
    return o
BLK='232528';BLK2='1b1c1f';BRS='c9a23a'
from relief import *
def outplane(uv,n):
    from scipy.interpolate import CubicSpline
    q=np.array(uv,float)
    if n: c=np.r_[q,q[:1]]; s=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; q=CubicSpline(s,c,bc_type='periodic')(np.linspace(0,s[-1],n+1)[:-1])
    A=mir(np.array([[616,891,794],[525,866,826],[544,919,795]],float)); m=np.cross(A[1]-A[0],A[2]-A[0]); r=ray(q); return C+r*(((A[0]-C)@m)/(r@m))[:,None]
OUTD=[(212,692),(222,679),(246,661),(280,645),(312,634.5),(334,633),(338,642),(331,660),(317,681),(305,694),(290,698.5),(255,698.5),(222,697.5)]
OUTP=[(1637,586),(1648,585.5),(1672,592),(1703,601),(1731,612),(1747,621),(1747,628.5),(1733,632),(1705,632.5),(1684,631),(1668,619),(1650,602)]
SVD=[(152,742),(300,736),(318,741),(326,765),(329,796),(339,822),(300,827),(169,838)]
SVP=[(1801,660),(1786,744),(1689,743),(1696,700),(1693,664)]

oP=outplane(OUTP,120); oD=d.lift(mir(oP)); oP=p.lift(oP); 
vD,vP=px(d,SVD),px(p,SVP)
PK=[px(d,q) for q in([(394,804),(476,800),(485,832),(413,840)],[(754,790),(838,787),(836,816),(764,822)])]
import hashlib; KEY=hashlib.md5(b''.join(open(f,'rb').read() for f in('relief.py','pods.py','hf.py','pods.pkl'))+repr(OUTD+OUTP+SVD+SVP).encode()).hexdigest()[:8]; os.makedirs('cache',exist_ok=True)
def cached(n,f):
    q=f'cache/{n}.{KEY}.brep'
    if os.path.exists(q): c=TopoDS_Shape(); BRepTools.Read_s(c,q,BRep_Builder()); return c
    c=f(); BRepTools.Write_s(c,q+str(os.getpid())); os.replace(q+str(os.getpid()),q); return c
SK=3.; dS=cached('dS',lambda:layer2(resample(d,rel_driver(d,vD,oD,PK)),0,1,resample(d),-SK,2)); pS=cached('pS',lambda:layer2(resample(p,rel_pass(p,vP,oP,p.lid)),0,1,resample(p),-SK,2)); dA,pA=cached('dA',lambda:layer(d,120,-SK-.15,2,'D')),cached('pA',lambda:layer(p,120,-SK-.15,2,'D'))
from OCP.BRepOffsetAPI import BRepOffsetAPI_MakePipe
from OCP.GC import GC_MakeCircle
def pipe(P,r):   # round bead along points: skinned through circles square to the path
    P=np.asarray(P,float); P=P[np.r_[True,np.linalg.norm(np.diff(P,axis=0),axis=1)>.4]]; T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]
    u=np.cross(T[0],[0,0,1.] if abs(T[0][2])<.8 else [1.,0,0]); t=BRepOffsetAPI_ThruSections(True,False,1e-4); t.CheckCompatibility(False)
    for q,d_ in zip(P,T):
        u=u-d_*(u@d_); u/=np.linalg.norm(u); t.AddWire(BRepBuilderAPI_MakeWire(BRepBuilderAPI_MakeEdge(gp_Circ(gp_Ax2(P3(q),gp_Dir(*map(float,d_)),gp_Dir(*map(float,u))),r)).Edge()).Wire())
    t.Build(); return pos(t.Shape())
def onskin(g,pl,c,lift):   # 2D points in a plane -> points on the skin, moved along the plane's normal
    X=pl.o+np.asarray(c)@np.array([pl.u,pl.v]); z=np.zeros(len(X))
    for _ in range(60): q=X+z[:,None]*pl.n; a,b,h=g.to(q); z-=(h-g.f.ev(a,b))*.5
    return X+(z+lift)[:,None]*pl.n
def frame_(g,P,rail):   # moulded frame round a side vent opening, groove outside it, second ridge along the bottom
    pl=Plane(P,(0,1,0)); w=rnd(Polygon(pl.to(P)),5); f=lambda off:(lambda r:np.array([r.interpolate(x).coords[0] for x in np.linspace(0,r.length,161)]))(w.buffer(off).exterior)
    add=[];sub=[]
    for off,r,l,o in((1.7,2.7,-.7,add),(5.6,1.1,.25,sub)):
        c=f(off); q=onskin(g,pl,c[:-1],l); n=len(q)//2; o+=[pipe(np.r_[q[:n+2:2],q[n+2:n+3]],r),pipe(np.r_[q[n-1::2],q[:2]],r)]
    x=np.linspace(*rail,24); yb_=[min(y for _,y in w.buffer(9.5).intersection(LineString([(k,-200),(k,200)])).coords) for k in x]; add.append(pipe(onskin(g,pl,np.c_[x,yb_],-.6),2.))
    return add,sub
under=lambda s,A:[y for x in (s if isinstance(s,list) else [s]) for y in main(cut(x,[A]))]
# ---------- main pad
Z=pad; seamL=SM.copy(); k=np.where(SM[:,0]<520)[0]; sL=SM[k][::3]
G=1.2
from shapely.geometry import box as sbox_
def padpoly():
    b=np.linspace(-518,518,70); back=np.c_[b,-yb(b)-.8]; f=np.c_[sL[:,0],-sL[:,1]]; f=f[f[:,0]<517]; f[0]=(102.5,-1077)
    R_=f[::-1]; L_=f*[-1,1]; return Polygon(np.vstack([back,[[518,-SM[k[-1],1]]],R_,L_,[[-518,-SM[k[-1],1]]]])).buffer(0)
PP=padpoly(); padslab=layer(Z,0,-4,1); body=main(common(padslab,prism(Z,PP.buffer(-G/2,join_style=2),600,1100)))[0]
# hidden flange the two covers screw to
ring=[]
for sx in(1,-1):
    a=np.c_[SM[4:k[-1]:3,0]*sx,-SM[4:k[-1]:3,1]]; l=LineString(a); fl=l.buffer(15,cap_style=2); fl=fl.intersection(unary_union([PP.buffer(-1),affinity.translate(l.buffer(20,cap_style=2),4*sx,-4)]))
    ring.append(fl)
LIP=[box(-102,1072.5,808.2,102,1076.3,814),cyl((-102,1074.9,809.2),(1,0,0),2.1,204)]
house=cut(box(-107.5,985,744,107.5,1072,808),[box(-101.5,980,752.5,101.5,1090,805.5)]); 
rails=[box(-102,1070,z,102,y,z+1.9) for z,y in((744,1076.5),(747.6,1079.5),(750.9,1081.5))]
hp=cut(rbox(204,54,22,0,3),[rbox(188,44,20,-1,4)]); t=gp_Trsf(); t.SetTransformation(gp_Ax3(gp_Pnt(0,1000,779),gp_Dir(0,1,0),gp_Dir(-1,0,0)),gp_Ax3()); mouth=mv(hp,t)
padc=layer(Z,100,-3.9,1,'D'); hs=main(cut(cut(cut(fuse(house,rails+[mouth]),[padc]),[dA]),[pA])); lip=main(cut(fuse(LIP[0],LIP[1:]),[padc]))
put('dash_body','Dashboard, main pad and center vent housing',fuse(body,hs+lip),BLK)
FL=[]
for fl in ring:
    s=common(layer(Z,-4.05,-6.6,1),prism(Z,fl,600,1100)); FL+=main(s)
# ---------- driver side cover
low=d.low; stalk=on(np.array([(897,861),(937,861)],float),y=1094.); stalk=d.lift(stalk)
def outline(g,sx,extra=[]):
    m=np.array([sx,1,1.]); s=SM[3:-1:3]*m; e=dens(END[1:],16)*m; o=np.vstack([s,END[:1]*m,e,g.low[3::3],extra]); return poly(g,o)
OD=outline(d,1,stalk).buffer(-G/2,join_style=2)
tab=poly(d,px(d,[(259,850),(263,877),(300,875),(420,868),(505,860),(503,835),(400,836),(300,838)])); tab2=poly(d,px(d,[(294,868),(294,879),(308,878.5),(308,868)])); OD=unary_union([OD,tab,tab2]).buffer(0)
inst=Polygon(flat(d,d.edge)); c=inst.centroid; instcut=affinity.scale(inst,.985,.955)
sl=px(d,[(913,831),(935,829),(934,853),(914,855)]); hook=px(d,[(527,821),(530,821),(530,832),(526,832)])
def rp(g,P,r): return rnd(poly(g,P),r)
hD=[instcut,poly(d,oD),rp(d,vD,5).buffer(-1.2)]+[rp(d,q,3) for q in PK]+[rp(d,sl,1),rp(d,hook,.6)]
cov=main(common(dS,prism(d,OD.difference(unary_union(hD)),900,1650))) if not ONLY or "driver_cover" in ONLY else [None]
fa,fs=frame_(d,vD,(-92,25)) if not ONLY or 'driver_cover' in ONLY else ([],[]); put('driver_cover','Instrument surround, driver side (51458399919)',main(cut(fuse(cov[0],fa),fs))[0],BLK)
# switch pockets
for i,q in enumerate(PK):
    pl=Plane(q,(0,1,.1)); w=rnd(Polygon(pl.to(q)),3); o=pl.pr(w.buffer(2),-24,30)[0]; o=cut(o,pl.pr(w.buffer(-.2),-12,40)); o=fuse(o,pl.pr(w.buffer(-3.2,join_style=2),-13,-3.2)+pl.pr(w.buffer(-5.5,join_style=2).intersection(sbox_(-300,w.bounds[1],300,w.bounds[1]+8)),-4,-2.4) if i else [mv(cyl((-2,-1,-13),(0,0,1),3.6,4.5),pl.t)]); put(f'switch_pocket_{i+1}',f'Switch pocket {i+1}, lower edge',under(o,dA),BLK2,keep=.1)
# instrument tunnel, plate and clips
ed=d.ev(*np.array(affinity.scale(inst,.985,.955).buffer(-.6).exterior.coords)[:-1].T); ed=ed[::max(1,len(ed)//160)]; plI=Plane(ed,(0,1,.1)); e2=Polygon(plI.to(ed)); 
e2=e2.buffer(2.2)
def rg(k,off,z):   # flat ring, z along the opening's axis
    q=np.array(affinity.scale(e2,k,k).buffer(off).exterior.coords)[:-1]; m=np.linspace(0,len(q),161)[:-1].astype(int); q=q[m]; return plI.o+q@np.array([plI.u,plI.v])+plI.n*z
tun=cut(loft([rg(1,0,40),rg(1,0,-6),rg(.985,0,-85)]),[loft([rg(1,-2.2,45),rg(1,-2.2,-6),rg(.985,-2.2,-90)])]); tun=under(tun,dA)[0]; bz=[cut(loft([rg(1,-1.6,z+3),rg(1,-1.6,z)]),[loft([rg(1,-w_,z+5),rg(1,-w_,z-3)])]) for z,w_ in((-38,5.),(-56,8.5))]
def tabat(uv,y,w,h,dp): X=on(np.array([uv],float),y=y)[0]; return box(X[0]-w/2,X[1]-dp,X[2]-h/2,X[0]+w/2,X[1]+dp,X[2]+h/2)
put('instrument_tunnel','Instrument opening, inner sleeve',fuse(tun,bz),BLK2)
BP=[(372,695),(540,652),(540,640),(702,643),(716,667),(730,694),(772,738),(800,752),(862,742),(890,640),(800,580),(700,560),(600,555),(480,565),(374,612)]
bp=on(np.array(BP,float),y=962.); gy=type('G',(),{'Q':np.array([0,0,1.]),'D':np.array([0,1.,0])}); P2=lambda uv:(lambda q:Polygon(np.c_[q[:,0],q[:,2]]))(on(np.array(uv,float),y=962.))
bk=prism(gy,Polygon(np.c_[bp[:,0],bp[:,2]]).buffer(0),959,962)[0]; hb=P2([(757,640),(765,690),(790,703),(850,701),(850,636)]); bk=fuse(bk,prism(gy,hb.buffer(-1).buffer(1),961,977)+prism(gy,hb.buffer(-6).buffer(-1).buffer(1),976,978.5)+prism(gy,LineString([tuple(x) for x in on(np.array([(375,622),(545,640),(702,632)],float),y=962.)[:,[0,2]]]).buffer(2.2),961,967))
put('gauge_backing','Panel and housing behind the gauge opening',[max(main(cut(bk,[dA])),key=vol)],BLK2)
# instrument cluster: gauge layout from BMW's repair manual photo R62 0020
ce=e2.centroid; w0=e2.bounds; W_,H_=w0[2]-w0[0],w0[3]-w0[1]; loc=lambda x:mv(x,plI.t)
R=min(H_*.39,W_/2/3.72); cx_,cy_=ce.x,ce.y+H_*.02; ds=[(cx_+s_*k*R,cy_+dy*R,r*R,q) for s_,k,dy,r,q in((-1,1.13,0,1,32),(1,1.13,0,1,28),(-1,2.87,-.52,.6,8),(1,2.87,-.52,.6,8))]; print('cluster',round(W_),round(H_),'big dial radius',round(R,1))
def turn(s,cx,cy,a): t=gp_Trsf(); t.SetRotation(gp_Ax1(gp_Pnt(0,0,0),gp_Dir(0,0,1)),np.radians(a)); t2=gp_Trsf(); t2.SetTranslation(gp_Vec(float(cx),float(cy),0)); return mv(mv(s,t),t2)
def marks(cx,cy,r,n_):   # tick marks joined by a thin ring
    big=r>30; a0,sp=(212,244) if big else (150,120); o=[cut(cyl((0,0,-46.6),(0,0,1),r-1.6,.5),[cyl((0,0,-47),(0,0,1),r-2.4,2)])]
    for i_ in range(n_+1): L=(7 if i_%(4 if big else 4)==0 else 4)*(1 if big else .7); o.append(turn(box(r-2-L,-.45 if i_%4 else -.8,-46.6,r-1.8,.45 if i_%4 else .8,-46.1),0,0,a0-sp*i_/n_))
    return turn(fuse(o[0],o[1:]),cx,cy,0)
def needle(cx,cy,r,n_): big=r>30; dy=0 if big else -r*.35; return turn(fuse(cyl((0,0,-46.4),(0,0,1),r*.13,3.4),[box(-r*.2,-.9,-44.6,r*(.86 if big else .95),.9,-43.6)]),cx,cy+dy,207 if big else 150)
circ_=lambda q,g=0:Polygon([(q[0]+(q[2]+g)*np.cos(t),q[1]+(q[2]+g)*np.sin(t)) for t in np.linspace(0,2*np.pi,73)[:-1]])
base=loft([rg(1,-9.5,-47),rg(.985,-6,-83)]); lcd=sbox_(ds[0][0]-.55*R,ds[0][1]-.92*R,ds[0][0]+.55*R,ds[0][1]-.66*R); win=sbox_(cx_-.44*R,cy_+.86*R,cx_+.44*R,cy_+1.1*R)
face=e2.buffer(-11).intersection(sbox_(-500,cy_-1.12*R,500,500)); ar=[Polygon([(cx_+s_*R*(2.45),cy_+.5*R),(cx_+s_*R*2.28,cy_+.64*R),(cx_+s_*R*2.28,cy_+.56*R),(cx_+s_*R*2.12,cy_+.56*R),(cx_+s_*R*2.12,cy_+.44*R),(cx_+s_*R*2.28,cy_+.44*R),(cx_+s_*R*2.28,cy_+.36*R)]) for s_ in(1,-1)]
face=face.difference(unary_union([circ_(q,.4) for q in ds]+[win]+ar)); print('face pieces',face.geom_type)
put('instrument_cluster','Instrument cluster',fuse(base,[loc(x) for q in ds for x in [cut(cyl((q[0],q[1],-47.2),(0,0,1),q[2]+1.6,3.4),[cyl((q[0],q[1],-46.8),(0,0,1),q[2],9)])]]+[loc(x) for x in sharp(lcd.difference(lcd.buffer(-1)),-47.2,-45.6)]+[loc(cyl((cx_-2.2*R,cy_-.92*R,-47.2),(0,0,1),3.2,7))]),'151617',src='manual')
put('cluster_face','Instrument cluster, silver face',[loc(x) for x in sharp(max(face.geoms,key=lambda g:g.area) if hasattr(face,'geoms') else face,-47,-45.4)],'a9adb0',src='manual')
put('cluster_markings','Instrument cluster, scales and needles',[loc(f(*q)) for f in(marks,needle) for q in ds],'e8e6de',src='manual')
def clip(P,n,up=(0,0,1)):
    n=np.array(n,float);n/=np.linalg.norm(n); u=np.cross(up,n);u/=np.linalg.norm(u); t=gp_Trsf(); t.SetTransformation(gp_Ax3(P3(P),gp_Dir(*map(float,n)),gp_Dir(*map(float,u))),gp_Ax3())
    s=fuse(box(-7,-8.5,.2,7,8.5,1.2),[box(-7,7.5,-6,7,8.5,1.2),box(-7,-8.5,-6,7,-7.5,1.2),cyl((0,0,1),(0,0,1),4,1.2)]); s=cut(s,[cyl((0,0,-3),(0,0,1),2.1,9)]); return mv(s,t)
def skinn(g,P): a,b,_=g.to(np.asarray(P)[None]); e=.5; X=g.ev(a,b)[0]; n=np.cross(g.ev(a+e,b)[0]-X,g.ev(a,b+e)[0]-X); return X,n/np.linalg.norm(n)
cl=[]
for uv in((271,868),(492,853)): X=px(d,[uv])[0]+[0,1.2,0]; cl.append(clip(X,(.35 if uv[0]<300 else .3,1,0)))
X=on(np.array([[775.,836]]),y=1078.)[0]; cl.append(clip(X,(0,1,.1)))
for uv in((538,603),(690,600)): cl.append(clip(on(np.array([uv],float),y=1040.)[0],(0,1,.25)))
X=on(np.array([[1213.,840]]),y=1086.)[0]; cl.append(clip(X,(.35,1,.1)))
put('spring_nuts','Spring nut clip',cl,BRS)
# little legs that hold the two free clips
lg=[]
for uv,y,g,A in(((775,836),1078.,d,dA),((1213,840),1086.,p,pA)):
    X=on(np.array([uv],float),y=y)[0]; lg+=[box(X[0]-(26 if uv[0]>1000 else 9),X[1]-3.2,X[2]-10,X[0]+9,X[1]-.4,X[2]+26)]
lg=[main(cut(x,[A]))[0] for x,A in zip(lg,(dA,pA))]; 
def socket(uv,y,w,h,A,n=(0,1,.05)):
    X=on(np.array([uv],float),y=y)[0]; o=cut(box(X[0]-w/2,X[1]-20,X[2]-h/2,X[0]+w/2,X[1]+1.5,X[2]+h/2),[box(X[0]-w/2+2,X[1]-17,X[2]-h/2+2.2,X[0]+w/2-2,X[1]+5,X[2]+h/2-2)]); o=fuse(o,[box(X[0]+k-1,X[1]-9,X[2]-h/2+1,X[0]+k+1,X[1]-1,X[2]-h/2+6) for k in(-3.2,3.2)])
    return main(cut(o,[A]))[0]
put('clip_legs','Clip leg, lower edge',lg,BLK2); put('clip_sockets','Clip socket, foot of the leg',[socket((924,843),1093.,19,22,dA),socket((1233,838),1092.,15,24,pA)],BLK2)
# ---------- passenger cover and airbag lid
st=p.lift(on(np.array([(1239,838)],float),y=1094.)); OP=outline(p,-1,np.vstack([p.lift(on(np.array([(1266,836.)]),y=1093.)),st])).buffer(-G/2,join_style=2)
lid=Polygon(flat(p,p.lid)); hP=[lid.buffer(1.2),poly(p,oP),rp(p,vP,4).buffer(-1.2)]
fa,fs=frame_(p,vP,(-36,74)) if not ONLY or 'passenger_cover' in ONLY else ([],[]); put('passenger_cover','Dash cover, passenger side (51458399940)',main(cut(fuse(main(common(pS,prism(p,OP.difference(unary_union(hP)),900,1650)))[0],fa),fs))[0],BLK)

LG=main(common(layer2(resample(p,lambda P:.4-1.3*np.clip(1-dist(P,fill(p.lid,True))[0]/3.5,0,1)**2),0,1,resample(p),-3.4,2),prism(p,lid.buffer(-.9),900,1650)))[0]
def letters(txt,uv,width):
    from matplotlib.textpath import TextPath; from matplotlib.font_manager import FontProperties
    X=p.hit(np.array([uv],float))[0][0]; a_,b_,_=p.to(X[None]); e_=.5; n=np.cross(p.ev(a_+e_,b_)[0]-X,p.ev(a_,b_+e_)[0]-X); n/=np.linalg.norm(n); n=n if n[2]>0 else -n; u=np.array([-1.,0,0]); u-=n*(u@n); u/=np.linalg.norm(u); t=gp_Trsf(); t.SetTransformation(gp_Ax3(P3(X),gp_Dir(*map(float,n)),gp_Dir(*map(float,u))),gp_Ax3())
    g=None
    for q in TextPath((0,0),txt,size=10,prop=FontProperties(family='DejaVu Sans',weight='bold')).to_polygons(): q=Polygon(q).buffer(0); g=q if g is None else g.symmetric_difference(q)
    x0,y0,x1,y1=g.bounds; g=affinity.scale(affinity.translate(g,-(x0+x1)/2,-(y0+y1)/2),width/(x1-x0),width/(x1-x0),origin=(0,0)); return [mv(x,t) for x in sharp(g.simplify(.05),-1.2,1.0)]
put('airbag_lid','Passenger airbag lid (51458401073)',fuse(LG,letters('AIRBAG',(1622,641),36)),'26282b')
flg=main(common(layer(p,-3.6,-6,2),prism(p,lid.buffer(13).difference(lid.buffer(-9)).intersection(OP.buffer(-3)),900,1650))); flg=[x for x in flg]
put('airbag_lid_frame','Airbag lid, seat behind the gap',cut(flg[0],prism(p,poly(p,oP).buffer(4),900,1650)),BLK2)
# ---------- outlets at the ends of the windshield
BARS=[((1653,619),(1675,589)),((1668,626),(1690,594)),((1683,630),(1704,599)),((1698,633),(1718,605)),((1712,634),(1731,610))]
def outlet(P,A,sx):
    pl=Plane(P,(0,.5,.8)); w=Polygon(pl.to(P)).buffer(-.7); i=w.buffer(-2.6); fr=under(pl.pr(w.buffer(4).difference(i),-15,12),A)[0]; L=[]; f=lambda uv:pl.to((lambda q:q if sx<0 else mir(q))(outplane(uv,0)))
    B0,B1=f(list(BARS[0])),f(list(BARS[-1])); far=lambda a,b,s_:Polygon([a+(a-b)*3,b+(b-a)*3,b+(b-a)*3+s_,a+(a-b)*3+s_]); st=(B1.mean(0)-B0.mean(0)); st*=200/np.linalg.norm(st)
    L+=pl.pr(w.buffer(-.2).difference(w.buffer(-3.2)),-9,-.3)
    for ab in BARS: L+=pl.pr(LineString(f(list(ab))).buffer(6,cap_style=2).buffer(-5.2).intersection(w.buffer(-2)),-14,-1.1)
    for a,b_,s_ in((B0[0],B0[1],-st),(B1[0],B1[1],st)): L+=pl.pr(far(a,b_,s_).intersection(w.buffer(-2)),-3.4,-1.1)
    L+=[cut(pl.pr(w.buffer(-1.5),-34,-8)[0],pl.pr(w.buffer(-3.4),-36,-6))]; return fuse(fr,L)
put('window_outlet_left','Side window outlet, left (64228399935)',outlet(oD,dA,1),BLK2); put('window_outlet_right','Side window outlet, right (64228399936)',outlet(oP,pA,-1),BLK2)
# ---------- louvred vents
def louvre(pl,w,n,deep=46,div=None,tilt=-14,A=None,wf=None):
    i=w.buffer(-5,join_style=2); fr=pl.pr(w.difference(i),-deep,-1)[0]; x0,y0,x1,y1=i.bounds; L=[]
    ys=np.linspace(y0,y1,n+2)[1:-1]
    for y in ys:
        s=sbox_(x0-1.5,y-9,x1+1.5,y+9).intersection(i.buffer(1.5)); q=box(float(s.bounds[0]),-.8,-11,float(s.bounds[2]),.8,11); t=gp_Trsf(); t.SetRotation(gp_Ax1(gp_Pnt(0,0,0),gp_Dir(1,0,0)),np.radians(tilt)); q=mv(q,t); t=gp_Trsf(); t.SetTranslation(gp_Vec(0,float(y),-16)); L.append(mv(mv(q,t),pl.t))
    for x in(div or []): L.append(mv(box(x-4.5,y0-1,-30,x+4.5,y1+1,-3),pl.t)); L.append(mv(cyl((x-2.5,(y0+y1)/2,-9),(1,0,0),10,5),pl.t))
    if A is not None: L+=under(pl.pr((wf or w).buffer(6).difference(i),-22,14),A)[:1]
    return fuse(fr,L)
from shapely.geometry import box as sbox_
# Vent layout read from the owner's photo of the loose vents: crowned face, slats in rounded windows, upright vanes behind,
# a ribbed slider on the middle slat, one thumbwheel with 0 / I marks.
def vent(pl,w,windows,wheel,A=None,deep=46,n=7,crown=4.5,flange=None):
    x0,y0,x1,y1=w.bounds; ym=(y0+y1)/2; H=(y1-y0)/2; R=(H*H+crown*crown)/(2*crown); zc=1.5-R; zf=lambda y:zc+np.sqrt(max(R*R-(y-ym)**2,1))
    loc=lambda s:mv(s,pl.t); at=lambda P,x=None,y=None:(lambda q:(q.bounds[1],q.bounds[3]) if x is not None else (q.bounds[0],q.bounds[2]))(P.intersection(LineString([(x,-500),(x,500)] if x is not None else [(-500,y),(500,y)])))
    ya=np.linspace(y0-3,y1+3,41); t=gp_Trsf(); t.SetTransformation(gp_Ax3(gp_Pnt(0,0,0),gp_Dir(1,0,0),gp_Dir(0,1,0)),gp_Ax3())
    face=mv(sharp(Polygon(np.r_[np.c_[ya,[zf(y) for y in ya]],[[y1+3,-deep-3],[y0-3,-deep-3]]]),x0-6,x1+6)[0],t)
    body=main(common(sharp(w,-deep,8)[0],[face]))[0]
    wh0,wh1=wheel; cuts=[]; add=[]
    OP=[]
    for a,b_ in windows: o=w.buffer(-4.6).intersection(affinity.translate(w,0,-6)).intersection(sbox_(a,-300,b_,300)); OP.append(o.buffer(-1.6).buffer(1.6)); cuts+=sharp(OP[-1],-deep-2,8)
    xm=(wh0+wh1)/2; wy0,wy1=at(w,x=xm); ws=sbox_(wh0,wy0+5,wh1,wy1-5.6).buffer(-1.4).buffer(1.4); cuts+=sharp(ws,-deep+3,8)
    body=cut(body,cuts); hw=(wy1-wy0-10.6)/2; yw=(wy0+wy1-.6)/2
    for o in OP:
        a,lo,b_,hi=o.bounds; a0,b0=a,b_; ys=np.linspace(lo,hi,n+2)[1:-1]
        for k,y in enumerate(ys):
            a,b_=at(o,y=y)
            q=fuse(box(a-.6,-.7,-13,b_+.6,.7,-1),[cyl((a-.6,0,-1),(1,0,0),.95,b_-a+1.2)]); t=gp_Trsf(); t.SetRotation(gp_Ax1(gp_Pnt(0,0,0),gp_Dir(1,0,0)),np.radians(-12)); q=mv(q,t); t=gp_Trsf(); t.SetTranslation(gp_Vec(0,float(y),float(zf(y)-1.7))); add.append(mv(q,t))
            if k==n//2:
                xs=a+(b_-a)*.36; z=float(zf(y)); add.append(box(xs-8,y-2.1,z-8,xs+8,y+2.1,z-.2)); add+=[box(xs+d-.45,y-2.1,z-1,xs+d+.45,y+2.1,z+.6) for d in np.arange(-6.6,7,2.2)]
        a,b_=a0,b0; m=max(3,int(round((b_-a)/12))); vy=lambda x:at(o,x=x); add+=[box(x-.6,vy(x)[0]-.6,-34,x+.6,vy(x)[1]+.6,-19) for x in np.linspace(a,b_,m+2)[1:-1]]
    rw=min(hw+3,27); cz=float(zf(yw))+1.6-rw; W=cyl((wh0+.5,yw,cz),(1,0,0),rw,wh1-wh0-1)
    g=[]; 
    for th in np.radians(np.arange(-54,55,6)): g.append(cyl((wh0,yw+(rw+.35)*np.sin(th),cz+(rw+.35)*np.cos(th)),(1,0,0),.7,wh1-wh0))
    W=cut(W,g); add+=[W,cyl((wh0-1.5,yw,cz),(1,0,0),2.2,wh1-wh0+3)]
    y0,y1=wy0,wy1; Oz=flange is None; c0=y0+2.5 if Oz else y1-2.9; r0=1.95 if Oz else 1.5; o=LineString([(r0*np.cos(t)*.68+xm,r0*np.sin(t)+c0) for t in np.linspace(0,2*np.pi,33)]).buffer(.3); z=float(zf(c0)); t0=y1-4. if Oz else y0+1.2; z2=float(zf(t0+1.4)); add+=[sharp(o,z-1.2,z+.3)[0],box(xm-.35,t0,z2-1.2,xm+.35,t0+2.7,z2+.3)]
    s=fuse(body,add); s=loc(s)
    if flange is not None:   # trim to the cover first, then add the hidden flange that closes the gap round the opening
        c_=TopoDS_Shape(); BRepTools.Read_s(c_,f'out/{flange}.0.brep',BRep_Builder()); s=main(cut(s,[c_]),.03)[0]
        s=fuse(s,under([mv(x,pl.t) for x in sharp(fl_(w).difference(w.buffer(-2.5 if w is OUT_ else -3.1,join_style=2)),-26 if w is OUT_ else -27,14)],A)[:1])
    return s
plD=Plane(vD,(0,1,0)); wD=rnd(Polygon(plD.to(vD)),4).buffer(-2.4); sgn=np.sign(plD.u[0]); half=sbox_(-300,-300,300,300)
x0,_,x1,_=wD.bounds; cutx=x1-(x1-x0)*.68 if sgn>0 else x0+(x1-x0)*.68
out=wD.intersection(sbox_(cutx+.6,-300,300,300) if sgn>0 else sbox_(-300,-300,cutx-.6,300)); inn=wD.difference((sbox_(cutx-.6,-300,300,300) if sgn>0 else sbox_(-300,-300,cutx+.6,300)))
fl_=lambda w:w.buffer(8.4,join_style=2) if w is not OUT_ else w.buffer(9,join_style=2).intersection(sbox_(cutx+.6,-300,300,300) if sgn>0 else sbox_(-300,-300,cutx-.6,300))
OUT_=rnd(out,2)
def side(pl,w,sg,nm,t_,A):   # wheel on the side nearest the car's centre
    a,_,b_,_=w.bounds; c=1 if (pl.u[0]>0)==(sg>0) else -1    # local direction that points outboard
    if c>0: wh=(a+4,a+12); win=[(a+16,b_-6)]
    else: wh=(b_-12,b_-4); win=[(a+6,b_-16)]
    put(nm,t_,vent(pl,w,win,wh,A=A,n=6,flange='driver_cover' if sg>0 else 'passenger_cover'),BLK2,src='photo')
def switch():
    ic=inn.centroid; up_=inn.intersection(sbox_(-300,ic.y+2,300,ic.y+16)).bounds; X,Y=(up_[0]+up_[2])/2,ic.y+9; kr=min(15.5,(up_[2]-up_[0])/2-1.5)/15.5; print('knob',kr); base=[mv(x,plD.t) for x in sharp(rnd(inn,2),-24,-1)][0]; base=cut(base,[mv(x,plD.t) for x in sharp(inn.buffer(-2.2,join_style=2),-26,-3.5)]); rg_=lambda r,q=48:Polygon([(X+r*np.cos(t),Y+r*np.sin(t)) for t in np.linspace(0,2*np.pi,q+1)[:-1]])
    k=[mv(cyl((X,Y,-6),(0,0,1),15.5*kr,6.2),plD.t),mv(cyl((X,Y,-3),(0,0,1),13*kr,9.5),plD.t)]; s=fuse(base,k)
    s=cut(s,[mv(cut(cyl((X,Y,1.6),(0,0,1),14.2*kr,.9),[cyl((X,Y,1),(0,0,1),12.2*kr,3)]),plD.t)]+[mv(cyl((X+13.3*kr*np.cos(t),Y+13.3*kr*np.sin(t),2.5),(0,0,1),.8,9),plD.t) for t in np.linspace(0,2*np.pi,25)[:-1]])
    grip=[mv(box(X-12*kr,Y-2.6,5,X+12*kr,Y+2.6,11),plD.t),mv(box(X-.5,Y+3.5,6,X+.5,Y+11*kr,6.9),plD.t)]
    b=[mv(rboxat(X+d,Y-25,11*kr,7.5),plD.t) for d in(-6.3*kr,6.3*kr)]
    s=fuse(s,grip+b); c_=TopoDS_Shape(); BRepTools.Read_s(c_,'out/driver_cover.0.brep',BRep_Builder()); s=main(cut(s,[c_]),.03)[0]
    q=inn.buffer(9,join_style=2).intersection(sbox_(-300,-300,cutx-.6,300) if sgn>0 else sbox_(cutx+.6,-300,300,300)).difference(inn.buffer(-2,join_style=2))
    return fuse(s,under([mv(x,plD.t) for x in sharp(q,-24,14)],dA)[:1])
def rboxat(x,y,w,h): return sharp(sbox_(x-w/2,y-h/2,x+w/2,y+h/2).buffer(-1).buffer(1),-5,1.4)[0]
put('light_switch','Light switch panel and knob',switch(),BLK2,src='drawing')
plP=Plane(vP,(0,1,0)); wP=rnd(Polygon(plP.to(vP)),4).buffer(-2.4)
def lipped(*a,**k):   # profile in car axes (Y,Z), read off the scan of the centre stack, brought back to the build frame
    s=vent(*a,**k); f=lambda y0,y1,z,r,n:[(y0+(y1-y0)*0+r*np.sin(t),z-r*np.cos(t)) for t in np.linspace(0,np.pi,n)]
    P=[(1096,745.6),(1099.2,745.6),(1099.2,731.2),(1102.6,731.2),(1103.3,732.4),(1103.3,734.4),(1101.9,735.2)]
    P+=[(1101.9+2.5*np.sin(t),738.7-3.5*np.cos(t)) for t in np.linspace(.15,np.pi-.15,13)]+[(1101.7,742.4),(1101.7,743.8),(1102.6,744.8),(1102.4,750.4),(1096,751.2)]
    import json; M=np.array(json.load(open('seat0.json'))); Q=np.linalg.solve(M[1:,1:3],(np.array(P)-M[1:,3]).T).T; print('lip',Q.min(0),Q.max(0))
    l=mv(sharp(Polygon(Q),-102.1,102.1)[0],yzx()); return fuse(s,[l]+[box(sx*100.8-1.3,1036,738,sx*100.8+1.3,1066,803) for sx in(1,-1)])
def yzx():   # local x,y,z -> car y,z,x
    t=gp_Trsf(); t.SetValues(0,0,1,0,1,0,0,0,0,1,0,0); return t
cv=np.array([[100,1077,804.5],[-100,1077,804.5],[-100,1078,754],[100,1078,754.]]); plC=Plane(cv,(0,1,0)); put('center_vent','Center air vent (64228397713)',lipped(plC,rnd(Polygon(plC.to(cv)),3).buffer(-.3),[(-93,-7.5),(7.5,93)],(-4.7,4.7),deep=60),BLK2,src='scan')
# ---------- ducts: center throat; side ducts sized from the loose duct in the owner's photo (round ribbed collar to a wide flat mouth)
def sup(c,u,v,a,b,e,m=96): th=np.linspace(0,2*np.pi,m+1)[:-1]; k=2/e; return np.array(c)+np.outer(a*np.sign(np.cos(th))*np.abs(np.cos(th))**k,u)+np.outer(b*np.sign(np.sin(th))*np.abs(np.sin(th))**k,v)
def tube(st,th=2.):  # stations (centre,u,v,half width,half height,roundness)
    f=lambda o,ex:loft([sup(c+(ex if k==len(st)-1 else -ex if k==0 else 0)*np.array(ax),u,v,a-o,b-o,e) for k,(c,u,v,a,b,e,ax) in enumerate(st)],False); return cut(f(0,0),[f(th,1.5)])
import back
put('center_duct','Center air duct',back.center(),BLK2,src='manual'); put('center_vent_seal','Felt ring behind the center vent',back.seal(),'8f8f8a',src='manual')
put('side_duct_left','Side air duct, left',back.side(1),BLK2,src='manual'); put('side_duct_right','Side air duct, right',back.side(-1),BLK2,src='manual')
_ol=Plane(oD,(0,.5,.8)); put('window_duct_left','Window outlet duct, left',back.demist(1,_ol.o,_ol.n),BLK2,src='manual'); put('window_duct_right','Window outlet duct, right',back.demist(-1,_ol.o,_ol.n),BLK2,src='manual')
def recut(nm,pl,w,sx):   # earlier vent with the deep box behind the vanes taken off, round neck put on
    c_=TopoDS_Shape(); BRepTools.Read_s(c_,f'keep/{nm}.0.brep',BRep_Builder()); s=main(cut(c_,[mv(x,pl.t) for x in sharp(w.buffer(30),-90,-35.5)]))[0]; return fuse(s,[back.collar(pl,w,sx)])
put('side_vent_left','Side air vent, left (64228397715)',recut('side_vent_left',plD,OUT_,1),BLK2); put('side_vent_right','Side air vent, right (64228397716)',recut('side_vent_right',plP,wP,-1),BLK2)
put('side_vent_seal','Felt ring behind the side vent',[back.felt(1),back.felt(-1)],'8f8f8a',src='manual')
put('cover_brackets','Cover bracket with speed nut',back.brackets(),BLK2,src='manual')
# ---------- defroster strip under the windshield
S_=HF(0,(-640,640),(-860,-560),5); xx=np.linspace(-620,620,120); wd=lambda x:np.interp(np.abs(x),[0,300,480,600],[54,50,36,22])
for f,dz in((0,0),(.35,1.5),(.7,1),(1,-5)): S_.add(np.c_[xx,yb(xx)-1.2-f*wd(xx),zb(xx)+dz*wd(xx)/54],.6)
S_.solve(); b=np.linspace(-598,598,90); bi=np.sort(np.r_[b,[-519.6,-519.2,519.2,519.6]]); yi=np.where(np.abs(bi)>519.4,np.maximum(yb(bi)-.8,np.interp(np.abs(bi),SM[:,0],SM[:,1])-1.4),yb(bi)-.8); st=Polygon(np.r_[np.c_[bi,-yi],np.c_[b,-yb(b)+wd(b)][::-1]])   # past the pad's ends the strip reaches the cover
mid=lambda x,f:np.c_[x,-(yb(x)-f*wd(x))]
slots=[LineString(mid(np.linspace(x-46,x+46,14),.42)).buffer(3.2) for c_ in(66,176,350,458) for x in(c_,-c_)]
caps=[(0,.45),(258,.45),(-258,.45),(548,.5),(-548,.5)][:1]+[(548,.5),(-548,.5)]
hol=[Polygon([(x+9*np.cos(t),mid(np.array([x]),f)[0,1]+9*np.sin(t)) for t in np.linspace(0,2*np.pi,40)[:-1]]) for x,f in caps]
sls=layer(S_,0,-3,1); put('front_panel','Ribbed panel under the front edge',back.tray(S_,wd,layer,prism),BLK2,src='manual')
for nm,t_,a,b_ in(('defrost_strip_left','Defroster strip, left',299.8,640),('defrost_strip_center','Defroster strip, center',-298.2,298.2),('defrost_strip_right','Defroster strip, right',-640,-299.8)):
    q=st.intersection(sbox_(a,-1000,b_,-500)).difference(unary_union(slots+hol)); put(nm,t_,main(common(sls,prism(S_,q,600,1100))),BLK)
sc=[]
for x,f in caps:
    q=mid(np.array([x]),f)[0]; X=S_.ev(q[:1],q[1:])[0]; a_,b_=S_.f.ev(q[0],q[1],dx=1),S_.f.ev(q[0],q[1],dy=1); n=np.array([-a_,b_,1.]); n/=np.linalg.norm(n); sc.append(cyl(X-n*2.4,n,8.2,2.9))
put('dash_screw_cap','Dash screw cap (51458399931)',sc,BLK2)
if FL: put('cover_flange','Dashboard, screw flange under the covers',[main(cut(cut(x,[dS]),[pS]))[0] for x in FL],BLK2)
os.makedirs('out',exist_ok=True)
for n,q in PARTS.items():
    for i,s in enumerate(q['solids']):
        BRepTools.Write_s(s,f'out/{n}.{i}.brep'); BRepMesh_IncrementalMesh(s,.25,False,.2,True); w=StlAPI_Writer(); w.ASCIIMode=False; w.Write(s,f'out/{n}.{i}.stl')
    json.dump(dict(title=q['title'],n=len(q['solids']),col=q['col'],src=q['src']),open(f'out/{n}.json','w'))
print('total',time.time()-T0_)
