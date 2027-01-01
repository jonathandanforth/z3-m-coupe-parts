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
    q=(s if isinstance(s,list) else [s]) if n in MANY else main(s,keep) if not isinstance(s,list) else [x for y in s for x in main(y,keep)]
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
MANY={'cluster_markings','cluster_needles','cluster_blue_marks','light_switch_symbols','vent_marks'}
BLK='232528';BLK2='1b1c1f';BRS='c9a23a'
from relief import *
def outplane(uv,n):
    from scipy.interpolate import CubicSpline
    q=np.array(uv,float)
    if n: c=np.r_[q,q[:1]]; s=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; q=CubicSpline(s,c,bc_type='periodic')(np.linspace(0,s[-1],n+1)[:-1])
    A=mir(np.array([[616,891,794],[525,866,826],[544,919,795]],float)); m=np.cross(A[1]-A[0],A[2]-A[0]); r=ray(q); return C+r*(((A[0]-C)@m)/(r@m))[:,None]
from clean import *
_t,_i=(1640,583.5),(1685,634)
OUTP=loop([ln([_t,(1672,590.5),(1703,600),(1732,611.5),(1756,625)]),ln([(1756,625),(1749,634)],5),ln([(1749,634),_i]),ln([_i,_t])],[7,5,5,13],1.5)
SVD=loop([ln([(152,742),(323,735)]),ln([(323,735),(334,821)]),ln([(334,821),(169,838)]),ln([(169,838),(152,742)])],[4,15,7,4],3.)
SVP=loop([ln([(1801,660),(1693,664)]),ln([(1693,664),(1690,743.5)]),ln([(1690,743.5),(1786,743.5)]),ln([(1786,743.5),(1801,660)])],[3,5,4,3],3.)

oP=outplane(OUTP,0); oD=d.lift(mir(oP)); oP=p.lift(oP); 
vD,vP=px(d,SVD),px(p,SVP)
PK=[px(d,q) for q in([(394,804),(476,800),(485,832),(413,840)],[(754,790),(838,787),(836,816),(764,822)])]
import hashlib; KEY=hashlib.md5(b''.join(open(f,'rb').read() for f in('relief.py','pods.py','hf.py','pods.pkl'))+repr(OUTP.tolist()+SVD.tolist()+SVP.tolist()).encode()).hexdigest()[:8]; os.makedirs('cache',exist_ok=True)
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
    for off,r,l,o in((1.5,2.3,-1.35,add),(4.6,.7,.35,sub)):
        c=f(off); q=onskin(g,pl,c[:-1],l); n=len(q)//2; o+=[pipe(np.r_[q[:n+2:2],q[n+2:n+3]],r),pipe(np.r_[q[n-1::2],q[:2]],r-.07)]
    X0,_,X1,_=w.bounds; ob=(pl.u[0]>0)==(P[:,0].mean()>0); x=np.linspace(X0+(9 if ob else 7),X1-(7 if ob else 9),24); yb_=[min(y for _,y in w.buffer(9.5).intersection(LineString([(k,-200),(k,200)])).coords) for k in x]; add.append(pipe(onskin(g,pl,np.c_[x,yb_],-.6),2.))
    return add,sub
def mvol(s):   # volume from a mesh: the exact integrator is unreliable on these trimmed skins
    import tempfile,trimesh; from OCP.BRepTools import BRepTools as BT; BT.Clean_s(s); BRepMesh_IncrementalMesh(s,.35,False,.3,True); f=tempfile.mktemp(suffix='.stl'); w=StlAPI_Writer(); w.ASCIIMode=False; w.Write(s,f); m=trimesh.load(f); os.remove(f); BT.Clean_s(s); return m.volume
def careful(s,add,sub):   # one bead at a time, each result checked, nudged tolerance if the boolean slips
    v0=mvol(s); print('base',round(v0/1e3,1),flush=True)
    for K,L in((BRepAlgoAPI_Fuse,add),(BRepAlgoAPI_Cut,sub)):
        for i,x in enumerate(L):
            for z in(0,.004,.01):
                r=main(bop(K,[s],[x],z)); r=max(r,key=vol) if r else None
                v1=mvol(r) if r is not None else 0; print(K.__name__,i,z,round(v1/1e3,2),flush=True)
                if r is not None and abs(v1-v0)<1.1*vol(x)+150 and BRepCheck_Analyzer(r).IsValid(): s=r; v0=v1; break
            else: print('bead left out',K.__name__,i,[round(vol(x)/1e3,2)],flush=True)
    return s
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
fa,fs=frame_(d,vD,(-92,25)) if not ONLY or 'driver_cover' in ONLY else ([],[]); put('driver_cover','Instrument surround, driver side (51458399919)',careful(cov[0],fa,fs),BLK)
# switch pockets
for i,q in enumerate(PK):
    pl=Plane(q,(0,1,.1)); w=rnd(Polygon(pl.to(q)),3); o=pl.pr(w.buffer(2),-24,30)[0]; o=cut(o,pl.pr(w.buffer(-.2),-12,40)); o=fuse(o,pl.pr(w.buffer(-3.2,join_style=2),-13,-3.2)+pl.pr(w.buffer(-5.5,join_style=2).intersection(sbox_(-300,w.bounds[1],300,w.bounds[1]+8)),-4,-2.4) if i else [mv(cyl((-2,-1,-13),(0,0,1),3.6,4.5),pl.t)]); put(('aim_control_cover','fog_switch_cover')[i],('Headlight aim control cover (51458400289)','Fog lamp switch cover (51458400290)')[i],fuse(pl.pr(w.buffer(-.7),-3.,-.8)[0],pl.pr(w.buffer(-.7).difference(w.buffer(-2.1)),-10.5,-2.5)+pl.pr(sbox_(w.bounds[0]+7,w.centroid.y-.7,w.bounds[2]-7,w.centroid.y+.7),-1,-.3) if i==0 else pl.pr(sbox_(w.bounds[0]+7,w.centroid.y-.7,w.bounds[2]-7,w.centroid.y+.7),-1,-.3)),BLK2,src='estimate'); put(f'switch_pocket_{i+1}',f'Switch pocket {i+1}, lower edge',under(o,dA),BLK2,keep=.1)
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
def turn(s,cx,cy,a): t=gp_Trsf(); t.SetRotation(gp_Ax1(gp_Pnt(0,0,0),gp_Dir(0,0,1)),np.radians(a)); t2=gp_Trsf(); t2.SetTranslation(gp_Vec(float(cx),float(cy),0)); return mv(mv(s,t),t2)
from matplotlib.textpath import TextPath; from matplotlib.font_manager import FontProperties
CP=type('Many',(),{}); 
def many(L):   # many small loose pieces kept as one named body
    c=TopoDS_Compound(); B_=BRep_Builder(); B_.MakeCompound(c); [B_.Add(c,x) for x in L]; return c
