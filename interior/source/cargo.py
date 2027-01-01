"""Cargo area of the stock car: floor carpet, molded side carpets with their tie-down cups, tool flap, and the padded trim along the side glass.
Read from an open-hatch photo of a silver 1999 M Coupe (camera solved with points near and far, about 6 px of 2000), checked against the owner's measured mounting points, the tool trays under the carpet and the covers behind the seats."""
from base import *
from surfmesh import fmesh
from scipy.interpolate import PchipInterpolator as Pc
from scipy.ndimage import gaussian_filter1d as gs1
import trimesh,json
A='Cargo area'
S1='open-hatch photo of a silver 1999 M Coupe with matched camera, about 1 cm; '
zf=lambda y:500.+.0386*(np.asarray(y,float)-2404.)                 # top of the floor carpet: it lies on the rims of tool tray and jack tray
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
# ---------------------------------------------------------------- side carpets: sections (distance from the car's middle, height) by station
K=9
def tab(rows): Y=np.array([r[0] for r in rows],float); return Y,np.array([[(a,float(zf(r[0])) if z is None else z) for a,z in r[1]] for r in rows],float)
FRONT=[(2384,[(391,None),(390,560),(393,605),(404,644),(424,676),(454,715),(500,736),(541,746),(580,751)]),
(2398,[(409,None),(408,560),(409,605),(417,644),(434,676),(462,715),(504,738),(543,748),(582,754)]),
(2425,[(414,None),(417,560),(422,605),(431,644),(445,676),(474,715),(510,740),(545,751),(584,758)]),
(2520,[(422,None),(428,560),(435,605),(443,644),(456,676),(484,715),(515,742),(549,756),(586,765)]),
(2620,[(438,None),(443,560),(449,605),(457,644),(469,676),(494,715),(519,743),(553,761),(590,773)])]
LEFT=FRONT+[(2690,[(458,None),(466,560),(473,605),(480,644),(489,676),(503,715),(523,745),(552,770),(588,785)]),
(2750,[(486,None),(492,560),(496,605),(500,644),(504,676),(512,715),(525,747),(546,776),(570,796)]),
(2805,[(516,None),(521,560),(524,605),(526,644),(527,676),(527,715),(526,747),(524,780),(522,806)]),
(2860,[(548,None),(550,560),(549,605),(547,644),(544,676),(537,715),(526,747),(510,785),(497,812)]),
(2900,[(550,None),(549,560),(547,605),(543,644),(538,676),(528,715),(515,747),(498,787),(484,818)])]
RIGHT=FRONT+[(2700,[(458,None),(470,560),(480,605),(489,644),(497,676),(508,715),(525,745),(556,768),(592,784)]),
(2752,[(462,None),(473,560),(483,605),(492,644),(500,676),(511,715),(526,750),(553,777),(586,794)])]
def grid(rows,n,k=26,down=9.):
    Y,Q=tab(rows); f=Pc(Y,Q,axis=0); y=np.r_[np.linspace(Y[0],Y[2],7)[:-1],np.linspace(Y[2],Y[-1],n)]; o=[]
    for v in y:
        q=f(v).copy(); q=np.r_[[[q[0,0],q[0,1]-down]],q]; s=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; g=np.linspace(0,s[-1],201); c=Pc(s,q,axis=0)(g); c[:,0]=gs1(c[:,0],9,mode='nearest'); e=c[-1]; c[:,1]=gs1(c[:,1],5,mode='nearest'); i=np.linspace(0,200,k); o.append(np.c_[np.interp(i,np.arange(201),c[:,0]),np.full(k,v),np.interp(i,np.arange(201),c[:,1])])
    P=np.array(o); u=np.linspace(0,1,241); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=2).mean(1))]; D=np.array([np.interp(u*s[-1],s,P[:,j,c]) for j in range(k) for c in range(3)]).T
    D=gs1(np.pad(D,((40,40),(0,0)),mode='reflect',reflect_type='odd'),4,axis=0)[40:-40].reshape(241,k,3); return D[np.linspace(0,240,n+6).astype(int)]
CT=5.                                                             # carpet thickness
GL,GR=grid(LEFT,30),grid(RIGHT,24); TO=(0,2600,700)
def at(G,y,z):                                                     # point and normal of a side carpet at a place along the car and a height
    N=normals(G,TO); d=np.hypot(G[...,1]-y,G[...,2]-z); i=np.argsort(d.ravel())[:9]; w=1/(d.ravel()[i]+.5)**2; w/=w.sum(); p=(G.reshape(-1,3)[i]*w[:,None]).sum(0); n=(N.reshape(-1,3)[i]*w[:,None]).sum(0); return p,n/np.linalg.norm(n)
