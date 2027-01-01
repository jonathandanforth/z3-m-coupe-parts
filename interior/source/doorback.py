"""What sits on the back of the door card: brackets for the clips, melted studs, raised dots, mesh patch, folded cover ends with staples round the handle opening, foot of the grab handle, tags on the wiring.
Read off front and back photos of a loose pair of cards (same pressing, roadster 1997), laid flat to scale on the six clip holes of the door steel; left and right card agree within 2 mm. Close-ups of the handle opening and of the loudspeakers for the small shapes."""
from doorbase import *
import trimesh, shapely, shapely.affinity
from scipy.spatial import cKDTree
def WL(P):                                  # loose card laid flat -> card on the car: the flat card came out 2.5 % too long, all of it toward the front (scan and photo of 30 Dec)
    P=np.array(P,float); P[:,0]+=np.interp(P[:,0],[893,1000,1210,1345,1450,1850],[24,22,15.5,10.5,7,0]); P[:,1]+=np.interp(P[:,1],[400,520,560,715],[0,3,6,3])*np.interp(P[:,0],[900,1350,1750],[1,1,0]); return P
PB='Photos of the backs of a loose pair of door cards with the same pressing (not from this car), laid flat to scale on the clip holes of the door steel, about 2 mm'
_m=trimesh.load('work/w/raw/door_panel_main.stl'); _v=F.tocard(_m.vertices); _m=trimesh.Trimesh(_v,_m.faces,process=False)
def bk(P):                                  # depth of the card's back at (y,z)
    P=np.atleast_2d(np.array(P,float)); o=np.c_[np.full(len(P),720.),P]; l,i,_=_m.ray.intersects_location(o,np.tile([-1.,0,0],(len(P),1)),multiple_hits=False); x=np.full(len(P),np.nan); x[i]=l[:,0]; return x
XP=lambda x,y,z,ang=0:Plane(origin=(x,y,z),x_dir=(0,math.cos(ang),math.sin(ang)),z_dir=(1,0,0)).location        # local x along ang in the card's plane, z outward
def rev(p): return Solid.revolve(Face(Wire.make_polygon([Vector(r,0,z) for r,z in p],close=True)),360,Axis.Z)
MINB=(Align.CENTER,Align.CENTER,Align.MIN)
MN=CARD(import_step('work/w/raw/door_panel_main.step').solids()[0])
# ---- brackets with the clips' seats
DIR=[(-1,0),(-.71,-.71),(0,-1),(0,-1),(0,-1)]; br=[]
for (y,z),(dy,dz) in zip(CP,DIR):
    a=math.atan2(dz,dy)+math.pi/2; g=SP([(-23.5,16.5),(-23.5,-9.5),(-14.5,-16.5),(14.5,-16.5),(23.5,-9.5),(23.5,16.5)]); c,s=math.cos(a),math.sin(a); W=SP([(y+c*u-s*v,z+s*u+c*v) for u,v in g.exterior.coords]).intersection(F.OUT.buffer(-4.5))
    q=np.array(W.exterior.coords)[:-1]; x=bk(np.vstack([q*.9+.1*np.array([y,z]),[[y,z]]])); x0=float(np.nanmedian(x))+.05; x1=BACK+EB(y)-.05; L=XP(0,y,z,a); lo=max(x0,x1-7.5)
    
    if x1-lo<2.2: lo=x1-2.2; print('bracket thin',y,z,round(x1-lo,1))
    b=pz(W,lo,min(lo+2,x1-1.2)); b=b+(L*Pos(0,-1.5,lo)*Box(21,21,x1-lo,align=MINB))+(L*Pos(0,-1.5,lo)*Box(44,1.6,(x1-lo)*.7,align=MINB)).intersect(pz(W.buffer(-.3),600,700))+(L*Pos(0,8,lo)*Box(1.6,15,(x1-lo)*.75,align=MINB)).intersect(pz(W.buffer(-.3),600,700))
    b=b-(L*Pos(0,0,lo-1)*Cylinder(4.4,40,align=MINB)); b=one(b); b=one(b-MN); br.append(b)