def tx(t,h,x=0,y=0,sx=1.,w=700,gap=0):   # text centred on x,y with capital height h
    fp=FontProperties(fname=f'rc{w}.ttf'); o=[]; X_=0
    for ch in t:
        if ch==' ': X_+=2.4; continue
        g=None
        for q in TextPath((0,0),ch,size=10,prop=fp).to_polygons(closed_only=True):
            q=Polygon(q).buffer(0); g=q if g is None else g.symmetric_difference(q)
        x0,_,x1,_=g.bounds; o.append(affinity.translate(g,X_-x0)); X_+=x1-x0+.75+gap
    g=unary_union(o); k=h/7.11; x0,_,x1,_=g.bounds; return affinity.translate(affinity.scale(affinity.translate(g,-(x0+x1)/2,-3.555),k*sx,k,origin=(0,0)),x,y).simplify(h*.006)
rad=np.radians
def pol(a,r,c=(0,0)): return (c[0]+r*np.cos(rad(a)),c[1]+r*np.sin(rad(a)))
def tick(a,r0,r1,w,c=(0,0)): p_,q_=pol(a,r0,c),pol(a,r1,c); return LineString([p_,q_]).buffer(w/2,cap_style=2)
def arc(a0,a1,r0,r1,c=(0,0)): T_=np.linspace(a0,a1,24); return Polygon([pol(t,r1,c) for t in T_]+[pol(t,r0,c) for t in T_[::-1]])
def disc(c,r,k=1.): q=Polygon([pol(t,r,c) for t in np.linspace(0,360,121)[:-1]]); return q.intersection(sbox_(c[0]-2*r,c[1]-k*r_flat(r),c[0]+2*r,c[1]+2*r)) if k<1 else q
r_flat=lambda r:r
def dial_ink(kind,R):   # printed marks of one dial, in units of its own radius: white, red, blue
    W,Rd,B=[],[],[]
    if kind=='mph':
        A=lambda v:186.5-1.4936*(v-20)
        for v in range(10,161,5): W.append(tick(A(v),.945,.825 if v%10==0 else .84,.034 if v%10==0 else .010)) if v!=55 else Rd.append(tick(A(v),.945,.84,.012))
        for v in range(20,161,20): W.append(tx(str(v),.108,*pol(A(v),.735 if v<150 else .715)))
        for v in range(20,261,10): W.append(tick(A(v/1.609),.57,.51 if v%20==0 else .535,.011))
        for v in range(20,261,20): W.append(tx(str(v),.074,*pol(A(v/1.609),.452)))
        W+= [tx('km/h',.05,0,.275,w=600),tx('MPH',.075,0,-.27),tx('SAE',.036,0,-.363)]
    if kind=='rpm':
        A=lambda v:182.3-30*(v-1) if v>=1 else 182.3+25.2*(1-v)
        red=[]
        for h in range(0,17):
            v=h/2; (red if v>=7 else W).append(tick(A(v),.945,.825 if h%2==0 else .855,.034 if h%2==0 else .011))
        for v in range(0,9): W.append(tx(str(v),.118,*pol(A(v),.725)))
        z=arc(A(6.72),A(8),.845,.945).union(Polygon([pol(A(6.45),.945),pol(A(6.72),.945),pol(A(6.72),.845)])).difference(unary_union(red).buffer(.012)); W+=red; Rd.append(z)
        W+=[tx('1/min',.066,0,.42),tx('x1000',.066,0,.31)]
        m=tx('M',.115,.075,-.53,sx=1.35); sl=lambda x:Polygon([(x,-.5875),(x+.042,-.5875),(x+.085,-.4725),(x+.043,-.4725)]); W.append(affinity.skew(m,14,0)); B+=[sl(-.175),sl(-.125)]; Rd.append(sl(-.075))
    if kind in('fuel','temp'):
        c=(0,-.45); A=lambda f:127.5-80*f
        for f in(0,.25,.5,.75,1): W.append(tick(A(f),.98,.84 if f in(0,.5,1) else .87,.034 if f in(0,.5,1) else .026,c))
        if kind=='fuel':
            Rd.append(arc(A(.02),A(.17),.85,.97,c)); W+=[tx('0',.13,-.665,.42),tx('1/2',.12,0,.68),tx('1/1',.13,.68,.42),tx('UNLEADED GASOLINE',.105,0,-.07,sx=.98),tx('ONLY',.12,0,-.80)]
            W+=[sbox_(-.10,.08,.05,.33).difference(sbox_(-.065,.21,.015,.29)),sbox_(-.13,.05,.08,.08),LineString([(.05,.17),(.10,.17),(.10,.10),(.15,.10),(.15,.24),(.09,.31)]).buffer(.013)]
        else:
            B.append(arc(A(.02),A(.17),.85,.97,c)); Rd.append(arc(A(.98),A(.83),.85,.97,c)); t_=np.linspace(-.17,.17,25)
            W+=[sbox_(-.022,.12,.022,.36),sbox_(.02,.30,.075,.32),sbox_(.02,.24,.075,.26)]+[LineString(np.c_[t_,y+.02*np.sin(t_*37)]).buffer(.012) for y in(.05,.11)]
    return W,Rd,B
