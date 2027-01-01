from base import *
import trimesh,copy
A='Cabin lining'; EST='estimated from the body model; not measured'
car=lambda n:trimesh.load(f'/tmp/w/car/{n}.stl')
def zsurf(m,X,Y,low=True):
    v=m.vertices; f=m.triangles; out=np.full((len(Y),len(X)),np.nan); tri=f; a,b,c=tri[:,0],tri[:,1],tri[:,2]
    for i,y in enumerate(Y):
        for j,x in enumerate(X):
            d=(b[:,1]-c[:,1])*(a[:,0]-c[:,0])+(c[:,0]-b[:,0])*(a[:,1]-c[:,1]); 
            with np.errstate(all='ignore'): l1=((b[:,1]-c[:,1])*(x-c[:,0])+(c[:,0]-b[:,0])*(y-c[:,1]))/d; l2=((c[:,1]-a[:,1])*(x-c[:,0])+(a[:,0]-c[:,0])*(y-c[:,1]))/d
            l3=1-l1-l2; k=(l1>=-1e-6)&(l2>=-1e-6)&(l3>=-1e-6)
            if k.any(): z=(l1*a[:,2]+l2*b[:,2]+l3*c[:,2])[k]; out[i,j]=z.min() if low else z.max()
    return out
roof=car('Roof_panel'); X=np.linspace(-405,405,13); Y=np.linspace(1300,2590,16); Z=zsurf(roof,X,Y); 
Z=np.array([np.interp(X,X[~np.isnan(r)],r[~np.isnan(r)]) for r in Z])-20-14*(np.abs(X)/405)[None]**4
def slab(Z,t):
    f=Face.make_surface_from_array_of_points([[Vector(x,y,z) for x,z in zip(X,r)] for y,r in zip(Y,Z)],tol=.6,min_deg=3,max_deg=3); return Solid.thicken(f,t)
hd=slab(Z,-5); 
hd-=Pos(0,1395,1200)*Box(150,95,200); add('headliner','Headliner',A,one(hd),'#8d8a84','fabric over fiberboard','approximate','offset 20 mm inside the scanned roof; not measured')
zc=lambda x,y:float(np.interp(y,Y,[np.interp(x,X,r) for r in Z]))
dl=Pos(0,1395,zc(0,1395)-5)*Box(146,91,18); dl=fil(dl,dl.edges().filter_by(Axis.Z),8); dl-=Pos(0,1395,zc(0,1395)-15)*Box(66,60,6); 
for s in(-1,1): dl-=Pos(s*52,1395,zc(0,1395)-15)*Cylinder(17,6)
add('dome_light','Dome light and map lights',A,one(dl),'#d9d6cf','ABS','approximate','photos of a matching M Coupe, position estimated')
for s,n in((1,'left'),):
    z=zc(300,2330)-6; sg=Pos(300,2330,z-3)*(Cylinder(78,12)-Pos(0,0,-5)*Cylinder(66,4)); 
    for i in range(-5,6): sg-=Pos(300,2330+i*11,z-10)*Box(2*math.sqrt(max(64**2-(i*11)**2,1)),4,8)
    add('rear_speaker_cover','Rear speaker cover in the headliner',A,one(sg),'#77746e','ABS','approximate','photos of a matching M Coupe, position estimated',side='left')
# interior mirror
DM=(0,26,-6)
def ell(c,a,b,d,R_=(0,0,0)):
    return Location(c,R_)*(Sphere(1).scale(1) if 0 else scale(Sphere(1),by=(a,b,d)))