import time; T0_=time.time(); tick=lambda n:print('  t',n,round(time.time()-T0_),flush=True)
sL,sR=sheet(GL,CT,TO),sheet(GR,CT,TO); tick('side')
# ---------------------------------------------------------------- tie-down cups: black recess at the edge of the floor, with a steel eye
def frame(p,n,up=(0,0,1)):
    n=np.array(n,float); x=np.cross(up,n); x/=np.linalg.norm(x); return Plane(origin=V3(p),x_dir=V3(x),z_dir=V3(n))      # z toward the cabin
cups,eyes,cuts,fcut=[],[],[],[]
for G in(GL,GR):
    p,n=at(G,2621,517.); p=p.copy(); p[2]=516.; pl=frame(p,n); rr=lambda a,b,r:RectangleRounded(a,b,r)
    fl=extrude(pl*rr(94,46,12),1.8,both=False); fl=fil(fl,fl.faces().sort_by(lambda f:-(np.array(tuple(f.center()))-p)@n)[0].edges(),1.1)
    out=Solid.make_loft([(pl*rr(88,40,10)).outer_wire() if hasattr(pl*rr(88,40,10),'outer_wire') else (pl*rr(88,40,10)).wires()[0],(pl.offset(-20)*rr(78,31,8)).wires()[0]])
    inn=Solid.make_loft([(pl.offset(2)*rr(83.6,35.6,8.5)).wires()[0],(pl.offset(-17.8)*rr(74,27,6.5)).wires()[0]])
    cup=one(fl+out-inn); cups.append(cup); cuts.append(extrude(pl.offset(-30)*rr(89,41,10.5),60)); fcut.append(extrude(pl.offset(-30)*rr(95,47,12.5),32.4))
    ey=pl.offset(-6)*Rot(0,90,0)*Cylinder(3.1,46); ends=[pl.offset(-6)*Pos(sx*23,0,0)*Sphere(3.1) for sx in(-1,1)]+[pl.offset(-11.5)*Pos(sx*23,0,0)*Cylinder(3.1,11.6) for sx in(-1,1)]
    for e in ends: ey=ey+e
    eyes.append(one(ey)); 
print('cup place',np.round(p,1),np.round(n,3))
sL,sR=one(sL-cuts[0]),one(sR-cuts[1]); tick('cups')
# ---------------------------------------------------------------- flap over the tools on the right: flat carpeted panel on two turn fasteners
P0=np.array([451.,2700.,500.]); vv=np.array([66.,0,276.]); vv/=np.linalg.norm(vv); nn=np.array([-vv[2],0,vv[0]]); FP=Plane(origin=V3(P0+nn*1.),x_dir=Vector(0,1,0),z_dir=V3(nn))      # x along the car, y up the panel
if abs(FP.y_dir.Z-vv[2])>.01: FP=Plane(origin=FP.origin,x_dir=Vector(0,-1,0),z_dir=FP.z_dir); sx=-1
else: sx=1
FO=[(27.5, 10.1), (12.8, 66.2), (-8.1, 178.9), (-11.4, 215.3), (17.9, 284.2), (60.0, 299.0), (96.3, 297.2), (125.6, 285.7), (162.3, 262.2), (198.2, 245.068), (199.6, 232.1), (205.7, 182.5), (206.7, 121.6), (191.6, 16.0)]; FO[0]=(FO[0][0],float((zf(2700+FO[0][0])+1.2-501.6)/.97)); FO[-1]=(FO[-1][0],float((zf(2700+FO[-1][0])+1.2-501.6)/.97))
def spline_out(P,corner=()):                                       # smooth closed outline with straight foot
    a=np.array(P,float); t=np.r_[0,np.cumsum(np.hypot(*np.diff(a,axis=0).T))]; f=Pc(t,a,axis=0)(np.linspace(0,t[-1],240)); f=np.c_[gs1(f[:,0],5,mode='nearest'),gs1(f[:,1],5,mode='nearest')]; f[0]=a[0]; f[-1]=a[-1]; return f
fo=spline_out(FO); w=[(sx*x,y) for x,y in fo]
def pane(o,t,z0=0.):
    e=Edge.make_spline([FP.from_local_coords(Vector(x,y,z0)) for x,y in o[::6].tolist()+[o[-1].tolist()]] if isinstance(o,np.ndarray) else [FP.from_local_coords(Vector(x,y,z0)) for x,y in o])
    l=Edge.make_line(e@1,e@0); return Solid.extrude(Face(Wire([e,l])),V3(nn*t))