R=min(W_/2/3.52,H_*.415); cx_,cy_=ce.x,ce.y+H_*.015; ds=[(cx_-1.08*R,cy_,R,'mph'),(cx_+1.08*R,cy_,R,'rpm'),(cx_-2.72*R,cy_-.39*R,.575*R,'fuel'),(cx_+2.72*R,cy_-.39*R,.575*R,'temp')]; print('cluster',round(W_,1),round(H_,1),'big dial radius',round(R,1))
FLD=.845; Z=-46.6
def dshape(q,g=0): c=disc(q[:2],q[2]+g); return c.intersection(sbox_(-900,q[1]-(FLD*q[2]+g),900,900)) if q[3] in('mph','rpm') else c
base=loft([rg(1,-9.5,-48),rg(.985,-6,-83)]); lcd=sbox_(ds[0][0]-.56*R,cy_-.80*R,ds[0][0]+.56*R,cy_-.45*R)
S1=lambda P,a_,b_:[loc(x) for x in sharp(P,a_,b_)]
rb=lambda x0,y0,x1,y1,r:sbox_(cx_+x0*R+r,cy_+y0*R+r,cx_+x1*R-r,cy_+y1*R-r).buffer(r,quad_segs=8)
wins=[rb(-.42,.86,.42,1.10,1.5),rb(-.19,-.82,.19,-.60,1.5)]; strip=[rb(-2.43,-1.16,-1.03,-.93,R*.11).union(sbox_(cx_-1.6*R,cy_-1.16*R,cx_-1.03*R,cy_-.93*R)),rb(-.98,-1.16,.98,-.93,.6),rb(1.03,-1.16,2.43,-.93,R*.11).union(sbox_(cx_+1.03*R,cy_-1.16*R,cx_+1.6*R,cy_-.93*R))]
ar=[Polygon([(cx_+s_*R*2.40,cy_+.42*R),(cx_+s_*R*2.27,cy_+.55*R),(cx_+s_*R*2.27,cy_+.47*R),(cx_+s_*R*2.16,cy_+.47*R),(cx_+s_*R*2.16,cy_+.37*R),(cx_+s_*R*2.27,cy_+.37*R),(cx_+s_*R*2.27,cy_+.29*R)]) for s_ in(1,-1)]
btn=(cx_-2.10*R,cy_-.76*R)
if not ONLY or ONLY&{'cluster_lens','instrument_cluster','cluster_face','cluster_rings','cluster_markings','cluster_needles','cluster_blue_marks'}:
    face=e2.buffer(-9.8).intersection(sbox_(-500,cy_-1.27*R,500,500)).difference(unary_union([dshape(q,1.0) for q in ds]+wins+strip+ar+[disc(btn,3.6)])).difference(disc((cx_+2.0*R,cy_-.72*R),.075*R).difference(disc((cx_+2.0*R,cy_-.72*R),.055*R)))
    fp_=sorted(face.geoms,key=lambda g:-g.area) if hasattr(face,'geoms') else [face]; print('face pieces',[round(g.area,1) for g in fp_])
    ink=[]
    for q in ds:
        f_=lambda P:affinity.translate(affinity.scale(P,q[2],q[2],origin=(0,0)),q[0],q[1]); w_,r_,b_=[[f_(P) for P in L] for L in dial_ink(q[3],q[2])]; sh=dshape(q,-1.0)
        hub=disc((q[0],q[1]-(.45*q[2] if q[2]<R else 0)),(.15 if q[2]==R else .22)*q[2]); gs=lambda u:list(u.geoms) if hasattr(u,'geoms') else [u]; cl_=lambda L,no:[k for g in gs(unary_union(L).intersection(sh).difference(no)) if g.geom_type=='Polygon' for k in gs(g.buffer(-.02,join_style=2)) if k.area>.02] if L else []
        no=hub.buffer(.3).union(lcd.buffer(.3)) if q[3]=='mph' else hub.buffer(.3); ink.append((cl_(w_,no),cl_(r_,no),cl_(b_,no),hub))
    lift=lambda k,z0,z1:[x for i_ in ink for g in i_[k] for x in S1(g,z0,z1)]
    ZT=Z+.8   # dial plates end here, the print sits .15 mm proud and .35 mm deep
    dials=[x for q in ds for x in S1(dshape(q,.6),-48.6,ZT)]; dials+=S1(lcd.difference(lcd.buffer(-1)),ZT-.1,ZT+.9)+S1(unary_union(wins+strip).buffer(.5),-48.6,Z+.5)+[loc(cyl((btn[0],btn[1],-48.6),(0,0,1),3.1,8.6))]+[x for i_ in ink for x in S1(i_[3],ZT-.1,ZT+2.6)]
    put('instrument_cluster','Instrument cluster, housing and dial plates',main(cut(fuse(base,dials+S1(e2.buffer(-5.4),-52.6,-48.15)),[x for x in lift(0,ZT-.35,ZT+3)+lift(1,ZT-.35,ZT+3)+lift(2,ZT-.35,ZT+3)])),'17181a',src='listing')
    put('cluster_lens','Instrument cluster, clear lens',fuse(S1(e2.buffer(-6.4),-41.4,-39.6)[0],S1(e2.buffer(-6.4).difference(e2.buffer(-7.9)),-47.9,-40)),'cfd9dd',src='estimate')
    put('cluster_face','Instrument cluster, dark grey mask',S1(fp_[0],-48.2,-45.0),'3b3c3e',src='listing')
    put('cluster_rings','Instrument cluster, chrome dial rings',[loft_ring(q) for q in ds] if 0 else [fuse(S1(dshape(q,.95).difference(dshape(q,-.9)),Z+.82,-44.4)[0],S1(dshape(q,.4).difference(dshape(q,-.35)),-44.5,-43.7)) for q in ds],'d4d6d8',src='listing')
    put('cluster_markings','Instrument cluster, white numbers and marks',many(lift(0,ZT-.35,ZT+.15)),'f0efe9',src='listing')
    def ndl(q,a_,c,L,bk,w):   # tapered needle, a_ = where it points
        P=Polygon([(-bk*q[2],-w),(-bk*q[2],w),(L*q[2],w*.35),(L*q[2],-w*.35)]); P=affinity.translate(affinity.rotate(P,a_,origin=(0,0)),q[0],q[1]+c*q[2]); return S1(P,ZT+2.6,ZT+3.6)
    nd=ndl(ds[0],206.7,0,.89,.22,.055*R)+ndl(ds[1],207.5,0,.86,.22,.055*R)+ndl(ds[2],127.5,-.45,.90,.26,.036*R)+ndl(ds[3],127.5,-.45,.90,.26,.036*R)
    put('cluster_needles','Instrument cluster, red needles and marks',many(nd+lift(1,ZT-.35,ZT+.15)),'e0412c',src='listing')
    put('cluster_blue_marks','Instrument cluster, blue marks',many(lift(2,ZT-.35,ZT+.15)),'2f7fc4',src='listing')
