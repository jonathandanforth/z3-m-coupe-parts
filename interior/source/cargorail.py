"""Padded trim along the side glass, front piece, down to the side carpet of the cargo area.
Read from an open-hatch photo of a silver 1999 M Coupe (camera solved with points near and far, about 6 px of 2000), checked against the owner's measured mounting points, the tool trays under the carpet and the covers behind the seats."""
from base import *
from surfmesh import fmesh
from scipy.interpolate import PchipInterpolator as Pc
from scipy.ndimage import gaussian_filter1d as gs1
import trimesh,json
A='Cargo area'
S1='open-hatch photo of a silver 1999 M Coupe with matched camera, about 1 cm; '
zf=lambda y:498.+.0386*(np.asarray(y,float)-2404.)                 # top of the floor carpet: it lies on the rims of tool tray and jack tray
V3=lambda p:Vector(*map(float,p))
def surf(P,tol=.25): return Face.make_surface_from_array_of_points([[V3(p) for p in r] for r in P],tol=tol,min_deg=3,max_deg=5)
def normals(P,to):                                                 # unit normals of a grid, turned toward a point
    N=np.cross(np.gradient(P,axis=0),np.gradient(P,axis=1)); N/=np.linalg.norm(N,axis=-1)[...,None]; return N*np.sign((N*(np.asarray(to,float)-P)).sum(-1))[...,None]
