"""All dashboard parts as named solids in the master car axes."""
from pods import *;from brep import *;import pickle,time,json,os,sys
from shapely.ops import unary_union
from shapely import affinity
from OCP.BRepTools import BRepTools
T0_=time.time(); d,p=pickle.load(open('pods.pkl','rb')); PARTS={}
def put(n,title,s,col,pair=False,src='photo',keep=.02):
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
BLK='232528';BLK2='1b1c1f';BRS='c9a23a'
SK=3.; dS,pS=layer(d,0,-SK,2),layer(p,0,-SK,2); dA,pA=layer(d,120,-SK-.15,2,'D'),layer(p,120,-SK-.15,2,'D')
under=lambda s,A:[y for x in (s if isinstance(s,list) else [s]) for y in main(cut(x,[A]))]
# ---------- main pad
Z=pad; seamL=SM.copy(); k=np.where(SM[:,0]<520)[0]; sL=SM[k][::3]
G=1.2
def padpoly():
    b=np.linspace(-518,518,70); back=np.c_[b,-yb(b)-.8]; f=np.c_[sL[:,0],-sL[:,1]]; f=f[f[:,0]<517]; f[0]=(102.5,-1077)
    R_=f[::-1]; L_=f*[-1,1]; return Polygon(np.vstack([back,[[518,-SM[k[-1],1]]],R_,L_,[[-518,-SM[k[-1],1]]]])).buffer(0)
PP=padpoly(); padslab=layer(Z,0,-4,1); body=main(common(padslab,prism(Z,PP.buffer(-G/2,join_style=2),600,1100)))[0]
# hidden flange the two covers screw to
ring=[]
for sx in(1,-1):
    a=np.c_[SM[4:k[-1]:3,0]*sx,-SM[4:k[-1]:3,1]]; l=LineString(a); fl=l.buffer(15,cap_style=2); fl=fl.intersection(unary_union([PP.buffer(-1),affinity.translate(l.buffer(20,cap_style=2),4*sx,-4)]))
    ring.append(fl)
LIP=[box(-102,1072.5,802,102,1076.3,814)]
rails=[]




FL=[]
for fl in []:
    s=common(layer(Z,-4.05,-6.6,1),prism(Z,fl,600,1100)); FL+=main(s)
# ---------- driver side cover
low=d.low; stalk=on(np.array([(897,861),(937,861)],float),y=1094.); stalk=d.lift(stalk)
def outline(g,sx,extra=[]):
    m=np.array([sx,1,1.]); s=SM[3:-1:3]*m; e=dens(END[1:],16)*m; o=np.vstack([s,END[:1]*m,e,g.low[3::3],extra]); return poly(g,o)
OD=outline(d,1,stalk).buffer(-G/2,join_style=2)
tab=poly(d,px(d,[(259,850),(263,877),(300,875),(420,868),(505,860),(503,840),(400,846),(300,848)])); OD=unary_union([OD,tab]).buffer(0)
inst=Polygon(flat(d,d.edge)); c=inst.centroid; instcut=affinity.scale(inst,.985,.955)
OUTD=[(212,692),(222,679),(246,661),(280,645),(312,634.5),(334,633),(338,642),(331,660),(317,681),(305,694),(290,698.5),(255,698.5),(222,697.5)]
OUTP=[(1637,586),(1648,585.5),(1672,592),(1703,601),(1731,612),(1747,621),(1747,628.5),(1733,632),(1705,632.5),(1684,631),(1668,619),(1650,602)]
SVD=[(152,742),(300,736),(318,741),(326,765),(329,796),(339,822),(300,827),(169,838)]
SVP=[(1801,660),(1786,744),(1689,743),(1696,700),(1693,664)]
oP=px(p,OUTP,120); oD=d.lift(mir(oP)); vD,vP=px(d,SVD),px(p,SVP)
PK=[px(d,q) for q in([(394,804),(476,800),(485,832),(413,840)],[(754,790),(838,787),(836,816),(764,822)])]
sl=px(d,[(914,828),(928,826),(928,850),(916,852)])
def rp(g,P,r): return rnd(poly(g,P),r)
hD=[instcut,poly(d,oD),rp(d,vD,5)]+[rp(d,q,3) for q in PK]+[rp(d,sl,1)]
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
Q=OD.difference(unary_union(hD)); print(OD.geom_type,OD.is_valid,Q.geom_type,[h.area for h in hD],[h.geom_type for h in hD],len(getattr(Q,'geoms',[Q])))
fig,ax=plt.subplots(figsize=(14,7))
for g in getattr(Q,'geoms',[Q]):
    ax.plot(*g.exterior.xy,'k.-',lw=.6,ms=2); k=corners(np.array(g.exterior.coords)[:-1]); ax.plot(*np.array(g.exterior.coords)[k].T,'ro',ms=4)
    for r in g.interiors: ax.plot(*r.xy,'b.-',lw=.6,ms=2)
ax.set_aspect('equal'); ax.invert_xaxis(); fig.savefig('poly.png',dpi=100)
pr=prism(d,OD,900,1650); print('o',[ (vol(x)/1e3,OD.area*.75) for x in pr],BRepCheck_Analyzer(pr[0]).IsValid())
pr=prism(d,Q,900,1650); print('holes',[ (vol(x)/1e3,Q.area*.75) for x in pr],BRepCheck_Analyzer(pr[0]).IsValid())