def clip(P,n,up=(0,0,1)):
    n=np.array(n,float);n/=np.linalg.norm(n); u=np.cross(up,n);u/=np.linalg.norm(u); t=gp_Trsf(); t.SetTransformation(gp_Ax3(P3(P),gp_Dir(*map(float,n)),gp_Dir(*map(float,u))),gp_Ax3())
    s=fuse(box(-7,-8.5,.2,7,8.5,1.2),[box(-7,7.5,-6,7,8.5,1.2),box(-7,-8.5,-6,7,-7.5,1.2),cyl((0,0,1),(0,0,1),4,1.2)]); s=cut(s,[cyl((0,0,-3),(0,0,1),2.1,9)]); return mv(s,t)
def skinn(g,P): a,b,_=g.to(np.asarray(P)[None]); e=.5; X=g.ev(a,b)[0]; n=np.cross(g.ev(a+e,b)[0]-X,g.ev(a,b+e)[0]-X); return X,n/np.linalg.norm(n)
cl=[]
for uv in((271,868),(492,853)): X=px(d,[uv])[0]+[0,1.2,0]; cl.append(clip(X,(.35 if uv[0]<300 else .3,1,0)))
X=on(np.array([[775.,836]]),y=1078.)[0]; cl.append(clip(X,(0,1,.1)))
print('plane',plI.o,plI.n)
for uv in((538,603),(690,600)): cl.append(clip(on(np.array([uv],float),y=965.)[0],(0,1,.25)))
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
fa,fs=frame_(p,vP,(-36,74)) if not ONLY or 'passenger_cover' in ONLY else ([],[]); put('passenger_cover','Dash cover, passenger side (51458399940)',careful(main(common(pS,prism(p,OP.difference(unary_union(hP)),900,1650)))[0],fa,fs),BLK)

