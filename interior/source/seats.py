"""Seats: backrest, cushion, rear panel, seams, side covers with switch, paddle and pocket, belt buckle. Shapes in seatshape.py."""
from organic import *
from stitch import *
import seatshape as S, shapely, shapely.affinity, trimesh
from shapely.geometry import Polygon as _P, LineString as _L
from scipy.interpolate import RegularGridInterpolator as RGI, CubicSpline
from sill import gridsolid
A='Seats'; CX=S.CX; U=S.SHIFT
PH='measured in three photos of a 1999 M Coupe matched together, seam corners 3 px off on average, outlines about 1 cm; height and fore-aft place from the console scan'
def grid(f,vs,car,n=60):
    G,h=f(vs,n); return car(G),h
bv=S.back_vs(); G,h=grid(S.back_grid,bv,S.car); g2,h2=grid(S.back_grid,S.back_vs(False),S.car,46); bm,back=organic2(G,h,g2,h2); print('back',bm.is_watertight,len(bm.faces),back and back.is_valid)
cv=S.cush_vs(); C,k=grid(S.cush_grid,cv,S.ccar); c2,k2=grid(S.cush_grid,S.cush_vs(False),S.ccar,46); cm,cu=organic2(C,k,c2,k2); print('cushion',cm.is_watertight,len(cm.faces),cu and cu.is_valid)
add('seat_backrest','Seat backrest with built-in headrest',A,back,'#232426','leather over foam','detailed',PH,side='left',mesh=bm)
add('seat_cushion','Seat cushion',A,cu,'#232426','leather over foam','detailed',PH,side='left',mesh=cm)
class On:                                         # point and outward normal of the finished surface at (v,t)
    def __init__(s,G,vs,t): N=S.normals(G); t=np.asarray(t); s.p=RGI((vs,t),G); s.n=RGI((vs,t),N); s.v=vs
    def __call__(s,v,t): q=np.c_[np.clip(v,s.v[0],s.v[-1]),t]; p=s.p(q); n=s.n(q); return p,n/np.linalg.norm(n,axis=1)[:,None]
OB=On(G,bv,S.tgrid(60)[0]); OC=On(C,cv,S.cush_t(60)[0])
def at_u(O,v,u,ts):                               # t where the surface has this sideways place
    p,_=O(np.full(len(ts),v),ts); x=p[:,0]-CX; i=np.where(np.diff(np.sign(x-u))!=0)[0]; 
    if not len(i): return float(ts[np.abs(x-u).argmin()])
    j=i[-1] if u>=0 else i[0]; a,b=x[j],x[j+1]; return float(ts[j]+(u-a)/(b-a)*(ts[j+1]-ts[j]))
TF=np.linspace(4.7,11,500); TC_=np.linspace(4.6,9,400); TI=np.linspace(9,13.4,400)
def line(O,L,ts,num):                             # seam given as (u, v) points
    L=np.array(L,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))]; q=CubicSpline(s,L)(np.linspace(0,s[-1],num)); return O(q[:,1],np.array([at_u(O,v,u,ts(u) if callable(ts) else ts) for u,v in q]))