# the card with side airbag has one long plate for both rear clips, with a boss for the screw behind the airbag tag
import doorplate as DP, trimesh as _tm
W=DP.PLATE.intersection(F.OUT.buffer(-5)); W=max(getattr(W,'geoms',[W]),key=lambda q:q.area); c_=np.array([(y,z) for y in np.arange(1772,1854,8.) for z in np.arange(530,736,8.) if W.contains(shapely.Point(y,z))]); xx=bk(c_); print('plate: back of the card there',np.nanmin(xx),np.nanmedian(xx),np.nanmax(xx),'rim',BACK+EB(1772),BACK+EB(1850))
sh=np.zeros(2)
from scipy.interpolate import griddata
gy=np.arange(1766,1858,6.); gz=np.arange(522,742,6.); GY_,GZ_=np.meshgrid(gy,gz,indexing='ij'); k_=np.isfinite(xx); X_=griddata(c_[k_],xx[k_],(GY_,GZ_),method='nearest'); from scipy.ndimage import gaussian_filter as _gf, maximum_filter as _mf
X_=_gf(_mf(X_,3),1.6); rim=np.array([[BACK+EB(y)-.05 for z in gz] for y in gy]); X_=np.minimum(X_+.1,rim-3.2)
import sill as SL
def slab(d0,d1): return SL.gridsolid(np.dstack([X_+d1,GY_,GZ_]),np.dstack([X_+d0,GY_,GZ_]))
pl=slab(0,2.2)&pz(W,600,720); up=slab(0,3.4)&pz(shapely.affinity.translate(DP.UPPER,0,-7).intersection(W),600,720); pl=one(pl+up)
for P,(cy,cz) in((DP.PAD1,DP.CLIP[0]),(DP.PAD2,DP.CLIP[1])):
    Pi=P.intersection(F.OUT.buffer(-3)); x1=BACK+EB(cy)-.05; xl=float(X_[abs(gy-cy).argmin(),abs(gz-cz).argmin()]); pl=pl+(pz(Pi,xl+.2,x1)-pz(Pi.buffer(-1.8),xl-3,x1-1.8)); pl=pl-Pos(xl-5,cy,cz)*Rot(0,90,0)*Cylinder(4.4,40,align=MINB)
for r_ in DP.RIBS: 
    g_=shapely.LineString([tuple(q) for q in r_]).buffer(.8).intersection(W.buffer(-.3))
    if g_.area>1: pl=pl+(slab(1.8,6)&pz(g_,600,BACK+EB(1850)-.3 if r_[0][1]>600 else BACK+EB(1790)-.3))