MR=Location((0,1231,1122),(-12,0,0)); mb=Rot(90,0,0)*extrude(Ellipse(128,37),26); mb=mb.moved(Location((0,14,0))); mb=fil(mb,mb.faces().sort_by(Axis.Y)[0].edges(),17); mb=MR*mb; ms=tube([(0,1216,1134),(0,1193,1156),(0,1216,1172)],8)+Pos(0,1218,1170)*Cylinder(20,10); add('interior_mirror','Interior mirror and stem',A,one(mb+ms),'#17181a','ABS','approximate','photos of a matching M Coupe, position estimated')
mg=Location((0,1231,1122),(-12,0,0))*Pos(0,16,0)*Rot(90,0,0)*extrude(Ellipse(106,29),2,both=True); mg-=mb; add('interior_mirror_glass','Interior mirror glass',A,one(mg),'#aeb6bd','glass','approximate','photos of a matching M Coupe')
# pillar trims follow the inside of the roof frame
fr=car('Body_side_roof_frame_left'); fl=car('Windshield')
def inner(y,zmin=880):
    s=trimesh.intersections.mesh_plane(fr,[0,1,0],[0,y,0]).reshape(-1,3); s=s[s[:,2]>zmin]; i=s[:,0].argmin(); return s[i]
pts=[]
for y in(860,950,1040,1130,1210,1280): p=inner(y,820); pts.append((p[0]-13,y+14,p[2]-32))
pts=[tuple(np.polyval(np.polyfit([p[1] for p in pts],[p[k] for p in pts],3),y) if k!=1 else y for k in range(3)) for y in(866,1000,1150,1286)]
ap=oval(pts,7,24,xd=(1,0,0)); add('a_pillar_trim','A-pillar trim',A,one(ap),'#3a3b3d','ABS','approximate','follows the roof frame of the body model',side='left')
JC="the owner\'s two cargo photos, about 2 cm"
from scipy.interpolate import PchipInterpolator as Pc
XO=Pc([790,826,900,980,1060,1130,1165],[684,676,648,618,585,552,536])                      # just inside the roof frame
XF=Pc([790,826,921,1058,1130,1165],[616,609,588,560,538,526]); XR=Pc([790,826,1000,1100,1165],[660,652,604,571,533])
def shellsec(P,z,t=3):
    """open section P (outside to inside to outside) as a thin wall of constant thickness"""
    P=np.array(P,float); d=np.diff(P,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; n=np.c_[-d[:,1],d[:,0]]; m=np.r_[n[:1],n[1:]+n[:-1],n[-1:]]
    for k in range(1,len(P)-1): m[k]/=np.dot(m[k],n[k])
    return [(x,y,z) for x,y in P]+[(x,y,z) for x,y in (P-m*t)[::-1]]
ZP=(797,826,870,921,980,1058,1110,1150)
def strip_(z): xf,xo=float(XF(z)),float(XO(z)); return [(xo,1949),(xf+5,1949),(xf+1,1952),(xf+9.5,1979),(xo,1979)]
def main_(z):
    xf,xo,xr=float(XF(z)),float(XO(z)),float(XR(z)); xr=min(xr,xo-6); xf=min(xf,xo-16); a=np.array([xf+8.5,1984]); b=np.array([xr,2050]); u=(b-a)/np.linalg.norm(b-a); n=np.array([-u[1],u[0]]); q=(a+b)/2+n*3; r=b-u*5
    a4=min(a[0]+4,xo-1); return [(xo,1982),(a4,1982),tuple(a+u*2),tuple(q),tuple(r),(min(b[0]+4,xo-1),2052),(xo,2052)]
fs_=polyloft([shellsec(strip_(z),z,-2.6) for z in ZP],False); bp=polyloft([[(x,y,z) for x,y in main_(z)] for z in ZP],False)
def sp_(z,dy=0,out=0):  # point on the strip's face, its along-width and outward directions
    v=np.array([8.5,27.,0]); v/=np.linalg.norm(v); n=np.array([-v[1],v[0],0]); return np.array([float(XF(z))+5.2,1965.5,z])+v*dy+n*out,v,n
def frame_(z,dy=0,out=0):
    p,v,n=sp_(z,dy,out); q=sp_(z+20,dy,out)[0]-p; q/=np.linalg.norm(q); n=np.cross(q,v); n*=-1 if n[0]>0 else 1; return Plane(origin=tuple(p),x_dir=tuple(v),z_dir=tuple(n)).location     # x across, z out into the cabin
sgn=1 if (frame_(1000)*Location((0,10,0))).position.Z>1000 else -1
slot=frame_(1010)*extrude(SlotOverall(100,12,rotation=90),14,both=True); fs_=one(fs_-slot)
add('b_pillar_trim','B-pillar trim',A,one(bp),'#2e2f31','ABS','detailed',JC+'; set against the roof frame of the body model',side='left')
rail=frame_(1010)*Pos(0,0,-9)*(extrude(SlotOverall(106,15,rotation=90),5.5)-Pos(0,0,2.5)*extrude(SlotOverall(96,8,rotation=90),5)); fs_=one(fs_-rail)
add('b_pillar_trim_front','B-pillar trim, belt slot strip',A,fs_,'#242527','ABS','detailed',JC,side='left')
add('belt_height_rail','Seat belt height adjuster rail',A,one(rail),'#141516','steel','approximate','sits behind the slot seen in the owner\'s cargo photo; its own shape is a guess',side='left')
# belt guide: bolted plate with a rounded plastic loop
GF=frame_(934); ol=[(0,16),(11,12),(16,0),(20,-16),(29,-30),(29,-40),(20,-47),(0,-49),(-20,-47),(-29,-40),(-29,-30),(-20,-16),(-16,0),(-11,12)]
pl_=extrude(make_face(Spline(*[(x,y*sgn) for x,y in ol],periodic=True)),5); pl_=fil(pl_,pl_.edges(),1.6); lo=tube([(-26,-30*sgn,2.5),(-20,-41*sgn,3.4),(0,-44.5*sgn,3.8),(20,-41*sgn,3.4),(26,-30*sgn,2.5)],6.4); gd=pl_+lo; gd-=Pos(0,-28.5*sgn,0)*Box(47,6.4,40); gd=GF*Pos(0,0,5.6)*one(gd)
gd=one(gd); add('belt_guide','Seat belt upper guide',A,gd,'#17181a','steel and plastic','detailed',JC,side='left')
bo=Pos(0,0,1.2)*Cylinder(5.5,8,align=(Align.CENTER,Align.CENTER,Align.MIN))+Pos(0,0,9)*Cylinder(11,2,align=(Align.CENTER,Align.CENTER,Align.MIN))+Pos(0,0,11)*extrude(RegularPolygon(9,6),5.5); bo-=Pos(0,0,14.5)*Cylinder(4.6,3); bo=one(GF*bo-gd); add('belt_guide_bolt','Seat belt guide bolt',A,bo,'#b4b8bd','steel','detailed','hex bolt seen in the owner\'s cargo photo; size estimated',side='left')
# webbing: out of the loop, twisting as it drops behind the seat to the floor
b0=np.array(tuple((GF*Location((0,-28.5*sgn,8.1))).position)); v0=np.array(tuple((GF*Location((10,0,0))).position))-np.array(tuple(GF.position)); v0/=10
ctr=np.array([b0,b0+[-7,3,-26],[563,1994,800],[547,2022,700],[518,2042,596],[504,2045,500],[500,2046,446]]); s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(ctr,axis=0),axis=1))]; cs=Pc(s_,ctr); BS=[]
for q in np.linspace(0,s_[-1],26):
    p=cs(q); f=q/s_[-1]; v=v0*(1-f)+np.array([.93,.34,0])*f; t=cs(min(q+2,s_[-1]))-cs(max(q-2,0)); t/=np.linalg.norm(t); v=v-t*np.dot(v,t); v/=np.linalg.norm(v); n=np.cross(t,v); BS.append([tuple(p+v*x+n*y) for x,y in((-23,-.7),(23,-.7),(23,.7),(-23,.7))])