LW=float(np.ptp(np.array(p.lid)[:,0])); print('lid width',LW)
LG=main(common(layer2(resample(p,lambda P:.4-1.3*np.clip(1-dist(P,fill(p.lid,True))[0]/3.5,0,1)**2),0,1,resample(p),-3.4,2),prism(p,lid.buffer(-.9),900,1650)))[0]
def lettering(uv,width):   # two lines, wide letters drawn as grooves
    X=p.hit(np.array([uv],float))[0][0]; a_,b_,_=p.to(X[None]); e_=.5; n=np.cross(p.ev(a_+e_,b_)[0]-X,p.ev(a_,b_+e_)[0]-X); n/=np.linalg.norm(n); n=n if n[2]>0 else -n; u=np.array([-1.,0,0]); u-=n*(u@n); u/=np.linalg.norm(u); t=gp_Trsf(); t.SetTransformation(gp_Ax3(P3(X),gp_Dir(*map(float,n)),gp_Dir(*map(float,u))),gp_Ax3())
    def line(txt,h,y,gap):
        g=tx(txt,h,0,0,gap=gap); x0,_,x1,_=g.bounds; return affinity.translate(affinity.scale(g,width/(x1-x0),1,origin=(0,0)),0,y)
    g=unary_union([line('AIRBAG',width*.115,0,1.9),line('SRS',width*.085,width*.135,1.1)]); o=[]
    w_=width*.0065
    ring=g.buffer(w_).difference(g.buffer(-w_)).simplify(.02); return [y for x in sharp(ring,-25,25) for y in main(common(mv(x,t),[layer(p,4,-.3,2)]))]
put('airbag_lid','Passenger airbag lid (51458401073)',max(main(cut(LG,lettering((1622,641),LW*.135))),key=vol),'26282b')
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
def sw_(k_):
    b0=inn.bounds; w=b0[2]-b0[0]; h=b0[3]-b0[1]; ic=inn.centroid; X=ic.x; Y=b0[3]-.30*h; up_=inn.intersection(sbox_(-300,Y-1,300,Y+1)).bounds; X=(up_[0]+up_[2])/2; r=min(.385*w,(up_[2]-up_[0])/2-1.,b0[3]-Y-.5); print('switch panel',round(w,1),round(h,1),'knob radius',round(r,1))
    L=lambda P,a_,b_:[mv(x,plD.t) for x in sharp(P,a_,b_)]; ci=lambda q:Polygon([pol(t,q,(X,Y)) for t in np.linspace(0,360,121)[:-1]]); so=lambda g:affinity.scale(g,1 if plD.u[0]<0 else -1,1,origin=(0,0))
    pc=(X,Y-1.62*r); pill=LineString([(pc[0]-.42*r,pc[1]),(pc[0]+.42*r,pc[1])]).buffer(.24*r)
    if k_=='rim': return main(fuse(L(ci(r).difference(ci(r*.925)),7.2,10.6)[0],L(ci(r*.985).difference(ci(r*.945)),10.5,11.1)))
    j=r*.18; ics=[]; q=(-.40*r,0)   # lamp symbol and side light symbol
    ics+=[disc((q[0],.0),j*.62).difference(disc((q[0],.0),j*.40)),sbox_(q[0]-j*.28,j*.55,q[0]+j*.28,j*.95)]+[tick(a_,j*.85,j*1.25,j*.16,(q[0],0)) for a_ in(0,180,215,325,270,145,35)]
    for s_ in(1,-1):
        cxs=.40*r+s_*j*.18; D_=Polygon([(cxs,-j*.5)]+[(cxs+s_*j*.62*np.cos(t),j*.5*np.sin(t)) for t in np.linspace(-np.pi/2,np.pi/2,15)]); ics+=[D_.difference(D_.buffer(-j*.16))]+[LineString([(cxs+s_*j*.80,y*.6),(cxs+s_*j*1.30,y)]).buffer(j*.08) for y in(-.55*j,-.18*j,.18*j,.55*j)]
    ics=[affinity.translate(so(g),*pc).intersection(pill.buffer(-.1)) for g in ics]; ics=[y for g in ics for y in (g.geoms if hasattr(g,'geoms') else [g]) if y.area>.02]
    U=unary_union(ics); U=list(U.geoms) if hasattr(U,'geoms') else [U]
    if k_=='sym': return many([x for g in U for x in L(g,-2.0,-1.5)])
    base=L(rnd(inn,2),-24,-1)[0]; base=cut(base,L(inn.buffer(-2.2,join_style=2),-26,-4.5)); c_=TopoDS_Shape(); BRepTools.Read_s(c_,'out/driver_cover.0.brep',BRep_Builder()); base=main(cut(base,[c_]),.03)[0]; print('base',time.time()-T0_,flush=True); plq=sbox_(X-.92*r,pc[1]-.42*r,X+.92*r,Y).buffer(-.3*r).buffer(.3*r)
    base=cut(base,L(plq.difference(plq.buffer(-.7)),-1.6,2)+L(pill,-1.65,2)+[x for g in U for x in L(g,-2.0,2)])
    if k_=='body': return max(main(cut(fuse(L(ci(r*.80),-.98,4)[0],L(ci(r*.97),3.5,7.5)+L(ci(r*.925-.05),7,10.7)+L(ci(4.5),-14,-.9)),[c_])),key=vol)
    s=cut(base,L(ci(4.8),-16,3))
    q=inn.buffer(9,join_style=2).intersection(sbox_(-300,-300,cutx-.6,300) if sgn>0 else sbox_(cutx+.6,-300,300,300)).difference(inn.buffer(-2,join_style=2))
    return fuse(s,under([mv(x,plD.t) for x in sharp(q,-24,14)],dA)[:1])
