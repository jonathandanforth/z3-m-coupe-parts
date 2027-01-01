"""third step: the smooth skin becomes a solid, then the same cuts as in doors2.py; last the move into the car and the 1.47 % stretch of doorstretch.py"""
import sys; sys.path.insert(0,'work/w/build')
src=open('work/w/build/doors2.py').read().split('\n')
from doorbase import *
import shapely, bspl, trimesh as TM, doorstretch
from surfmesh import fmesh
from nanocct.BRepTools import BRepTools
val=lambda s:s.is_valid if isinstance(s.is_valid,bool) else s.is_valid(); say=lambda *a:print(*a,flush=True); big=lambda s:max(s.solids(),key=lambda q:q.volume)
import handlebody as HB, trimesh
Z_=np.load('work/w/c13/hsurf.npz'); f=bspl.face(Z_['c'],Z_['ku'],Z_['kv']); e=[e for e in f.edges() if (e@0.-e@1.).length<.01]; say('rim edges',len(e),round(e[0].length,1)); cap=Face(Wire([e[0]])); g_=Solid(Shell([f,cap])); g_=g_ if g_.volume>0 else -g_; say('body',val(g_),round(g_.volume/1e3,1))
yy=np.arange(1205,1425,1.5); zz=np.arange(556,724,1.5); import inspect; exec(inspect.getsource(HB.seat).replace('work/w/out/','work/w/raw/')); X=seat(yy,zz); X=__import__('scipy.ndimage',fromlist=['x']).gaussian_filter(X,.7); say('seat depth',X.min().round(1),X.max().round(1))
GS=np.array([[(X[i,j],yy[i],zz[j]) for j in range(len(zz))] for i in range(len(yy))]); sf=bspl.surf(GS,110,84); sb=Solid.extrude(sf,Vector(60,0,0)); sb=sb if sb.volume>0 else -sb; say('seat',val(sb),round(sb.volume/1e3,1))
q=g_-sb; say('less seat',val(q),[round(k.volume) for k in q.solids()]); g_=big(q)
# the rest as in doors2.py
import hrim as HR, doorcut as DC
from handlebody import smooth
MF=HB.MF; PF=Plane(origin=tuple(MF['O']),x_dir=tuple(MF['u']),z_dir=tuple(MF['n'])).location; RG=smooth(SP(MF['r3']),3.,80); RM=HB.RIMS
def pn(g,a,b):      # prism square to the switch's face, smooth outline
    c=np.array(g.exterior.coords)[:-1]; n=max(24,int(g.length/4)); P=[g.exterior.interpolate(i/n,normalized=True).coords[0] for i in range(n)]; return PF*Pos(0,0,a)*Solid.extrude(Face(Wire([Edge.make_spline([Vector(float(x),float(y),0) for x,y in P],periodic=True)])),Vector(0,0,b-a))
def ps(g,x0,x1):    # prism along x, smooth outline
    n=max(24,int(g.length/4)); P=[g.exterior.interpolate(i/n,normalized=True).coords[0] for i in range(n)]; s=Solid.extrude(Face(Wire([Edge.make_spline([Vector(x0,float(a),float(b)) for a,b in P],periodic=True)])),Vector(x1-x0,0,0)); return s if s.volume>0 else -s
behind=lambda t:PF*Pos(0,0,t-100)*Box(200,200,200)
g_=big(g_-pn(RG,-60,30)); say('switch opening',val(g_),round(g_.volume/1e3,1))
FM=smooth(HR.FOAM.intersection(RM.buffer(-4)),4.,120); full=ps(FM,646.2,672); full=(full-pn(RG.buffer(2.6),-13,30))&behind(-3.2); q=g_-full; say('foam cavity',val(q),[round(k.volume) for k in q.solids()]); g_=big(q)
ar=HB.ARCH.intersection(HB.ARCH.buffer(-3.2)); ar=smooth(ar,2.5,100); x0=float(HB.SX0[2]); q=g_-ps(ar,x0+8.5,690); say('foot cavity',val(q),[round(k.volume) for k in q.solids()]); g_=big(q)
REG.clear(); add('door_grab_handle','x',A if 'A' in globals() else 'Doors',g_,'#1d1e20','leather','detailed','',side='left'); import inspect; say(inspect.getsource(shift)[:300])
s=CAR(g_,False); s=s if not hasattr(s,'solids') else s; s=doorstretch.sol('door_grab_handle',s); D='work/w/c13/new/'; export_step(s,D+'door_grab_handle.step')
from build123d import import_step
r=import_step(D+'door_grab_handle.step')
for t,a in((.05,.17),(.04,.15),(.07,.2),(.1,.25)):
    m=fmesh(s,t,a); m.merge_vertices(digits_vertex=5)
    if m.is_watertight: break
m.export(D+'door_grab_handle.stl'); o=TM.load('work/w/c13/all/door_grab_handle.stl'); say('handle',val(r),len(r.faces()),round(r.volume),m.is_watertight,len(m.faces),round(m.volume),'old',round(o.volume),m.bounds.round(1).tolist(),o.bounds.round(1).tolist())
a=TM.sample.sample_surface(m,4000,seed=1)[0]; d=TM.proximity.closest_point(o,a)[1]; i=np.argsort(-d)[:5]; say('new to old: mean',d.mean().round(3),'95 %',np.quantile(d,.95).round(2),'max',d.max().round(2),[(a[k].round(0).tolist(),round(float(d[k]),2)) for k in i])
