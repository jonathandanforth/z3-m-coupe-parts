"""Gauge cluster and its sleeve, rebuilt from the straightened gauge photo (draft 6). Local frame: u to the car's right, v up, w toward the driver, mm."""
import numpy as np,trimesh,os
from build123d import *
import build123d as bd
from shapely.geometry import Polygon as SP,LineString,box as sbox_,Point as SPt
from shapely.ops import unary_union
from shapely import affinity
from scipy.interpolate import splprep,splev
src=open('build_par.py').read(); a=src.index('from matplotlib.textpath'); b=src.index('R = min(W_ / 2 / 3.52'); Polygon_bd=bd.Polygon
ns=dict(np=np,Polygon=SP,LineString=LineString,sbox_=sbox_,unary_union=unary_union,affinity=affinity,gp_Trsf=None); exec(compile(src[a:b],'ink','exec'),ns); tx,dial_ink,arc,pol,tick=[ns[k] for k in('tx','dial_ink','arc','pol','tick')]
n=np.array([0,1,.1]); n/=np.linalg.norm(n); V=np.array([0,-n[2],n[1]]); U=np.array([-1.,0,0]); O=np.array([335.5,1054.,813.])   # top of the dial plates
PL=Plane(origin=tuple(O),x_dir=tuple(U),z_dir=tuple(n)); assert np.allclose(tuple(PL.y_dir),V)
def spl(P,m=400,s=0): t,_=splprep(np.vstack([P,P[:1]]).T,s=s,per=1); return np.array(splev(np.linspace(0,1,m,endpoint=False),t)).T
h=np.array([(0,61),(35,59.2),(70,51.5),(105,38),(138,18.5),(157,0),(165.5,-19),(163,-37),(151,-49.5),(130,-55.5),(100,-56.5),(50,-56.5),(0,-56.5)])
MASK=SP(spl(np.vstack([h,h[-2:0:-1]*[-1,1]]),s=6)).simplify(.05)
R=46.0; BO,SO,SR,SY=49.7,127.3,26.0,-19.0; G=(2.4,)
ds=[(-BO,2.4,R,'mph'),(BO,2.4,R,'rpm'),(-SO,2.4+SY,SR,'fuel'),(SO,2.4+SY,SR,'temp')]
disc=lambda c,r: SPt(*c).buffer(r,quad_segs=48)
def dsh(q,g=0):
    c=disc(q[:2],q[2]+g)
    if q[3] in('mph','rpm'): c=c.intersection(sbox_(-900,q[1]-.915*q[2]-g,900,900)); r=9; c=c.buffer(-r).buffer(r,quad_segs=24)
    return c
def ex(P,a,b):
    o=[]
    for g in(P.geoms if hasattr(P,'geoms') else [P]):
        if g.geom_type!='Polygon' or g.area<.01: continue
        g=g.simplify(.008); w=lambda c: Wire.make_polygon([Vector(*p,a) for p in list(c.coords)[:-1]],close=True)
        o+=extrude(Face(w(g.exterior),[w(r) for r in g.interiors]),b-a,dir=(0,0,1)).solids()
    return o
def one(s): return sorted(s.solids(),key=lambda t:-t.volume)[0]
def fu(L): s=L[0]; return s.fuse(*L[1:]) if len(L)>1 else s
rr=lambda x0,y0,x1,y1,r: sbox_(x0+r,y0+r,x1-r,y1-r).buffer(r,quad_segs=10)
wins=[rr(-20,41,18,52,1.5),rr(-9.4,-38,9,-27.6,1.5)]
strip=[rr(-114,-55,-80,-42.3,6).union(rr(-95,-55,-50,-42.3,.8)),rr(-46.6,-55,45.8,-42.3,.8),rr(48.8,-55,95,-42.3,.8).union(rr(80,-55,113.6,-42.3,6))]
arw=[SP([(s*x,y) for x,y in((108.4,20.8),(103.2,26.4),(103.2,23.6),(98.9,23.6),(98.9,17.8),(103.2,17.8),(103.2,15))]) for s in(-1,1)]
btn=(-93.8,-32.4); blank=(93.6,-32)
lcd=rr(-75,-38,-23,-20.4,.6); tri=[SP([(-84,-29.2),(-76.3,-20.6),(-76.3,-36.2)]),SP([(-14.6,-29),(-21.7,-20.6),(-21.7,-36.2)])]
OUT={}
def put(nm,L,col): L=[PL*s for s in L]; OUT[nm]=(L,col); 
hubs=[]; ink=[]
for q in ds:
    f=lambda P: affinity.translate(affinity.scale(P,q[2],q[2],origin=(0,0)),q[0],q[1]); big=q[2]==R
    hub=disc((q[0],q[1]-(0 if big else .45*q[2])),7.0 if big else 5.4); hubs.append(hub); no=hub.buffer(.3)
    if q[3]=='mph': no=unary_union([no,lcd.buffer(.4),*[t.buffer(.4) for t in tri]])
    ge=lambda u: list(u.geoms) if hasattr(u,'geoms') else [u]
    cl=lambda L: [k for g in ge(unary_union([f(P) for P in L]).intersection(dsh(q,-1)).difference(no)) if g.geom_type=='Polygon' for k in ge(g.buffer(-.02,join_style=2)) if k.area>.02] if L else []
    ink.append([cl(L) for L in dial_ink(q[3],q[2])])