def rboxat(x,y,w,h): return sharp(sbox_(x-w/2,y-h/2,x+w/2,y+h/2).buffer(-1).buffer(1),-5,1.4)[0]
put('light_switch','Light switch knob',sw_('body'),BLK2,src='listing'); put('switch_panel_left','Switch covering, left (51458398844)',sw_('panel'),BLK2,src='listing')
put('light_switch_rim','Light switch, chrome rim',sw_('rim'),'d4d6d8',src='listing')
put('light_switch_symbols','Light switch, white symbols',sw_('sym'),'f0efe9',src='listing')
plP=Plane(vP,(0,1,0)); wP=rnd(Polygon(plP.to(vP)),4).buffer(-2.4)
def fronts(s,pl,w,wins,wheel,io=1,n=6,sl=3,want='body',ztop=-1.,F=(.12,.88),zero=None):   # io: +1 when local +y is up
    q=w.buffer(-3.).buffer(-1.2).buffer(1.2); x0,y0,x1,y1=q.bounds; at=lambda x:(lambda g:(g.bounds[1],g.bounds[3]))(q.intersection(LineString([(x,-500),(x,500)]))); loc_=lambda L:[mv(x,pl.t) for x in L]
    ya,yb=[],[]
    def mp(x,f):   # height f (0 bottom, 1 top) of the recess at x, straight between its two ends
        a_,b_=at(x0+6),at(x1-6); t=(x-x0-6)/(x1-x0-12); lo=a_[0]+(b_[0]-a_[0])*t; hi=a_[1]+(b_[1]-a_[1])*t; return lo+(hi-lo)*f
    F0,F1=F if io>0 else (1-F[1],1-F[0]); slots=[]; plates=[]; sliders=[]; vanes=[]
    for a_,b_ in wins:
        plates.append(Polygon([(a_,mp(a_,F0)),(b_,mp(b_,F0)),(b_,mp(b_,F1)),(a_,mp(a_,F1))]).buffer(-1).buffer(1)); pt=(F1-F0)/n; h=(mp((a_+b_)/2,1)-mp((a_+b_)/2,0))*pt
        for k in range(n):
            f=F1-pt*(k+.5); r_=h*.365; g=LineString([(a_+1.8+r_,mp(a_+1.8+r_,f)),(b_-1.8-r_,mp(b_-1.8-r_,f))]); slots.append(g.buffer(r_,quad_segs=6))
            if k==sl-1:
                xm=(a_+b_)/2; ym=mp(xm,f); hw=min(9.,(b_-a_)*.2); sliders+=[box(xm-hw,ym-r_*.86,ztop-5.5,xm+hw,ym+r_*.86,ztop+1.2)]+[cyl((xm+d,ym-r_*.86,ztop+1.2),(0,1,0),.95,r_*1.72) for d in np.linspace(-hw+1.,hw-1.,5)]+[box(xm-1.5,ym-r_-1,ztop-5.4,xm+1.5,ym+r_+1,ztop-3.4)]
    c0,c1=wheel; xc=(c0+c1)/2; wy0,wy1=mp(xc,F0),mp(xc,F1); hs=sbox_(c0-.7,wy0,c1+.7,wy1).buffer(-.6).buffer(.6)
    u_=lambda f:f if io>0 else 1-f
    ytop=mp(xc,u_((F[1]+1)/2)); ybot=mp(xc,u_(F[0]/2))
    wh=(wy1-wy0)/2-.6; dp=min(5.5,wh*.3); rw=(wh*wh+dp*dp)/(2*dp); yc=(wy0+wy1)/2; cz=ztop+1.6-rw
    if want=='marks':
        o=LineString([(1.15*np.cos(t)+xc,1.75*np.sin(t)+ybot) for t in np.linspace(0,2*np.pi,33)]).buffer(.33); am=.42*np.arcsin(min(1,wh/rw))*io; t_=gp_Trsf(); t_.SetRotation(gp_Ax1(gp_Pnt(0,float(yc),float(cz)),gp_Dir(1,0,0)),-am); m=box(c0+.8,yc-.8,cz+rw-.5,c1-.8,yc+.8,cz+rw+.12)
        return ([zero(o,xc,ybot)] if zero else loc_(sharp(o,-4.9,-4.35)))+loc_([box(xc-.4,ytop-1.8,-4.9,xc+.4,ytop+1.8,-4.35)]+[mv(m,t_)])
    OX=[P.buffer(-.6) for P in plates]; print('recess',[round(v) for v in q.bounds],'slots',[[round(v,1) for v in g.bounds] for g in slots[:2]])
    s=max(main(cut(s,loc_(sharp(q,-15.5,14)+[x for P in OX for x in sharp(P,-35.,-15)]+[box(xc-2.6,w.bounds[1]+.2,-2.4,xc+2.6,w.bounds[1]+5,9),box(xc-2.6,w.bounds[3]-5,-2.4,xc+2.6,w.bounds[3]-.9,9)]))),key=vol); vanes=[sharp(LineString([(x,-500),(x,500)]).buffer(.45).intersection(P.buffer(-1.)),-26,-6)[0] for P in OX for x in np.linspace(P.bounds[0],P.bounds[2],7)[1:-1]]
    def lf(P,k):   # shut-off flap behind the vanes, two leaves, drawn closed
        X0,Y0,X1,Y1=P.bounds; ym_=(Y0+Y1)/2; return sharp(P.buffer(.5).intersection(sbox_(X0-9,ym_+.6 if k else Y0-9,X1+9,Y1+9 if k else ym_-.6)),-33.4,-32.)[0]
    allh=slots+[hs]; fl=unary_union([q.buffer(1.1)]).difference(unary_union(plates).buffer(-.8)).difference(hs); fl=sharp(fl,-8,-4.5); pt_=[sharp(P,-7.,ztop)[0] for P in plates]
    pt_=[cut(P,[x for g in slots for x in sharp(g,-17,3)]) for P in pt_]; wl=main(common(cyl((c0,yc,cz),(1,0,0),rw,c1-c0),sharp(sbox_(c0-1,wy0-3,c1+1,wy1+3),-16.5,8)))[0]
    am=np.arcsin(min(1,wh/rw)); wl=cut(wl,[cyl((c0-1,yc+(rw+1.35)*np.sin(t),cz+(rw+1.35)*np.cos(t)),(1,0,0),2.1,c1-c0+2) for t in np.linspace(-am,am,6)[0:6]]); hz=[box(c0-2.5,wy0-1.5,-16.5,c1+2.5,wy1+1.5,-13.5)]
    s=fuse(s,loc_(fl+pt_+[wl]+hz+sliders+vanes+[lf(P,k) for P in OX for k in range(2)])); return max(main(s),key=vol)