by,bz=DP.BOSS+sh; xb_=float(X_[abs(gy-by).argmin(),abs(gz-bz).argmin()]); xm=BACK+EB(by)-.1; hb=max(3.,xm-xb_)
pl=pl+Pos(xb_+.6,by,bz)*Rot(0,90,0)*one(rev([(0,hb-.6),(5.2,hb-.6),(7.6,hb-1.4),(8.6,hb*.45),(9.3,1.),(9.3,0),(0,0)])); pl=pl-Pos(xb_-6,by,bz)*Rot(0,90,0)*Cylinder(2.35,40,align=MINB)-Pos(xb_-6,by,bz)*Rot(0,90,0)*Cylinder(6.4,hb+4.2,align=MINB)
for q in DP.SQ: pl=pl-pz(shapely.affinity.translate(q,*sh),600,720)
xd=float(X_[abs(gy-DP.DISC[0]).argmin(),abs(gz-DP.DISC[1]).argmin()])+2.2
for (cy,cz),r in((DP.DISC,11.2),(DP.DISC+[2.5,7.],4.6),(DP.DISC+[-4.4,-5.2],4.6),(DP.DISC+[5.8,-3.6],4.2)): pl=pl+Pos(xd-.4,cy,cz)*Rot(0,90,0)*(Cylinder(r,.65,align=MINB)-Cylinder(r-.45,.8,align=MINB))
def label(t,c,h,ang): return Plane(origin=(xd-.4,*c),x_dir=(0,math.cos(ang),math.sin(ang)),z_dir=(1,0,0)).location*extrude(Text(t,font_size=h,font_path='/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf',align=(Align.CENTER,Align.CENTER)),.75)
c0_=np.array(DP.BOX.centroid.coords[0]); up_=math.atan2(*(DP.T([(775,768)])[0]-DP.T([(775,1000)])[0])[::-1]); u_=np.array([math.cos(up_),math.sin(up_)]); v_=np.array([-u_[1],u_[0]])
pl=pl+label('> ABS + PC <',c0_-v_*2.6,3.6,up_)+(pz(DP.BOX,xd-.4,xd+.3)-pz(DP.BOX.buffer(-.45),xd-1,xd+1)); pl=pl+label('LH',DP.RH,10.,math.radians(-3))
pl=one(pl); pl=one(pl-MN); br.append(pl); print('plate',pl.is_valid,round(pl.volume/1e3,1))
add('door_clip_brackets','Door panel clip brackets (5) and long clip plate',A,br,'#17181a','ABS','detailed',PB+'. Plate from a close-up of the back of a card with side airbag, laid over the card\'s edge, about 1 mm; its two clips, boss and tag openings as there',side='left')
# ---- melted studs that hold the molding, the inserts and the handle
ST=[tuple(q) for q in WL([(1235,709),(1300.4,710),(1366.3,711.9),(1432.6,712.2),(1499.6,714),(1568.9,714),(1306.7,692.6),(1518,632),(1286.3,583),(1639.6,716.7),(1708,717.8),(1738.9,725),(1787.4,726.3),(1854.4,730),(1601.5,671.9),(1699.6,621.5),(1026,700),(1052,697),(916.5,678),(1035,643.5),(1107.7,677.7),(1173,655.8),(1138.8,703),(1185.8,705),(921,595.4),(1007.7,599.6),(980,553),(1152,545.4),(1214.6,686.5)])]
CUT=None; stn=[]; xs=bk(ST); stp=[]
prof=lambda h:rev([(0,h*.35),(1.1,h*.35),(1.9,h*.75),(3.1,h),(4.3,h*.8),(5.,.0),(5.,-.6),(0,-.6)])
for (y,z),x in zip(ST,xs):
    if not np.isfinite(x): print('stud off',y,z); continue
    h=min(2.6,BACK+EB(y)+.6-x); 
    if h<.6: h=.6
    stn.append(XP(x,y,z)*one(prof(h))); stp.append((y,z))
