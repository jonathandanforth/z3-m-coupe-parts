"""Existing designs set in the car: console lid 0.6.1, armrest, climate lever, door handle brackets, photographed parts."""
from base import *
import trimesh,re,itertools,os
from scipy.spatial import cKDTree
PF=''
from organic import facet
def moved(m,loc):
    o=loc.position; R_=[(loc*Location(tuple(v))).position-o for v in((1,0,0),(0,1,0),(0,0,1))]; M=np.eye(4); 
    for i,r in enumerate(R_): M[:3,i]=tuple(r)
    M[:3,3]=tuple(o); q=m.copy(); q.apply_transform(M); return q
def step(p): return import_step(PF+p+'.step').solids()
# --- console lid
s=open('work/w/lid/3D/Objects/object_1.model').read()
v=np.array(re.findall(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"',s),float); f=np.array(re.findall(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"',s),int); lid=trimesh.Trimesh(v,f)
ref=trimesh.load('work/repo/console-lid/cad/console-lid.stl'); 
if ref.extents[2]>60: ref=None
T5=ref if ref is not None else None
if T5 is None:
    q=import_step('work/repo/console-lid/cad/console-lid.step').solids()[0]; a,b=q.tessellate(.3); T5=trimesh.Trimesh([tuple(p) for p in a],b)
kt=cKDTree(trimesh.sample.sample_surface(T5,60000,seed=1)[0]); best=None; sm=trimesh.sample.sample_surface(lid,3000,seed=1)[0]
for p in itertools.permutations(range(3)):
    for sg in itertools.product((1,-1),repeat=3):
        R3=np.zeros((3,3)); 
        for i in range(3): R3[i,p[i]]=sg[i]
        if np.linalg.det(R3)<0: continue
        x=sm@R3.T; bb=lid.vertices@R3.T; t=(T5.bounds.mean(0)-(bb.min(0)+bb.max(0))/2)
        d=np.median(kt.query(x+t)[0]); 
        if best is None or d<best[0]: best=(d,R3,t)
print('lid fit, median distance to 0.5.0:',round(best[0],2),'mm'); M=np.eye(4); M[:3,:3]=best[1]; best[2][2]=T5.bounds[1,2]-(lid.vertices@best[1].T)[:,2].max(); print('after matching the tops',round(np.median(kt.query(sm@best[1].T+best[2])[0]),2)); M[:3,3]=best[2]; lid.apply_transform(M); print(lid.bounds.round(1).tolist())
from trimesh import Trimesh
def deci(m,n):
    import pyvista as pv; g=pv.PolyData(np.array(m.vertices),np.c_[np.full(len(m.faces),3),m.faces].ravel()).decimate_pro(1-n/len(m.faces),preserve_topology=True); return Trimesh(g.points,g.faces.reshape(-1,4)[:,1:])
ld=deci(lid,15000); print('lid',len(ld.faces),ld.is_watertight); L=TC*LIDC; ldc=moved(ld,L)
add('console_lid','Console storage lid 0.6.1',A:='Center console',facet(moved(deci(lid,3600),L)),'#232426','ASA','detailed','the printed lid design, version 0.6.1 (the owner\'s car has 0.5.0; same outside)',mesh=ldc)
# --- armrest: outside shapes rebuilt from the armrest design's own sizes
SA='outside shape rebuilt from the armrest design\'s sizes; the working inside is in the armrest files'; OPT='armrest with cupholder'
def pad(x0,x1,seam,top,w=81.6,r=8):
    c=bx(x0,x1,-w/2,w/2,seam,top); c=fil(c,c.edges().filter_by(Axis.Z),r); c=fil(c,c.faces().sort_by(Axis.Z)[-1].edges(),7.7)
    for y in(w/2-15,-w/2+15):
        c-=bx(x0+9,x1-9,y-.45,y+.45,top-.5,top+1)
        n=int((x1-x0-24)//5)
        for yy in(y+2.6,y-2.6):
            for i in range(n): x=x0+11+i*(x1-x0-25)/(n-1); c+=bx(x,x+2.9,yy-.4,yy+.4,top-.3,top+.35)
    return one(c)
AR=TC*LIDC; fm=-.7
fb=rbox(fm-113.2,fm+113.2,-42.2,42.2,0,26,7); fb-=bx(-97,94,30,50,-1,6); fb-=bx(fm-110.8,fm+110.8,-39.8,29,-1,22)
for x in(-2.8-10.6,-2.8+10): fb-=bx(x,x+.6,-43,-39,-1,21)
for k in range(6): fb+=bx(-8.8,3.2,-42.9,-42,6+k*2.2,7.1+k*2.2)
add('armrest_front_base','Armrest front base',A,AR*one(fb),'#3f4246','ASA','approximate',SA,option=OPT)
add('armrest_front_pad','Armrest front pad',A,AR*pad(fm-111.8,fm+111.8,26,38.5),'#232426','leather over foam','approximate',SA,option=OPT)
x0,x1=115.5,290.; ax=x0+56; bx_=ax+76; hz_=44.; hx=121.5
hs=rbox(x0,x1,-42,42,-.5,21,7); 
for x,d in((ax,76),(bx_,68)): hs+=Pos(x,0,-14)*(Cylinder(d/2+3,64)&Box(200,78,100)); 
for x,d in((ax,76),(bx_,68)): hs-=Pos(x,0,-43+50)*Cylinder(d/2,100)
for y in(1,-1):
    e=Pos(hx,y*35.1,hz_)*Rot(90,0,0)*Cylinder(6.2,10.4)+bx(hx-6,hx+7,y*35.1-5.2,y*35.1+5.2,18,hz_); hs+=e; hs-=Pos(258,y*41.4,21)*scale(Sphere(1),by=(19,4,10))
hs+=rbox(x0+4,x1-2,-40.5,40.5,-58,.5,5)-rbox(x0+7,x1-5,-37.5,37.5,-60,-.6,4)-Pos(ax,0,-10)*Cylinder(38,120)-Pos(bx_,0,-10)*Cylinder(34,120)
hs=one(hs); add('armrest_cupholder','Armrest cupholder housing',A,AR*hs,'#3f4246','ASA','approximate',SA,option=OPT)
rp=pad(hx+8,x1-1.4,22,48.5); ba=Pos(hx,0,hz_)*Rot(90,0,0)*Cylinder(5.5,59)+bx(hx,hx+12,-29,29,hz_-4.5,hz_+1); 
rp=one(rp); add('armrest_rear_pad','Armrest rear pad',A,AR*rp,'#232426','leather over foam','approximate',SA,option=OPT); add('armrest_hinge','Armrest hinge barrel',A,AR*one(ba-rp),'#3f4246','ASA','approximate',SA,option=OPT)
# --- climate lever behind the middle heater knob
import console
cl=step('climate-lever/climate-lever-draft1')[0]; q=TC*Pos(*(console.KS*console.fr(console.ZH,0,-34).position+Vector(136*(console.KS-1),46*(console.KS-1),0)))*Location((0,0,0),tuple(console.fr(console.ZH,0,-34).orientation))*Location((0,0,0),(0,0,-60)); add('climate_lever','Heater control lever',A,q*cl,'#e2ded2','ASA','detailed','climate lever draft 1; place behind the middle heater knob is a guess')
# --- door handle brackets
db=step('door-handle-bracket/door-handle-brackets'); b1=sorted(db,key=lambda s:-s.center().X)[0]
bc=b1.bounding_box().center(); R0=Location((655,1220.6,690.2),(0,0,0))*Location((0,0,0),(0,-90,0))*Location(tuple(-1*bc)); add('door_handle_bracket','Door handle repair bracket','Door trim',R0*b1,'#c9b037','ASA','detailed','door handle bracket draft 1; which hand goes on which door and the exact place are guesses',side='left',option='door handle repair')
# --- photographed parts, taken over from the body model
A2='Cabin lining'; S2='the owner\'s photo of the loose part, scaled from the floor tiles (307 mm, set from the door triangle), about 4%'
from organic import facet
JV='traced from the owner\'s photo of the loose visors, scaled from the floor tiles (307 mm, set from the door triangle), about 4%'
VX=np.array([.977,-.178,-.118]); VX/=np.linalg.norm(VX); VU=np.array([.1,-.106,.989]); VU-=VX*np.dot(VU,VX); VU/=np.linalg.norm(VU)
VP=Plane(origin=(277,1368,1149),x_dir=tuple(VX),z_dir=tuple(VU)).location                         # x outboard, y to the rear, z up toward the headliner, where the mirror faces when stowed
vo=[(325,300),(345,281),(470,270),(600,262),(760,256),(850,258),(905,285),(945,325),(958,365),(945,393),(900,403),(700,424),(520,438),(390,445),(355,420),(334,360)]
vx=lambda px,py:((px-640)*.522,(py-350)*.522)
def pillow(ol,hz,n=88,rings=(1,.985,.95,.88,.74,.5)):
    E=np.array([vx(*p) for p in ol]+[vx(*ol[0])]); q_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(E,axis=0),axis=1))]; g_=np.linspace(0,q_[-1],n*4+1)[:-1]; from scipy.ndimage import gaussian_filter1d as gf; E=np.c_[[gf(np.interp(g_,q_,E[:,k]),3.4,mode='wrap') for k in(0,1)]].T[::4]; C=E.mean(0); T=[];B=[]
    for r in rings: h=hz*math.sqrt(max(1-r**7,0))+.4; P=C+(E-C)*r; T.append(np.c_[P,np.full(n,h)]); B.append(np.c_[P,np.full(n,-h)])
    V=np.r_[np.concatenate(T),np.concatenate(B),[[*C,hz+.4],[*C,-hz-.4]]]; R=len(rings); F=[]
    for k in(0,1):
        o=k*R*n
        for a in range(R-1):
            for b in range(n): p,q,r_,t=o+a*n+b,o+a*n+(b+1)%n,o+(a+1)*n+b,o+(a+1)*n+(b+1)%n; F+=[(p,q,r_),(q,t,r_)] if k==0 else [(p,r_,q),(q,r_,t)]
        for b in range(n): p,q=o+(R-1)*n+b,o+(R-1)*n+(b+1)%n; F.append((p,q,2*R*n) if k==0 else (q,p,2*R*n+1))
    for b in range(n): p,q=b,(b+1)%n; F+=[(q,p,R*n+b),(q,R*n+b,R*n+q)]
    m=trimesh.Trimesh(V,F); m.fix_normals(); return m