def sidef(pl,w,sg,k_,s=None):
    a_,_,b_,_=w.bounds; W=b_-a_; c=1 if (pl.u[0]>0)==(sg>0) else -1; wheel,win=((a_+.045*W+3,a_+.155*W+3),(a_+.185*W+3,b_-4.2)) if c>0 else ((b_-.155*W-3,b_-.045*W-3),(a_+4.2,b_-.185*W-3))
    return fronts(s,pl,w,[win],wheel,1 if pl.v[2]>0 else -1,6,4 if sg<0 else 3,k_)
def lipped(*a,**k):   # profile in car axes (Y,Z), read off the scan of the centre stack, brought back to the build frame
    s=vent(*a,**k); f=lambda y0,y1,z,r,n:[(y0+(y1-y0)*0+r*np.sin(t),z-r*np.cos(t)) for t in np.linspace(0,np.pi,n)]
    P=[(1096,745.6),(1099.2,745.6),(1099.2,731.2),(1102.6,731.2),(1103.3,732.4),(1103.3,734.4),(1101.9,735.2)]
    P+=[(1101.9+2.5*np.sin(t),738.7-3.5*np.cos(t)) for t in np.linspace(.15,np.pi-.15,13)]+[(1101.7,742.4),(1101.7,743.8),(1102.6,744.8),(1102.4,750.4),(1096,751.2)]
    import json; M=np.array(json.load(open('seat0.json'))); Q=np.linalg.solve(M[1:,1:3],(np.array(P)-M[1:,3]).T).T; print('lip',Q.min(0),Q.max(0))
    l=mv(sharp(Polygon(Q),-102.1,102.1)[0],yzx()); return fuse(s,[l]+[box(sx*100.8-1.3,1036,738,sx*100.8+1.3,1066,803) for sx in(1,-1)])
def yzx():   # local x,y,z -> car y,z,x
    t=gp_Trsf(); t.SetValues(0,0,1,0,1,0,0,0,0,1,0,0); return t
cv=np.array([[100,1077,805.],[-100,1077,805.],[-100,1078,752.8],[100,1078,752.8]]); plC=Plane(cv,(0,1,0)); wC=rnd(Polygon(plC.to(cv)),2).buffer(-.2); WN=[(-95,-7.5),(7.5,95)]; FC=(.02,.84)
def zero_(o,xc,y):   # the 0 sits on the lower lip, below the slots
    P=plC.o+plC.v*0; t=gp_Trsf(); t.SetTransformation(gp_Ax3(gp_Pnt(0,LIPF[0],LIPF[1]),gp_Dir(0,1,0),gp_Dir(*map(float,plC.u))),gp_Ax3()); c=o.centroid; return mv(sharp(affinity.translate(o,-c.x,-c.y),-.4,.15)[0],t)
import json; _M=np.array(json.load(open('seat0.json'))); LIPF=np.linalg.solve(_M[1:,1:3],np.array([1102.5,747.6])-_M[1:,3]); print('0 mark at',LIPF)
put('center_vent','Center air vent (64228397713)',fronts(lipped(plC,wC,WN,(-4.7,4.7),deep=60),plC,wC,WN,(-4.4,4.4),1 if plC.v[2]>0 else -1,6,4,'body',F=FC),BLK2,src='scan')
# ---------- ducts: center throat; side ducts sized from the loose duct in the owner's photo (round ribbed collar to a wide flat mouth)
def sup(c,u,v,a,b,e,m=96): th=np.linspace(0,2*np.pi,m+1)[:-1]; k=2/e; return np.array(c)+np.outer(a*np.sign(np.cos(th))*np.abs(np.cos(th))**k,u)+np.outer(b*np.sign(np.sin(th))*np.abs(np.sin(th))**k,v)
def tube(st,th=2.):  # stations (centre,u,v,half width,half height,roundness)
    f=lambda o,ex:loft([sup(c+(ex if k==len(st)-1 else -ex if k==0 else 0)*np.array(ax),u,v,a-o,b-o,e) for k,(c,u,v,a,b,e,ax) in enumerate(st)],False); return cut(f(0,0),[f(th,1.5)])