W=np.array(w); fp=pane(W,6.); top=[f for f in fp.faces() if (np.array(tuple(f.center()))-np.array(tuple(fp.center())))@nn>2.5]
fp=fil(fp,top[0].edges(),1.6)
from shapely.geometry import Polygon as SP,LineString
def poly_on(pg,z0,t):                                              # shapely polygon standing on the flap
    def wire(c): return Wire.make_polygon([FP.from_local_coords(Vector(sx*x,y,z0)) for x,y in list(c)[:-1]],close=True)
    f=Face(wire(pg.exterior.coords),[wire(i.coords) for i in pg.interiors]); return Solid.extrude(f,V3(nn*t))
KN=[(20.4, 179.4), (47.6, 49.6)]; kn=[]
for x,y in KN:
    c=FP*Pos(sx*x,y,0); b=c*Pos(0,0,3.2)*Cylinder(5,18.4); d=c*Pos(0,0,6.)*Cylinder(9.2,4.4,align=(Align.CENTER,Align.CENTER,Align.MIN)); d=fil(d,d.faces().filter_by(lambda f:abs(f.normal_at().dot(V3(nn)))>.99).sort_by(lambda f:-(np.array(tuple(f.center()))@nn))[0].edges(),2.2); sl=c*Rot(0,0,35)*Pos(0,0,10.2)*Box(11,1.8,2.)
    fp=fp-c*Cylinder(5.3,40); kn.append(one(d+b-sl))
fp=one(fp)
for x,y in KN: sR=sR-FP*Pos(sx*x,y,-12)*Cylinder(6.2,30)
sR=one(sR)
tick('flap')
# label: pressure gauge, wrench on a wheel nut, warning triangle, in white on black
LC=np.array([[60.4, 188.0], [151.6, 190.8], [154.5, 173.0], [63.3, 168.9]]); c0=LC.mean(0); ax_=(LC[1]+LC[2]-LC[0]-LC[3])/2; Lw=np.linalg.norm(ax_); ax_/=Lw; ay_=np.array([-ax_[1],ax_[0]])
import shapely,shapely.affinity as sa,shapely.ops as so
def ring(cx,cy,r,w,a0=0,a1=360): t=np.radians(np.linspace(a0,a1,40)); return LineString(np.c_[cx+r*np.cos(t),cy+r*np.sin(t)]).buffer(w/2)
ln=lambda p,w:LineString(p).buffer(w/2)
gauge=shapely.unary_union([ring(0,-1.5,7.2,1.3,18,162)]+[ln([(np.cos(a)*5.2,-1.5+np.sin(a)*5.2),(np.cos(a)*7.2,-1.5+np.sin(a)*7.2)],.8) for a in np.radians([30,60,90,120,150])]+[ln([(0,-5.5),(0,3)],1.1),SP([(-1.9,1.6),(1.9,1.6),(0,4.6)]),ln([(-3.2,-5.6),(3.2,-5.6)],1.2)])
wrench=shapely.unary_union([ring(-5.2,0,3.4,1.4),ln([(-1.8,1.7),(6.5,1.7)],1.2),ln([(-1.8,-1.7),(6.5,-1.7)],1.2),ln([(6.5,3.4),(6.5,-3.4)],1.3),shapely.Point(-5.2,0).buffer(1.1)])
tri=SP([(-7.6,-6),(7.6,-6),(0,7.2)]).buffer(.4); tri=tri.difference(SP([(-5.2,-4.6),(5.2,-4.6),(0,4.5)])).union(SP([(-3.3,-3.5),(3.3,-3.5),(0,2.2)]))
put=lambda g,u:sa.affine_transform(g,[ax_[0],ay_[0],ax_[1],ay_[1],c0[0]+ax_[0]*u,c0[1]+ax_[1]*u])
Lh=19.5; plate=put(shapely.box(-Lw/2,-Lh/2,Lw/2,Lh/2),0); lab=poly_on(plate,6.05,.35); sym=[]
for g,u in((gauge,-Lw/2+16),(wrench,0),(tri,Lw/2-15)):
    g=put(sa.scale(g,1.12,1.12,origin=(0,0)),u)
    for q in getattr(g,'geoms',[g]): sym.append(poly_on(q.simplify(.05),6.42,.18))
