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
PP=padpoly(); padslab=layer(Z,0,-4,1); 
# hidden flange the two covers screw to
low=d.low
inst=Polygon(flat(d,d.edge)); c=inst.centroid; instcut=affinity.scale(inst,.985,.955)
# instrument tunnel, plate and clips
ed=d.ev(*np.array(affinity.scale(inst,.985,.955).buffer(-.6).exterior.coords)[:-1].T); ed=ed[::max(1,len(ed)//160)]; plI=Plane(ed,(0,1,.1)); e2=Polygon(plI.to(ed)); 
def rg(k,off,z):   # flat ring, z along the opening's axis
    q=np.array(affinity.scale(e2,k,k).buffer(off).exterior.coords)[:-1]; m=np.linspace(0,len(q),161)[:-1].astype(int); q=q[m]; return plI.o+q@np.array([plI.u,plI.v])+plI.n*z
tun=cut(loft([rg(1,0,40),rg(1,0,-6),rg(.985,0,-85)]),[loft([rg(1,-2.2,45),rg(1,-2.2,-6),rg(.985,-2.2,-90)])]); print([round(vol(x)/1e3,1) for x in main(tun)]); put('instrument_tunnel','Instrument opening, inner sleeve',under(tun,dA),BLK2)

s=PARTS['instrument_tunnel']['solids'][0]
BRepMesh_IncrementalMesh(s,.25,False,.2,True);w=StlAPI_Writer();w.ASCIIMode=False;w.Write(s,'out/instrument_tunnel.0.stl');BRepTools.Write_s(s,'out/instrument_tunnel.0.brep')