import back
put('center_duct','Center air duct',back.center(),BLK2,src='manual'); put('center_vent_seal','Felt ring behind the center vent',back.seal(),'8f8f8a',src='manual')
put('side_duct_left','Side air duct, left',back.side(1),BLK2,src='manual'); put('side_duct_right','Side air duct, right',back.side(-1),BLK2,src='manual')
_ol=Plane(oD,(0,.5,.8)); put('window_duct_left','Window outlet duct, left',back.demist(1,_ol.o,_ol.n),BLK2,src='manual'); put('window_duct_right','Window outlet duct, right',back.demist(-1,_ol.o,_ol.n),BLK2,src='manual')
def recut(nm,pl,w,sx):   # crowned frame, hidden flange that closes the gap round the opening, round neck for the duct
    x0,y0,x1,y1=w.bounds; ym=(y0+y1)/2; H=(y1-y0)/2; crown=3.; R_=(H*H+crown*crown)/(2*crown); zf=lambda y:1.2-R_+np.sqrt(max(R_*R_-(y-ym)**2,1)); ya=np.linspace(y0-1,y1+1,33)
    face=mv(sharp(Polygon(np.r_[np.c_[ya,[zf(y) for y in ya]],[[y1+1,-60],[y0-1,-60]]]),x0-6,x1+6)[0],yzx()); s=main(common(sharp(w,-35.5,6)[0],[face]))[0]; s=cut(s,sharp(w.buffer(-3.2),-50,-15.2)); s=mv(s,pl.t)
    c_=TopoDS_Shape(); BRepTools.Read_s(c_,f"out/{'driver' if sx>0 else 'passenger'}_cover.0.brep",BRep_Builder()); s=max(main(cut(s,[c_]),.03),key=vol)
    s=fuse(s,under([mv(x,pl.t) for x in sharp(fl_(w).difference(w.buffer(-2.5 if w is OUT_ else -3.1,join_style=2)),-26 if w is OUT_ else -27,14)],dA if sx>0 else pA)[:1]); return max(main(fuse(s,[back.collar(pl,w,sx)])),key=vol)
put('side_vent_left','Side air vent, left (64228397715)',sidef(plD,OUT_,1,'body',recut('side_vent_left',plD,OUT_,1)),BLK2); put('side_vent_right','Side air vent, right (64228397716)',sidef(plP,wP,-1,'body',recut('side_vent_right',plP,wP,-1)),BLK2)
put('vent_marks','Vents, white I and 0 marks',[many(sidef(plD,OUT_,1,'marks')),many(sidef(plP,wP,-1,'marks')),many(fronts(None,plC,wC,WN,(-4.4,4.4),1 if plC.v[2]>0 else -1,6,4,'marks',F=FC,zero=zero_))],'f0efe9',src='listing')
put('side_vent_seal','Felt ring behind the side vent',[back.felt(1),back.felt(-1)],'8f8f8a',src='manual')
put('cover_brackets','Cover bracket with speed nut',back.brackets(),BLK2,src='manual')
# ---------- defroster strip under the windshield
S_=HF(0,(-640,640),(-900,-600),5); xx=np.linspace(-620,620,120); wd=lambda x:np.interp(np.abs(x),[0,300,400,480,535,560,598],[36,32,28,25,22,20.5,12]); drop=lambda x,f:np.interp(np.abs(x),[0,300,480,548,598],[17,17,15,12.5,7])*f**.9   # rolls down at about the slope of the windshield
for f in(0,.15,.3,.45,.6,.8,1): S_.add(np.c_[xx,yb(xx)-1.2-f*wd(xx),zb(xx)-drop(xx,f)],.6)
for d_ in(5,12,20,30,42,56): S_.add(np.c_[xx,yb(xx)+d_,np.where(np.abs(xx)<515,pad.ev(xx,-(yb(xx)+d_))[:,2],zb(xx)-.12*d_)],1.2)   # behind the joint the panel runs under the pad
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
    q=mid(np.array([x]),f)[0]; X=S_.ev(q[:1],q[1:])[0]; a_,b_=S_.f.ev(q[0],q[1],dx=1),S_.f.ev(q[0],q[1],dy=1); n=np.array([-a_,b_,1.]); n/=np.linalg.norm(n); sc.append(cyl(X-n*(2.4 if x==0 else 2.7),n,8.2,2.9))
put('dash_screw_cap','Dash screw cap (51458399931)',sc,BLK2)
if FL: put('cover_flange','Dashboard, screw flange under the covers',[main(cut(cut(x,[dS]),[pS]))[0] for x in FL],BLK2)
os.makedirs('out',exist_ok=True)
for n,q in PARTS.items():
    for i,s in enumerate(q['solids']):
        BRepTools.Write_s(s,f'out/{n}.{i}.brep'); BRepMesh_IncrementalMesh(s,.25,False,.2,True); w=StlAPI_Writer(); w.ASCIIMode=False; w.Write(s,f'out/{n}.{i}.stl')
    json.dump(dict(title=q['title'],n=len(q['solids']),col=q['col'],src=q['src']),open(f'out/{n}.json','w'))
print('total',time.time()-T0_)