x=float(bk([WL([(1162,702.7)])[0]])[0]); 
if np.isfinite(x): stn.append(XP(x,*map(float,WL([(1162,702.7)])[0]))*one(rev([(0,min(2.6,BACK+.6-x)),(4,min(2.3,BACK+.5-x)),(6.8,.5),(7,-.6),(0,-.6)]))); stp.append(tuple(WL([(1162,702.7)])[0]))
add('door_panel_studs','Melted studs on the back of the door panel (28)',A,[one(q) for q in stn],'#1a1b1d','ABS','detailed',PB+'; 10 mm wide with a dimple, from the close-up of the handle opening',side='left')
# ---- raised dots, a punched pattern of small crosses
dt=WL(np.load('work/w/build/door_dots.npy')); T=cKDTree(np.array(stp)); C_=cKDTree(np.array(CP)); ok=(T.query(dt)[0]>8.5)&(C_.query(dt)[0]>27)&~np.array([W.buffer(2.5).contains(shapely.Point(*p)) for p in dt])
inn=F.OUT.buffer(-12).difference(TBX.buffer(6)) if 'TBX' in globals() else F.OUT.buffer(-12); ok&=np.array([inn.contains(Point(*p)) for p in dt]) if 'Point' in globals() else np.array([inn.contains(shapely.Point(*p)) for p in dt]); ok&=~((dt[:,0]>970)&(dt[:,0]<1284)&(dt[:,1]<520)); dt=dt[ok]; xs=bk(dt); xr=bk(dt+[2,0]); k=np.isfinite(xs)&np.isfinite(xr)&(np.abs(xs-xr)<.7); dt,xs=dt[k],xs[k]
dd=[XP(x-.3,y,z)*Cone(1.4,1.0,1.0,align=MINB) for (y,z),x in zip(dt,xs)]; print('dots',len(dd))
add('door_panel_dots',f'Raised dots on the back of the door panel ({len(dd)})',A,dd,'#a8763f','wood fiber board','detailed',PB+'; 2.8 mm wide, found in both photos',side='left')
# ---- mesh patch behind the armrest
Yg=np.arange(1440,1709,4.5); Zg=np.arange(507,590,4.5); GY,GZ=np.meshgrid(Yg,Zg,indexing='ij'); GX=bk(np.c_[GY.ravel(),GZ.ravel()]).reshape(GY.shape)
from scipy.ndimage import gaussian_filter as Gf, maximum_filter as Mx
bad=~np.isfinite(GX); GX=np.where(bad,np.nanmax(GX),GX); GX=np.maximum(Gf(Mx(GX,3),1.2),GX)+.15; w=.45; th=.5; ms=[]
def strand(P,ax):                          # flat thread following the back
    P=np.array(P); keepi=[0]
    for i in range(1,len(P)-1):
        a,b=P[keepi[-1]],P[min(i+1,len(P)-1)]; t=(P[i]-a)[ax]/((b-a)[ax]); 
        if abs(P[i][0]-(a+t*(b-a))[0])>.35 or i-keepi[-1]>=9: keepi.append(i)
    P=P[keepi+[len(P)-1]]; s=[]
    for x,y,z in P: s.append([(x,y-w,z),(x,y+w,z),(x+th,y+w,z),(x+th,y-w,z)] if ax==2 else [(x+.25,y,z-w),(x+.25,y,z+w),(x+.25+th,y,z+w),(x+.25+th,y,z-w)])
    return polyloft(s)
for i in range(0,len(Yg)): ms.append(strand([(GX[i,j],Yg[i],Zg[j]) for j in range(len(Zg))],2))
for j in range(0,len(Zg)): ms.append(strand([(GX[i,j],Yg[i],Zg[j]) for i in range(len(Yg))],1))
add('door_panel_mesh','Mesh patch behind the armrest',A,ms,'#d9cfa2','glass fiber mesh','detailed',PB+'; 4.5 mm mesh',side='left')
# ---- cover ends folded through the handle opening, stapled
c0=np.array([1389.,654.5]); hy,hz=44.,32.; tabs=[]; stl=[]
for pts,sa in(([(1345,626),(1345,683),(1316,652)],math.pi/2),([(1433,683),(1433,626),(1467,652)],math.pi/2),([(1349,686),(1429,686),(1387,706.5)],0.),([(1429,622),(1349,622),(1390,607)],0.)):
    pts=[tuple(q) for q in WL(pts)]; g=SP(pts).buffer(-1).buffer(1); q=np.array(g.exterior.coords)[:-1]; cx,cz=np.mean(pts,axis=0); xx=bk(np.vstack([q*.8+.2*np.array([cx,cz]),[[cx,cz]]])); x=float(np.nanmax(xx)) if np.isfinite(xx).any() else BACK
    t=pz(g,x+.05,x+1.15); tabs.append(one(t)); 
    for s in(-1,1): 
        o=np.array([cx,cz])+s*5.5*np.array([math.cos(sa),math.sin(sa)]); stl.append(XP(x+1.1,*o,sa+.18*s)*Box(9,.9,.6,align=MINB))
add('door_handle_wrap','Cover ends folded over at the handle opening (4)',A,tabs,'#242527','leather','detailed',PB,side='left')
add('door_handle_staples','Staples in the folded cover ends (8)',A,stl,'#c3c6ca','steel wire','detailed',PB,side='left')
shift()