def mir(P,N): P=P.copy(); N=N.copy(); P[:,0]=2*CX-P[:,0]; N[:,0]*=-1; return P[::-1],N[::-1]
SM='seam lines and double rows of stitches from the photos; stitch pitch about 6 mm, read from the close views'
Bc=[];Bs=[]                                       # cords and seams for the CAD part; dashed stitches for the mesh
def seam(P,N,r,rows=(),out=None,sink=0,pitch=6.,both=False):
    for p,n in ((P,N),mir(P,N)) if both else ((P,N),):
        o,q=out
        if r: c=cord(p[::2] if len(p)>30 else p,n[::2] if len(p)>30 else n,r,lift=-sink); o.append(c); q.append(c)
        T=np.gradient(p,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; b=np.cross(T,n)
        for d in rows: o.append(cord((p+b*d)[::2] if len(p)>30 else p+b*d,n[::2] if len(p)>30 else n,.5,k=4,lift=.1)); q.extend(stitches(p,n,d,pitch=pitch,ln=pitch*.66,w=.95,h=.9,sink=.4))
bo=(Bc,Bs)
v=np.linspace(66,640,110); P,N=OB(v,np.full(len(v),5.)); seam(P,N,1.7,(-5.2,5.2),bo,both=True)                                   # stitched roll along both sides
v=np.linspace(640,826,40); P,N=OB(v,np.full(len(v),5.)); seam(P,N,.9,(),bo,both=True)
for L_,ts,num,r,sk in((S.PANEL[::6],TF,60,1.2,.9),(S.INS[2::6],TF,56,1.2,1.2),(S.INL[4::6],TF,40,1.3,1.6)): P,N=line(OB,L_,ts,num); seam(P,N,r,(),bo,sink=sk,both=True)
P,N=line(OB,[tuple(q) for q in S.HTOP[:-1]]+[(3,811)],TF,40); seam(P,N,1.1,(),bo,sink=.8,both=True)
t_=np.linspace(6.15,15.85,90); P,N=OB(np.full(90,579.),t_); seam(P,N,1.4,(),bo,sink=1.6)
for m_,_,_ in S.PLE:
    a,b=[at_u(OB,m_,w*.985,TF) for w in(float(np.interp(m_+30,S.INL[:,1],S.INL[:,0])),)]*2
    for d in(-4.9,4.9): t_=np.linspace(a,22-a,50); P,N=OB(np.full(50,m_+d),t_); seam(P,N,0,(0,),bo,pitch=5.)
from build123d import Compound
def stm(q): return trimesh.util.concatenate([tess(one(x),.25) for x in q])
add('seat_backrest_stitching','Seat backrest seams and stitching',A,Bc,'#4a4c50','thread and leather','detailed',SM,side='left',mesh=stm(Bs))
Cc=[];Cs=[]; co=(Cc,Cs)
v=np.linspace(1352,1800,90); P,N=OC(v,np.full(90,4.)); seam(P,N,1.7,(-5.2,5.2),co)                                             # outer roll
v=np.linspace(1384,1800,80); P,N=OC(v,np.full(80,14.)); seam(P,N,.9,(4.,),co)                                                   # inner edge with one row
v=np.linspace(1324,1804,80); 
for t0 in(6.,12.): P,N=OC(v,np.full(80,t0)); seam(P,N,1.3,(),co,sink=1.4)
P,N=line(OC,[tuple(q) for q in S.PAD[2:-2:5]],lambda u:TC_ if u>=0 else TI,64); seam(P,N,1.2,(),co,sink=.9)
t_=np.linspace(6.05,11.95,60); P,N=OC(np.full(60,1774.),t_); seam(P,N,1.2,(),co,sink=1.2)
for m_ in S.CP:
    for d in(-4.9,4.9): P,N=OC(np.full(60,m_+d),t_); seam(P,N,0,(0,),co,pitch=5.)
add('seat_cushion_stitching','Seat cushion seams and stitching',A,Cc,'#4a4c50','thread and leather','detailed',SM,side='left',mesh=stm(Cs))
# ---- rear panel, laid on the back of the shell; arc and width from the owner's two cargo photos
def ud(z): return min(205*math.sqrt(max(1-(max(z-720,0)/196.)**2,0)),207)
def rearn(u,s):
    c=S.BACK.C(s); t=np.linspace(0,3.4,200); p,_=S.BACK.ring(s,t); return float(np.interp(abs(u),np.maximum.accumulate(p[:,0]),p[:,1]))
z0=S.O0[1]; sz=lambda z:(z-z0)/S.ES[1]
def panel_rows(zs,m=1.):
    R=[]
    for z in zs:
        s=sz(z); u_=ud(z); f=min(1,u_/60); H=6.4*(.35+.65*f); th=np.linspace(0,np.pi/2,9)[1:]; r=min(5.5,u_*.3)
        o=[(u,H) for u in np.linspace(0,u_-r,16)]+[(u_-r+r*math.sin(t),.5+(H-.5)*math.cos(t)) for t in th]+[(u,.3) for u in np.linspace(u_-1.2,0,14)]
        R.append(S.car(np.array([(u,s,rearn(u,s)-h_) for u,h_ in o])))
    return np.array(R)
Z=np.r_[np.linspace(420,720,34),720+196*np.sin(np.linspace(0,math.radians(86.5),40)[1:])]; pm,pp=organic(list(panel_rows(Z)),CX,list(panel_rows(Z))); print('panel',pm.is_watertight,pp and pp.is_valid)
add('seat_rear_panel','Seat back rear panel',A,pp,'#2a2b2e','leather over plastic','detailed','arc and width from the owner\'s two cargo photos, about 1 cm',side='left',mesh=pm)
# ---- outer side cover: sloping strip round the cushion's edge, with switch notch, release paddle and pocket; lower part behind it
SV='outline, controls and pocket measured in two photos of a 1999 M Coupe (view from above and from the door), about 5 to 8 mm'
ST=[ # inner edge x,y ; outer edge x,y ; height at the outer edge ; how much higher inside ; depth of the outer rim
(507,1342,503,1328,352,10,14),(520,1346,520,1325,350,12,16),(536,1351,540,1329,347,13,18),(550,1358,559,1339,344,14,18),(561,1369,574,1352,341,15,18),(569,1384,586,1372,337,16,17),(574,1404,593,1396,333,17,15),(577,1430,599,1425,330,18,14),(579,1455,605,1453,328,18,14),(580,1470,613,1469,327,18,15),(581,1486,623,1484,327,18,16),(582,1504,630,1503,327,18,17),(582,1530,631.5,1530,326,18,17),(582,1580,631.5,1580,325,18,17),(581,1630,631.5,1630,322,18,17),(580,1676,631,1677,318,18,17),(579,1692,628,1694,317,18,17),(578,1703,618,1707,317,17,15),(576,1711,604,1715,318,14,13),(573,1722,594,1726,318,12,12),(570,1750,590,1752,317,12,12),(567,1795,586,1796,316,12,12),(564,1836,582,1836,315,12,12)]
ST=np.array(ST,float); sq=np.r_[0,np.cumsum(np.linalg.norm(np.diff(ST[:,2:4],axis=0),axis=1))]; ST=CubicSpline(sq,ST)(np.linspace(0,sq[-1],70)) if 0 else __import__('scipy.interpolate',fromlist=['x']).PchipInterpolator(sq,ST)(np.linspace(0,sq[-1],76))
def ribbon(d,extra=0.):                           # d: how far inside the outer surface
    R=[]
    for ix,iy,ox,oy,z,up,rm in ST:
        I=np.array([ix,iy,z+up]); O=np.array([ox,oy,z]); w=(O-I)[:2]; W=np.linalg.norm(w); w/=W; r=5.; q=[(0,up),(W*.35,up*.72),(W*.68,up*.36),(W-r*1.15,1.9)]+[(W-r+r*math.sin(a),-r+r*math.cos(a)+.6) for a in np.radians([25,50,75,90])]+[(W+.2,-rm*.6),(W-.2,-rm)]
        q=np.array(q); t=np.gradient(q,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; n=np.c_[t[:,1],-t[:,0]]; q=q+n*d; q[-1,1]=-rm; R.append([(ix+w[0]*a,iy+w[1]*a,z+b) for a,b in q])
    return np.array(R)+U
rib=gridsolid(ribbon(0),ribbon(2.6)); print('strip',rib.is_valid,round(rib.volume/1e3,1))
pr=lambda g,z0=200,z1=420:Solid.extrude(Face(Wire.make_polygon([Vector(x,y,z0) for x,y in np.array(g.exterior.coords)[:-1]],close=True)),Vector(0,0,z1-z0))
mv=lambda g:shapely.affinity.translate(g,0,U[1]); rr=lambda g,r:g.buffer(-r,quad_segs=8).buffer(2*r,quad_segs=8).buffer(-r,quad_segs=8)
PAD=mv(rr(_P([(591,1577),(640,1577),(640,1505),(628,1500),(616,1487),(607,1474),(600,1473),(593,1480),(591,1492)]),3)); PKT=mv(rr(_P([(588.5,1592),(623.5,1592),(623.5,1686),(588.5,1684)]),9)); NOT=mv(rr(_P([(594,1399),(640,1399),(640,1466),(604,1466),(600,1460),(594,1420)]),3))
cv_=rib-pr(PAD.buffer(1.1))-pr(PKT)-pr(NOT)
zf=lambda y:np.interp(y-U[1],ST[:,3],ST[:,4])+U[2]
def tub(g,y0,y1,dz,th):                             # pocket: walls and floor, open at the top
    o=pr(g.buffer(1.6),zf(y0)-dz-2,zf(y0)+30)-pr(g,zf(y0)-dz,zf(y0)+40); return o
above=gridsolid(ribbon(1.2)+[0,0,0],ribbon(1.2)+[0,0,70]); pk=tub(PKT,1610,1690,33,1.6)-above; pk=one(pk)
cov=one(cv_+pk); add('seat_side_cover_outer','Seat outer side cover with pocket',A,cov,'#1b1c1e','ABS','detailed',SV,side='left')
pad_=one((rib&pr(PAD))+(gridsolid(ribbon(2.4),ribbon(6.))&pr(PAD.buffer(-3)))); add('seat_release_paddle','Seat paddle behind the switch',A,pad_,'#222326','ABS','detailed',SV+'; releases the backrest',side='left')
# lower part of the cover: black, set back under the strip, bulging round the switch
LP=[(560,1392),(574,1386),(588,1390),(598,1402),(604,1420),(607,1450),(612,1480),(617,1510),(619,1560),(619,1640),(618,1690),(612,1706),(598,1712)]
q_=np.array(LP,float); s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q_,axis=0),axis=1))]; q_=CubicSpline(s_,q_)(np.linspace(0,s_[-1],60)); T_=np.gradient(q_,axis=0); T_/=np.linalg.norm(T_,axis=1)[:,None]; N_=np.c_[T_[:,1],-T_[:,0]]
def low(d):
    R=[]
    for (x,y),n in zip(q_,N_):
        zt=float(np.interp(y,[1386,1400,1460,1600,1712],[318,312,306,308,304])); zb=float(np.interp(y,[1386,1410,1450,1520,1600,1712],[262,246,238,236,244,250])); R.append([(x+n[0]*(o-d),y+n[1]*(o-d),zt+(zb-zt)*f) for f,o in((0,0),(.12,1.5),(.3,3),(.5,3.5),(.7,2.),(.85,-1.5),(.95,-6),(1,-11))])
    return np.array(R)+U