# ---------------------------------------------------------------- floor carpet on the tool trays, with the fold line for the tray
def edge(G,g=.6): return [(min(float(np.interp(y,G[:,i_,1],G[:,i_,0])) for i_ in range(5))-g,y) for y in np.r_[2386.,np.arange(2392,2440,8),np.arange(2450,G[-1,0,1]+1,25)]]
eR=[(-a,y) for a,y in edge(GR)]; eL=[(a,y) for a,y in edge(GL) if y<2822]
OUT=eR+[(-451,2780),(-451,2850),(-444,2892),(-424,2922),(-386,2942),(-330,2951),(-240,2956),(-12,2960),(240,2955),(350,2947),(420,2922),(470,2888),(505,2850)]+eL[::-1]
pg=SP(OUT).buffer(-3).buffer(6).buffer(-3).simplify(.15)
def top_cut(d): return Solid.extrude(Face(Wire.make_polygon([Vector(-800,2300,float(zf(2300))+d),Vector(800,2300,float(zf(2300))+d),Vector(800,3100,float(zf(3100))+d),Vector(-800,3100,float(zf(3100))+d)],close=True)),Vector(0,0,90))
co=np.array(pg.exterior.coords)[:-1]; fl=Solid.extrude(Face(Wire.make_polygon([Vector(x,y,440) for x,y in co],close=True)),Vector(0,0,140)); fl=one(fl-top_cut(0)); fl=one(fl&top_cut(-5.5))
a=np.degrees(np.arctan(.0386)); gv=Pos(0,2662,float(zf(2662)))*Rot(a,0,0)*Rot(45,0,0)*Box(1200,1.5,1.5); fl=one(fl-gv)
fl=fl-fcut[0]-mir(fcut[1])
fl=one(fl)
def eb(ps,pad=.6):   # clear the cups' flanges
    global fl
    for q in ps: fl=fl-q
fl=one(fl)
tick('floor')
# foam strip under the carpet, right of the jack tray
rt=SP([(-409,2410),(-409,2925),(-446,2885),(-446,2660),(-428,2560),(-419,2452),(-413,2415)]).buffer(-2.); pad=Solid.extrude(Face(Wire.make_polygon([Vector(x,y,441.2) for x,y in list(rt.exterior.coords)[:-1]],close=True)),Vector(0,0,120)); pad=one(pad-top_cut(-6.))
pad=pad-mir(fcut[1]); pad=one(pad)
# ---------------------------------------------------------------- parts
C_='#26272a'; tick('pad')
add('cargo_side_carpet_left','Molded side carpet of the cargo area, left',A,sL,C_,'carpet','detailed',S1+'front end against the cover behind the seats, rear part to the sill trim from the owner\'s measured points')
add('cargo_side_carpet_right','Molded side carpet of the cargo area, right',A,mir(sR),C_,'carpet','detailed',S1+'runs behind the tool flap')
add('cargo_tie_down_cup_left','Cup of the tie-down eye, left',A,cups[0],'#141517','plastic','detailed',S1+'place agrees with the owner\'s measured tie-down points to 5 mm')
add('cargo_tie_down_cup_right','Cup of the tie-down eye, right',A,mir(cups[1]),'#141517','plastic','detailed',S1+'place agrees with the owner\'s measured tie-down points to 5 mm')
add('cargo_tie_down_eye_left','Tie-down eye, left (never use a print to hold a load)',A,eyes[0],'#8b8e92','steel','approximate',S1+'rod thickness estimated')
add('cargo_tie_down_eye_right','Tie-down eye, right (never use a print to hold a load)',A,mir(eyes[1]),'#8b8e92','steel','approximate',S1+'rod thickness estimated')
add('cargo_tool_flap','Carpeted flap over the tools, right side of the cargo area',A,mir(fp),'#303135','carpet on board','detailed',S1+'on the plane that leans out with the side wall')
add('cargo_tool_flap_knobs','Turn fasteners of the tool flap (2)',A,[mir(k) for k in kn],'#111214','plastic','detailed',S1+'slot assumed')
add('cargo_tool_flap_label','Label on the tool flap',A,mir(lab),'#0e0f10','foil','detailed',S1+'place and size')
add('cargo_tool_flap_symbols','Symbols on the flap\'s label: pressure gauge, wrench, warning triangle',A,[mir(k) for k in sym],'#e9eaec','print','detailed',S1+'drawn after the photo')
add('cargo_floor_carpet','Floor carpet of the cargo area',A,fl,C_,'carpet','detailed',S1+'lies on the rims of tool tray and jack tray, about 4.5 cm over the steel floor, and runs over the battery cover; fold line where it lifts')
add('cargo_floor_pad_right','Foam pad under the floor carpet, right of the jack tray',A,pad,'#4a4b4d','foam','approximate','listed by BMW as "Pad right" (51478400378); shape is what fits between tray and side carpet')