lift=lambda k,a,b: [x for i in ink for g in i[k] for x in ex(g,a,b)]
# housing, dial plates, hubs
base=loft([Pos(0,0,-34.5)*bd.make_face(Wire.make_polygon([Vector(*p) for p in list(MASK.buffer(-3).simplify(.15).exterior.coords)[:-1]],close=True).edges()),Pos(0,0,-1.6)*bd.make_face(Wire.make_polygon([Vector(*p) for p in list(MASK.buffer(1.5).simplify(.15).exterior.coords)[:-1]],close=True).edges())],ruled=True) if 0 else fu(ex(MASK.buffer(1.5),-34.5,-1.6))
pl=[x for q in ds for x in ex(dsh(q,.6),-1.8,0)]+ex(unary_union(wins+strip+arw).buffer(.5),-1.8,-.3)+[x for h_ in hubs for x in ex(h_,-.1,2.2)]+ex(disc(btn,3.1),-2,7.5)
body=one(fu([base]+pl)); 
cutters=[x for k in(0,1,2) for x in lift(k,-.35,.6)]+[x for t in tri for x in ex(t,-.35,.6)]+ex(lcd,-.8,.6)
body=body.cut(*cutters); put('instrument_cluster',[one(body)],'17181a')
face=MASK.buffer(1.5).difference(unary_union([dsh(q,1) for q in ds]+wins+strip+arw+[disc(btn,3.6)])).difference(disc(blank,3.6).difference(disc(blank,3.1)))
F=fu(ex(face,-1.4,1.8)); put('cluster_face',F.solids(),'46484a')
put('cluster_rings',[one(fu(ex(dsh(q,.95).difference(dsh(q,-.7)),.02,2.2)+ex(dsh(q,.5).difference(dsh(q,-.25)),2.1,2.9))) for q in ds],'d4d6d8')
put('cluster_markings',lift(0,-.35,.15),'f0efe9')
def ndl(q,a_,c,L,bk,w0,w1):
    P=SP([(-bk,-w0),(-bk,w0),(L,w1),(L,-w1)]).buffer(-.3).buffer(.3); P=affinity.translate(affinity.rotate(P,a_,origin=(0,0)),q[0],q[1]+c*q[2]); return ex(P,2.2,3.3)
nd=ndl(ds[0],206.7,0,42.5,10.5,1.45,.95)+ndl(ds[1],207.5,0,41.5,10.5,1.45,.95)+ndl(ds[2],127.5,-.45,24,8.2,1.05,.75)+ndl(ds[3],127.5,-.45,24,8.2,1.05,.75)
put('cluster_needles',nd+lift(1,-.35,.15),'e0412c'); put('cluster_blue_marks',lift(2,-.35,.15),'2f7fc4')
put('cluster_display',ex(lcd.buffer(-.05),-.8,-.1),'0c0c0d'); put('cluster_display_marks',[x for t in tri for x in ex(t.buffer(-.03),-.35,.05)],'6b6d6f')
# seven-segment digits of the odometer (zeros: the owner's reading is not known), slanted as in the photo
def seg(ch,x,y,H_=6.0,W_=3.6,w=.72):
    S_={'a':((0,H_),(W_,H_)),'b':((W_,H_),(W_,H_/2)),'c':((W_,H_/2),(W_,0)),'d':((0,0),(W_,0)),'e':((0,H_/2),(0,0)),'f':((0,H_),(0,H_/2)),'g':((0,H_/2),(W_,H_/2))}
    o=[]
    for k in {'0':'abcdef'}[ch]:
        (x0,y0),(x1,y1)=S_[k]; d=np.array([x1-x0,y1-y0]); d/=np.linalg.norm(d); a_=np.array([x0,y0])+d*.3; b_=np.array([x1,y1])-d*.3; o.append(LineString([a_,b_]).buffer(w/2,cap_style=3 if 0 else 2))
    return [affinity.translate(affinity.skew(g,8,0,origin=(0,0)),x,y) for g in o]