def cushion(ol,h):      # smooth padded board: rounded outline with a full roll round the edge
    E=np.array([vx(*p) for p in ol]+[vx(*ol[0])]); q=np.r_[0,np.cumsum(np.linalg.norm(np.diff(E,axis=0),axis=1))]; g=np.linspace(0,q[-1],441)[:-1]; from scipy.ndimage import gaussian_filter1d as gf
    E=np.c_[[gf(np.interp(g,q,E[:,k]),5,mode='wrap') for k in(0,1)]].T[::10]; b=Pos(0,0,-h)*extrude(make_face(Spline(*[tuple(p) for p in E],periodic=True)),2*h); return one(fil(b,b.edges(),h*.94))
pw=cushion(vo,8); add('sun_visor','Sun visor',A2,VP*pw,'#2b2c2e','vinyl','detailed',JV,side='left')
mc=vx(649,366); fr0=Pos(*mc,7.9)*extrude(RectangleRounded(93,50,8.2),3.4); fr0=fil(fr0,fr0.faces().sort_by(Axis.Z)[-1].edges(),1.4); fr0-=Pos(*mc,8.9)*extrude(RectangleRounded(77.4,39.2,3.2),6)
kc=vx(655,268); cp=Pos(kc[0],kc[1]-6,-2)*extrude(SlotOverall(62,17.3),5); cp-=Pos(kc[0],kc[1]-6,0)*extrude(SlotOverall(55.6,11.4),6); cp+=Pos(kc[0],kc[1]-6,-2)*(Cylinder(5.4,7,align=(Align.CENTER,Align.CENTER,Align.MIN))-Pos(0,0,3)*Cylinder(2.4,10)); 
for d in(-18,18): cp+=Pos(kc[0]+d,kc[1]-6,1)*Box(3,13,4)
cp=one(cp-pw)
add('sun_visor_fittings','Sun visor mirror frame and pivot clip',A2,[VP*one(fr0),VP*cp],'#1a1b1d','ABS','detailed',JV,side='left')
add('sun_visor_mirror','Sun visor mirror',A2,VP*Pos(*mc,9)*extrude(RectangleRounded(76.8,38.6,2.9),1.4),'#b9bfc4','glass','detailed',JV,side='left')
ss=step('m-coupe-master/photographed-parts/steering_shaft')[0]; 
import collections; _m=trimesh.load(PF+'m-coupe-master/photographed-parts/steering_shaft.stl'); _c=[k for k,v in collections.Counter(map(tuple,_m.edges_sorted)).items() if v>2]
for k in _c:   # faces that only touch along an edge: part them by a 0.6 mm slot so that the mesh closes
    p,q=Vector(*_m.vertices[k[0]]),Vector(*_m.vertices[k[1]]); d=(q-p).normalized(); ss=ss-cyl(tuple(p-d*.5),tuple(d),.5,(q-p).length+1)
ss=max(ss.solids(),key=lambda x:x.volume); print('shaft edges',len(_c),round(ss.volume/1e3,1))
add('steering_shaft','Steering shaft','Steering and pedals',ss,'#6c7075','steel','approximate','the owner\'s photo of the loose part. Length still from the old tile size, so up to 9% long; it still has to be checked against the steering rack')