def sheet(P,th,to):                                                # P is the visible side; the solid grows away from it
    f=surf(P); N=normals(P,to); c=P[len(P)//2,P.shape[1]//2]; n=N[len(P)//2,P.shape[1]//2]
    for t in(th,-th):
        s=Solid.thicken(f,t); d=np.array(tuple(s.center()))-np.array(tuple(f.center()))
        if d@n<0: return s
    return s
mir=lambda s:s.mirror(Plane.YZ)
mm=lambda m:(lambda k:(k.apply_scale([-1,1,1]),k)[1])(m.copy())
from shapely.geometry import Polygon as SP
# ---------------------------------------------------------------- padded trim along the side glass
def arc_guides(y):                                                 # height of the flat top, radius of the roll, sight line that touches the roll (from the photo)
    e=np.interp(y,[2240,2386,2531,2647,2700],[546.5,546.5,553,565,566]); h=.656*e+.755*755; zt=float(ZT_(y)); r=float(np.interp(y,[2200,2300,2700],[39,41,42])); cz=zt-r; cx=(h+r-.755*cz)/.656; return cx,cz,r
XI=Pc([1952,1990,2050,2120,2200,2300,2420,2560],[640,612,598,574,532,516,512,514]); Z0=Pc([1952,2050,2120,2200,2300,2560],[610,645,695,742,752,756]); ZT=Pc([1952,2000,2060,2150,2300,2450,2560],[797,802,808,814,825,834,839]); XQ=Pc([1952,2000,2060,2150,2300,2450,2560],[676,678,676,673,667,661.5,654.5])
_y=np.linspace(1900,2620,361); XI,Z0,ZT,XQ=(Pc(_y,gs1(np.array([float(f(np.clip(v,1956,2556)))+(v-np.clip(v,1956,2556))*(float(f(1962))-float(f(1956)) if v<1956 else float(f(2556))-float(f(2550)))/6 for v in _y]),g/2)) for f,g in((XI,24),(Z0,26),(ZT,20),(XQ,14)))
MT=trimesh.load('work/w/build/master_side_rail.stl')               # the car model's rail behind the seam; the front piece runs into its shape
def msec(y):                                                       # outer path of the car model's rail: glass edge over the top to the lower inner edge
    q=max(MT.section([0,1,0],[0,y,0]).discrete,key=len)[:,[0,2]]; ar=.5*np.sum(q[:-1,0]*q[1:,1]-q[1:,0]*q[:-1,1]); q=q if ar>0 else q[::-1]; q=q[:-1]; i=np.argmax(q[:,0]+.4*q[:,1]); q=np.roll(q,-i,0); j=np.argmin(q[:,1]-.0*q[:,0]); return q[:j+1]
ZT_=lambda y:float(ZT(y)) if y<2560 else float(np.interp(y,[2560,2700],[ZT(2560),846.]))
XQ_=lambda y:float(min(XQ(y),np.interp(y,[2060,2180,2300,2420,2540,2600],[676,672,667,663,656.5,650.5]))) if y<2560 else float(np.interp(y,[2560,2620,2700,2735],[XQ(2560),647.,637.,629.]))
def res(p,n=41):
    p=np.asarray(p,float); s=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; return np.c_[np.interp(np.linspace(0,s[-1],n),s,p[:,0]),np.interp(np.linspace(0,s[-1],n),s,p[:,1])]
def old_path(y):
    xi,z0,zt,xo=(float(f(y)) for f in(XI,Z0,ZT,XQ)); r=min(38,(xo-xi)*.42); H=[(xi+3,z0),(xi,zt-r)]+[(xi+r-r*math.cos(t),zt-r+r*math.sin(t)) for t in np.linspace(.1,math.pi/2,12)]+[(xo-14,zt+1),(xo-6,zt+4),(xo,zt+10)]; return np.array(H)
def new_path(y):
    cx,cz,r=arc_guides(y); t=np.radians(np.linspace(232,92,22)); zt=cz+r; xo=XQ_(y); return np.r_[np.c_[cx+r*np.cos(t),cz+r*np.sin(t)],[(xo-14,zt+1),(xo-6,zt+4),(xo,zt+10)]]
def path(y):
    n=61; w=float(np.clip((y-2130)/95,0,1)); w=w*w*(3-2*w)
    P=res(new_path(max(y,2200)),n) if w>0 else 0; P=P*w+(res(old_path(y),n)*(1-w) if w<1 else 0)
    k=float(np.clip((y-2655)/80,0,1)); k=k*k*(3-2*k)
    if k>0: P=P*(1-k)+res(msec(min(y,2738))[::-1],n)*k
    P=res(P,n); D=np.c_[gs1(P[:,0],1.6,mode='nearest'),gs1(P[:,1],1.6,mode='nearest')]; D[0],D[-1]=P[0],P[-1]; return D
def qsec(y,k=25,t=3.):
    P=path(y); d=np.gradient(P,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; n=np.c_[d[:,1],-d[:,0]]; Q=P+n*t; i=np.linspace(0,60,k); f=lambda A_:np.c_[np.interp(i,np.arange(61),A_[:,0]),np.full(k,y),np.interp(i,np.arange(61),A_[:,1])]; return f(P),f(Q)
import time; T0_=time.time(); tick=lambda n:print('  t',n,round(time.time()-T0_),flush=True)
YS=np.linspace(1956.4,2752,54); PP=np.array([qsec(y) for y in YS]); OP,IP=PP[:,0],PP[:,1]
def soft(P): return gs1(np.pad(P,((6,6),(0,0),(0,0)),mode='reflect',reflect_type='odd'),1.,axis=0)[6:-6]
OP,IP=soft(OP),soft(IP)
def loft2(A_,B_):                                                  # smooth solid through sections made of an outer and an inner path
    W_=[]
    for a_,b_ in zip(A_,B_[:,::-1]):
        a_=[V3(p) for p in a_]; b_=[V3(p) for p in b_]; W_.append(Wire([Edge.make_spline(a_),Edge.make_line(a_[-1],b_[0]),Edge.make_spline(b_),Edge.make_line(b_[-1],a_[0])]))
    return Solid.make_loft(W_,False)
qq=loft2(OP,IP); tick('loft'); print('rail',qq.is_valid,round(qq.volume/1e3,1))
# filled body under the skin, to trim the pocket's floor with
def fill_(P): o=[]; [o.append(Wire.make_polygon([V3(p) for p in r]+[Vector(r[-1][0],r[0][1],700),Vector(r[0][0]+4,r[0][1],700)],close=True)) for r in P]; return Solid.make_loft(o,True)
i0,i1=np.searchsorted(YS,2140)-1,np.searchsorted(YS,2310)+1; UB=fill_(OP[i0:i1])
tick('fill')
# pocket for the ends of the luggage cover's case: outline and floor height from the photo and the case itself
PK=[(556,2143),(591,2143),(592,2156),(633,2156),(633,2232),(627.5,2255.5),(620.5,2263),(601,2274.5),(581,2282.5),(556,2284.5)]
def pocket(g,z0,z1): p_=SP(PK).buffer(-5).buffer(5+g); q=Solid.extrude(Face(Wire.make_polygon([Vector(x,y,z0) for x,y in list(p_.simplify(.05).exterior.coords)[:-1]],close=True)),Vector(0,0,z1-z0)); return q
ZP=814.; fl_=pocket(2.6,ZP-3,ZP)&UB; qq=qq-pocket(0,ZP,ZP+40); qq=one(qq+fl_); st_=bx(500,590.5,2145.5,2280,804.5,870); f2_=bx(500,593.3,2142.7,2282.8,801.7,ZP-.2)&UB; qq=one(qq+f2_); qq=one(qq-st_)
for x,y in((599,2194),(593,2262)): qq=one(qq+Pos(x,y,ZP-1.2)*Cylinder(13,3.7,align=(Align.CENTER,Align.CENTER,Align.MIN))); qq=qq-Pos(x,y,ZP)*Cylinder(4.2,14)      # raised pads: the case's rubber spacers end at Z 816.5
qq=one(qq+Pos(620.5,2211,811.5)*Box(2.6,24,17.5,align=(Align.CENTER,Align.CENTER,Align.MIN))); qq=one(qq-bx(540,587.6,2284,2297.6,816.6,840)+(bx(556.5,590.5,2281,2300.5,813.6,816.6)&UB))      # edge the tab of the case's end cover (draft 5.3) hooks onto; estimated
tick('pocket')
# collar the pillar foot stands in
XF=Pc([790,826,921,1058,1130,1165,1185],[616,609,588,560,536.5,518.5,504]); XR=Pc([790,826,1000,1100,1165,1185],[660,652,602,568,528,514])
ft=[(XF(797)-4,1938),(XF(797)-5,1958),(XF(797)+8,1990),(XR(797)-3,2058),(690,2064),(690,1938)]; ft=[(float(a_),b_) for a_,b_ in ft]
def off_(g): c_=np.array([662,1998.]); return [tuple(np.array(p)+g*(np.array(p)-c_)/np.linalg.norm(np.array(p)-c_)) for p in ft]
qq=one(qq-Solid.extrude(Face(Wire.make_polygon([Vector(x,y,780) for x,y in off_(1)],close=True)),Vector(0,0,80)))
col=Solid.extrude(Face(Wire.make_polygon([Vector(x,y,793) for x,y in off_(12)],close=True)),Vector(0,0,13))-Solid.extrude(Face(Wire.make_polygon([Vector(x,y,780) for x,y in off_(1.5)],close=True)),Vector(0,0,80)); col&=bx(560,676,1955,2090,780,830); qq=one(qq+max(col.solids(),key=lambda s:s.volume))
tick('collar')
# seam to the rear piece beside the hatch, seen from above
SEAM=np.array([(690,2572),(655,2596),(612,2622),(580,2644),(548,2676),(522,2706),(504,2734),(494,2752),(486,2775)],float)
def cutter(g,back): c_=np.c_[gs1(res(SEAM,41)[:,0],1.5,mode='nearest'),gs1(res(SEAM,41)[:,1],1.5,mode='nearest')+g]; return Solid.extrude(Face(Wire.make_polygon([Vector(x,y,740) for x,y in c_]+([Vector(486,2900,740),Vector(690,2900,740)] if back else [Vector(486,1900,740),Vector(690,1900,740)]),close=True)),Vector(0,0,160))
front=one(qq-cutter(-.5,True)); lead=(qq&cutter(.5,True)); lead=one(lead) if lead.solids() else None
np.savez('work/w/out/side_rail_sections.npz',y=YS,outer=OP,inner=IP,seam=SEAM)
add('quarter_trim','Padded side trim along the side glass, front piece',A,front,'#2a2b2d','vinyl over foam','detailed',S1+'one soft roll down to the side carpet, pocket for the luggage cover\'s case, seam to the rear piece',side='left')
if lead is not None: add('quarter_trim_rear_lead','Padded side trim, start of the rear piece behind the seam',A,lead,'#2a2b2d','vinyl over foam','approximate','joins the front piece to the car model\'s rear piece beside the hatch',side='left')