dg=[g for i in range(6) for g in seg('0',-71.4+i*3.55*1.0,-27.4,5,2.5,.55)]+[g for i in range(4) for g in seg('0',-41.0+i*3.75,-27.4,5,2.5,.55)]+[SPt(-30.3,-27.3).buffer(.35)]+[tx('miles',1.6,-46.6,-26.6)]
put('cluster_display_digits',[x for g in dg for x in ex(g,-.12,.02)],'ff5a1e')
L_=MASK.buffer(1.0); put('cluster_lens',[one(fu(ex(L_,5.2,7)+ex(L_.difference(L_.buffer(-1.5)),1.8,5.4)).cut(*ex(disc(btn,3.9),5,7.2)))],'cfd9dd')
# --- sleeve from the cluster to the opening in the trim
def res(P,m=72):
    from scipy.interpolate import interp1d
    P=np.vstack([P,P[:1]]); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; return interp1d(s,P,axis=0)(np.linspace(0,s[-1],m,endpoint=False))
if __name__=='__main__':
    import pickle,sys,ffd
    sys.modules['__main__'].Lat=ffd.Lat; Lw=pickle.load(open('ffd.pkl','rb'))
    m=trimesh.load('dashboard/stl/instrument_tunnel.stl'); O1=np.array([326.,1058.,837.]); s=m.section(plane_normal=n,plane_origin=O1-n*20); q=max(s.discrete,key=lambda q:np.ptp(q[:,0])); pg=SP(np.c_[(q-O1)@U,(q-O1)@V]).convex_hull
    def at(P,ang):   # outline sampled at fixed angles, so rings match up
        c=np.array([0,0.]); r=[]
        for a_ in ang: g=LineString([c,(400*np.cos(a_),400*np.sin(a_))]).intersection(P); r.append(list(g.coords)[-1])
        return np.array(r)
    t=np.linspace(0,2*np.pi,96,endpoint=False); ang=np.arctan2(118*np.sin(t),165*np.cos(t)*1.0)
    def ring(off): 
        fr=at(affinity.translate(pg,0,0).buffer(off),ang); W=Lw(O1+fr[:,:1]*U+fr[:,1:]*V+np.interp(fr[:,1:],[-20,25],[42.,37.])*n); ba=at(MASK.buffer(off+2.2),ang); B_=O+ba[:,:1]*U+ba[:,1:]*V
        return B_+n*1.85,B_*1.+n*(-24),W
    from OCP.BRepOffsetAPI import BRepOffsetAPI_ThruSections
    from OCP.BRepBuilderAPI import BRepBuilderAPI_Sewing,BRepBuilderAPI_MakeSolid
    from OCP.BRepLib import BRepLib
    from OCP.TopoDS import TopoDS
    from OCP.TopExp import TopExp_Explorer
    from OCP.TopAbs import TopAbs_SHELL
    def wires(off):
        b0,b1,f=ring(off); return [Wire([Edge.make_spline([Vector(*p) for p in r],periodic=True)]) for r in(b0,(b0+f)/2+(f-b0)*0,f)]
    def skin(W,ruled):
        t=BRepOffsetAPI_ThruSections(False,ruled,1e-6); [t.AddWire(w.wrapped) for w in W]; t.CheckCompatibility(False); t.Build(); return t.Shape()
    A_,B__=wires(0),wires(-2.2); sw=BRepBuilderAPI_Sewing(1e-3); [sw.Add(x) for x in(skin(A_,False),skin(B__,False),skin([A_[0],B__[0]],True),skin([A_[2],B__[2]],True))]; sw.Perform()
    x_=TopExp_Explorer(sw.SewedShape(),TopAbs_SHELL); so=BRepBuilderAPI_MakeSolid(TopoDS.Shell_s(x_.Current())).Solid(); BRepLib.OrientClosedSolid_s(so); T=Solid(so); print('sleeve',T.is_valid() if callable(T.is_valid) else T.is_valid,round(T.volume),T.bounding_box())
    OUT['instrument_tunnel']=([T],'202123')
    for nm,(L,c) in OUT.items():
        cp=Compound(L); export_step(cp,f'c6/{nm}.step'); export_stl(cp,f'n6/{nm}.stl',tolerance=.03,angular_tolerance=.2); k=trimesh.load(f'n6/{nm}.stl'); print(nm,len(L),all(s.is_valid for s in L),len(k.faces),k.is_watertight,k.bounds.round(0).tolist())
    import json; json.dump({k:c for k,(L,c) in OUT.items()},open('c6/col.json','w'))