lw=gridsolid(low(0),low(2.4)); SWO=mv(_P([(585,1406.5),(640,1406.5),(640,1458.5),(585,1458.5)])); lw=lw-pr(SWO,249.,300); lw=one(lw); print('lower cover',lw.is_valid,round(lw.volume/1e3,1))
add('seat_side_cover_lower','Seat outer side cover, lower part',A,lw,'#17181a','ABS','detailed',SV,side='left')
# ---- power seat switch (BMW 61318407547 is the button): button with toothed edge and arrows, housing, coupling lever
exec(open('work/w/build/seatswitch.py').read())
# ---- belt buckle beside the console, on the seat: position from the scan
q=TC*Location((104,61,-6),(0,-14,-14))
bk=Pos(0,0,-26)*Box(48,30,62); bk=fil(bk,bk.edges(),4); bk-=Pos(0,0,3)*Box(38,20,8); bk=one(bk); L1=q*bk; L2=q*(Pos(0,0,1.5)*Box(37,19,6.5))
add('belt_buckle','Seat belt buckle',A,mx(L1),'#17181a','ABS','detailed','position and size from the phone scan (passenger side); driver\'s side mirrored',side='left')
add('belt_buckle_button','Seat belt buckle button',A,mx(L2),'#c8402f','ABS','detailed','phone scan',side='left')