bl=polyloft(BS,False); add('seat_belt_webbing','Seat belt webbing',A,one(bl-gd),'#1a1b1c','polyester','detailed','path and twist from '+JC,side='left')
# padded trim beside the cargo area: flat top along the side glass, rolled inner edge, wrapping round the pillar foot
XI=Pc([1952,1990,2050,2120,2200,2300,2420,2560],[640,612,598,574,532,516,512,514]); Z0=Pc([1952,2050,2120,2200,2300,2560],[610,645,695,742,752,756]); ZT=Pc([1952,2000,2060,2150,2300,2560],[797,801,807,813,815,816]); XQ=Pc([1952,1990,2050,2560],[678,684,686,684])
def qsec(y,t=0):
    xi,z0,zt,xo=(float(f(y)) for f in(XI,Z0,ZT,XQ)); r=min(38,(xo-xi)*.42); P=[(xi+3,z0),(xi,max(z0+4,zt-r-28))]+[(xi+r-r*math.cos(a),zt-r+r*math.sin(a)) for a in np.linspace(.05,math.pi/2,7)]+[(xi+r+(xo-14-xi-r)*.5,zt+.6),(xo-14,zt+1),(xo-6,zt+4),(xo,zt+10)]
    P=np.array(P); d=np.gradient(P,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; n=np.c_[d[:,1],-d[:,0]]; Q=P+n*3; return [(x,y,z) for x,z in P]+[(x,y,z) for x,z in Q[::-1]]
def smooth_loft(secs,split):       # each section: outer path, then inner path back; both drawn as smooth curves
    W=[]
    for s in secs:
        a=[Vector(*p) for p in s[:split]]; b=[Vector(*p) for p in s[split:]]; W.append(Wire([Edge.make_spline(a),Edge.make_line(a[-1],b[0]),Edge.make_spline(b),Edge.make_line(b[-1],a[0])]))
    return Solid.make_loft(W,False)
qq=smooth_loft([qsec(y) for y in(1954,1965,1980,2000,2025,2050,2085,2120,2160,2200,2250,2300,2360,2420,2490,2560)],13)
# recess with the two studs, open at the front corner as in the photo
rc=[(580,2176),(640,2164),(652,2182),(646,2272),(630,2286),(572,2282),(566,2264)]
rq=lambda g:[tuple(np.array(p)+(np.array(p)-np.mean(rc,0))*g/52) for p in rc]
def pzz(p,a,b): q=Solid.extrude(Face(Wire.make_polygon([Vector(x,y,a) for x,y in p],close=True)),Vector(0,0,b-a)); return fil(q,q.edges().filter_by(Axis.Z),7)
pan_=pzz(rq(3),788,812.4)-pzz(rq(0),791,840)
for x,y in((613,2190),(610,2248)): pan_-=Pos(x,y,790)*Cylinder(5,12)
pan_+=(Pos(588,2216,791)*Cylinder(5,9,align=(Align.CENTER,Align.CENTER,Align.MIN)))+bx(628,644,2206,2212,790,806)
qq=one(qq-pzz(rq(0),780,850)); qq=one(qq+pan_)
# collar the pillar stands in
ft=[(XF(797)-4,1938),(XF(797)-5,1958),(XF(797)+8,1990),(XR(797)-3,2058),(690,2064),(690,1938)]; ft=[(float(a),b) for a,b in ft]
def off_(g): c=np.array([662,1998.]); return [tuple(np.array(p)+g*(np.array(p)-c)/np.linalg.norm(np.array(p)-c)) for p in ft]
qq-=Solid.extrude(Face(Wire.make_polygon([Vector(x,y,780) for x,y in off_(1)],close=True)),Vector(0,0,80)); qq=one(qq)
col=Solid.extrude(Face(Wire.make_polygon([Vector(x,y,793) for x,y in off_(12)],close=True)),Vector(0,0,13))-Solid.extrude(Face(Wire.make_polygon([Vector(x,y,780) for x,y in off_(1.5)],close=True)),Vector(0,0,80)); col&=bx(560,676,1955,2090,780,830); qq=one(qq+max(col.solids(),key=lambda s:s.volume))
add('quarter_trim','Padded side trim behind the door',A,qq,'#2a2b2d','vinyl over plastic','detailed',JC+'; follows the side glass and stops at the hatch opening',side='left')
# floor and tunnel carpet
def yz(prof,x0,x1,t): 
    w=Polyline(*[(y,z) for y,z in prof]); return Plane.YZ.offset(x0)*extrude(trace(w,t),x1-x0)
# the tunnel follows the underbody's floor pan; its top is held at Z 412 under the console, where the scan needs the room
from tunnel import *
tn=one(env(2,7,TY)-hump(2)); add('tunnel_carpet','Tunnel carpet',A,tn,'#232323','carpet','approximate','lies on the underbody model\'s floor pan; not measured')
FP=[(598,560),(606,412),(650,298),(706,209),(1804,209),(1811,441),(2062,441),(2096,622)]
def lay(p,t=5):
    P=np.array(p,float); d=np.diff(P,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; nn=np.c_[-d[:,1],d[:,0]]; m=np.r_[nn[:1],(nn[1:]+nn[:-1]),nn[-1:]]; 
    for k in range(1,len(P)-1): m[k]/=np.dot(m[k],nn[k])
    return [tuple(q) for q in P]+[tuple(q) for q in (P-m*t)[::-1]]
cp=prx(lay(FP),110,655)-solid_env(7); 
FL='lies on the underbody model\'s floor pan; not measured'
br=prx(lay([(1813,419),(1924,419),(1927,441),(2062,441),(2096,622)]),-109.5,109.5)
add('floor_carpet','Floor carpet, driver side',A,one(cp),'#262626','carpet','approximate',FL)
sr=prx(lay(FP),-655,-110); cr=(sr-hump(7))+(hump(7)-hump(2)-bx(-400,-100,600,706,150,209)); cr=one(cr-solid_env(7)); add('floor_carpet_right','Floor carpet, passenger side',A,cr,'#262626','carpet','approximate',FL)
add('bulkhead_carpet_center','Rear bulkhead carpet, center',A,br,'#262626','carpet','approximate',FL)
sl=polyloft([[(660,y,210),(676,y,300),(700,y,322),(700,y,317),(681,y,297),(665,y,210)] for y in(850,1800)]); add('sill_carpet','Inner sill carpet',A,sl,'#262626','carpet','approximate',EST+'. The sill strip is a trim part',side='left')
kp=polyloft([[(656,y,210),(668,y,210),(668,y,z),(656,y,z)] for y,z in((640,560),(850,560))]); add('kick_panel','Kick panel beside the footwell',A,fil(kp,kp.edges().filter_by(Axis.Y),4),'#28292b','ABS','approximate',EST,side='left')
fm=rbox(262,625,880,1330,209.5,215,40); fm=rbox(268,625,880,1330,209.5,215,40); add('floor_mat','Front floor mat, driver side',A,fm,'#1c1c1c','carpet','approximate',EST); fr_=rbox(-625,-262,880,1330,209.5,215,40)-hump(7.5); add('floor_mat_right','Front floor mat, passenger side',A,one(fr_),'#1c1c1c','carpet','approximate',EST)
# glove box and knee panel under the dash
gb=polyloft([[(-640,1030,560),(-150,1030,560),(-150,1075,655),(-640,1075,655)],[(-640,1008,566),(-150,1008,566),(-150,1050,664),(-640,1050,664)]]) if 0 else prx([(1000,560),(1058,556),(1085,600),(1096,655),(1074,658),(1062,606),(1044,578),(1000,580)],-622,-150)
gb=fil(gb,gb.edges().filter_by(Axis.X),3); gb+=Pos(-386,1083,626)*Rot(18,0,0)*rbox(-52,52,-6,10,-15,15,0); add('glove_box','Glove box lid',A,one(gb),'#28292b','ABS','approximate','photos of a matching M Coupe, sizes estimated')
kn=prx([(930,520),(1040,560),(1085,610),(1092,662),(1080,664),(1070,616),(1032,574),(928,532)],150,622); kn-=cyl((317,900,665),(0,.94,.34),60,300); kn=fil(kn,kn.edges().filter_by(Axis.X),3); add('knee_panel','Trim under the steering column',A,one(kn),'#28292b','ABS','approximate','photos of a matching M Coupe, sizes estimated')