# ---- hidden corners cut away where the slanted wall, the frame and the buckle's stalk need the room (drawing and mesh alike)
def carve(name,tool):
    import manifold3d as mf
    r=[q for q in REG if q['name']==name][0]; k=one(r['sol']-tool)
    if r['mesh'] is not None:
        M=lambda m:mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32))); tm_=trimesh.Trimesh(*(lambda v,f:([tuple(p) for p in v],f))(*tool.tessellate(.2,.3))); tm_.merge_vertices(); a=r['mesh'].copy(); a.merge_vertices()
        q=(M(a)-M(tm_)); q=max(q.decompose(),key=lambda x:x.volume()).to_mesh(); r['mesh']=trimesh.Trimesh(q.vert_properties[:,:3],q.tri_verts)
    print('carved',name,round((r['sol'].volume-k.volume)/1e3,1),'cc',k.is_valid,r['mesh'] is None or r['mesh'].is_watertight); r['sol']=k
def prx_(P,x0,x1): return Solid.extrude(Face(Wire.make_polygon([Vector(x0,y,z) for y,z in P],close=True)),Vector(x1-x0,0,0))
WALL_=[(1822,150),(1822,331),(1835,346),(1990,446),(2062,492),(2110,470),(2110,150)]
for n_ in('seat_backrest','seat_rear_panel'): carve(n_,prx_(WALL_,60,660))
carve('seat_cushion',bx(100,612,1752,1840,190,257)); carve('seat_cushion',bx(80,150.5,1673,1740,262,362)); carve('seat_cushion',bx(140,157.5,1695,1734,262,292)); carve('seat_cushion',bx(316,331,1722,1757,240,262))
carve('seat_side_cover_outer',prx_(WALL_,60,660)); carve('seat_side_cover_lower',bx(560,620,1396,1772,188,220.5)); carve('seat_side_cover_lower',bx(614.5,630,1600,1712,253.5,290))
