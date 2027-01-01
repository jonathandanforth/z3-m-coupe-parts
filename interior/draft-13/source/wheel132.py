"""Steering wheel, draft 13.3: leather middle (hub and three spokes) and the two spoke inserts as true smooth faces. Same outlines as wheel.py, made fair. For looks only: never print steering or airbag parts."""
import sys,os; sys.path.insert(0,'work/w/build')
src=open('work/w/build/wheel.py').read(); src=src[:src.index('from wheelhub import hub')]
import base; REGX=[]; base.add=lambda *a,**k:REGX.append(a)
exec(src.replace('from base import *','from base import *; add=lambda *a,**k:None'))
from scipy.interpolate import UnivariateSpline as US, PchipInterpolator as PI
from surfmesh import fmesh
from build123d import import_step
import trimesh as TM
D='work/w/c13/new/'; val=lambda s:s.is_valid if isinstance(s.is_valid,bool) else s.is_valid()
def slice_(c,ax,x0):       # the outline's two edges beside the spoke's middle line, ax 0: line x=c, ax 1: line y=c
    L=LineString([(c,-200),(c,200)]) if ax==0 else LineString([(-200,c),(200,c)]); g=full.intersection(L); g=[g] if g.geom_type=='LineString' else list(g.geoms); q=[s for s in g if min(p[1-ax] for p in s.coords)<=x0<=max(p[1-ax] for p in s.coords)][0].coords; v=[p[1-ax] for p in q]; return min(v),max(v)
def edges(cs,ax,mid,lim,s):
    V=np.array([slice_(c,ax,mid) for c in cs]); o=[]
    for k in(0,1):
        y=V[:,k]; d=np.abs(np.gradient(y,cs)); i=next((i for i in range(len(cs)) if abs(cs[i])>lim and d[i]>2.2),len(cs)); f=US(np.abs(cs[:i]),y[:i],s=s*i,k=4); xe=abs(cs[i-1]); m=float(f.derivative()(xe)); print('  edge to',cs[i-1],'slope',round(m,2),'moved max',round(float(np.abs(f(np.abs(cs[:i]))-y[:i]).max()),2)); o.append(lambda x,f=f,xe=xe,m=m:np.where(np.abs(x)<=xe,f(np.minimum(np.abs(x),xe)),f(xe)+m*(np.abs(x)-xe)))
    return o
def section(lo,hi,put,rho=9.5,n=10):       # rounded section: put(a,eta) gives the point at a across the spoke and eta -1..1 through its thickness
    w=(hi-lo)/2; c=(hi+lo)/2; T=(zt(put(c,0,True))-zb(put(c,0,True)))/2; r=min(rho,T*.88,w*.9); P=[]
    for (sx,sy),a0 in(((1,1),0),((-1,1),90),((-1,-1),180),((1,-1),270)):
        for t in np.linspace(a0,a0+90,n): P.append((c+sx*(w-r)+r*math.cos(math.radians(t)),(sy*(T-r)+r*math.sin(math.radians(t)))/T))
        nx=6 if sy*sx>0 else 1
        nxt={(1,1):((-1,1),90),(-1,1):((-1,-1),180),(-1,-1):((1,-1),270),(1,-1):((1,1),0)}[(sx,sy)]; a=P[-1]; (ux,uy),b0=nxt; b=(c+ux*(w-r)+r*math.cos(math.radians(b0)),(uy*(T-r)+r*math.sin(math.radians(b0)))/T)
        for k in range(1,nx): P.append((a[0]+(b[0]-a[0])*k/nx,a[1]+(b[1]-a[1])*k/nx))
    out=[]
    for a,e in P:
        rr_=put(a,0,True); t,b=float(zt(rr_)),float(zb(rr_)); out.append(put(a,(t+b)/2+e*(t-b)/2))
    return out
_x,_y=np.array([(95,-62),(104.5,-52.5),(116,-44),(126.5,-37.2),(134.5,-29)]).T; _q=np.poly1d(np.polyfit(_x,_y,2)); _u,_v=np.array([(60,38),(84,29.5),(97,22.8),(110,15.8),(125,9),(134,4.6)]).T; _t=np.poly1d(np.polyfit(_u,_v,2)); print('spoke edges fair, moved',np.abs(_q(_x)-_y).max().round(2),np.abs(_t(_u)-_v).max().round(2))
side=lambda s:SP([(s*x,_t(x)) for x in np.linspace(60,134,30)]+[(s*160,6),(s*160,-26)]+[(s*x,_q(x)) for x in np.linspace(134.5,95,24)]+[(s*60,-70)])
ring=Point(0,0).buffer(R0+r0,quad_segs=90).difference(Point(0,0).buffer(R0-r0+2,quad_segs=90))
def bulge(s,d=10.):      # stays inside the leather of the thumb rest
    A_=np.linspace(-34,40,60); F=lambda a:math.sin(math.pi*(a+34)/74)**1.5; return SP([((R0-r0+3-F(a)*d)*math.cos(math.radians(a))*s,(R0-r0+3-F(a)*d)*math.sin(math.radians(a))) for a in A_]+[(R0*math.cos(math.radians(a))*s,R0*math.sin(math.radians(a))) for a in np.linspace(40,-34,30)]).buffer(0)
ann=unary_union([ring,bulge(1),bulge(-1)])
full=unary_union([pad.buffer(1.2),side(1),side(-1),low]).buffer(3).buffer(-6).buffer(3).union(ann).buffer(8,quad_segs=40).buffer(-8,quad_segs=40)
cs=np.arange(70,156,.5); B_,T_=edges(cs,0,-12,130,.02)
# leather middle: a turned disk with the three openings of the wheel cut out, every edge rounded
from scipy.interpolate import splprep,splev
bd=unary_union([pad.buffer(-.5),side(1),side(-1),low]).buffer(3).buffer(-6).buffer(3); fu=bd.union(ann).buffer(8,quad_segs=40).buffer(-8,quad_segs=40)
OP=[SP(h) for h in fu.interiors if SP(h).area>300]; print('openings',[round(h.area) for h in OP])
def fair(g,s=.03,step=3.):
    c=np.array(g.exterior.coords)[:-1]; cc=np.r_[c,c[:1]]; cum=np.r_[0,np.cumsum(np.hypot(*np.diff(cc,axis=0).T))]; n=int(cum[-1]/step); q=np.linspace(0,cum[-1],n+1); P=np.c_[np.interp(q,cum,cc[:,0]),np.interp(q,cum,cc[:,1])]; P[-1]=P[0]
    t,_=splprep(P.T,s=s*len(P)*.5,per=True,k=3); Q=np.array(splev(np.linspace(0,1,int(cum[-1]/6)+1)[:-1],t)).T; e=max(g.exterior.distance(Point(p)) for p in np.array(splev(np.linspace(0,1,800),t)).T); print('  fair outline moved max',round(e,2),len(Q)); return Face(Wire([Edge.make_spline([Vector(float(x),float(y),0) for x,y in Q],periodic=True)]))
R9=R0
rp_=np.linspace(0,R9,12); pf=make_face(Spline(*[(r,float(zt(r))) for r in rp_])+Polyline((R9,float(zt(R9))),(R9,float(zb(R9))))+Spline(*[(r,float(zb(r))) for r in rp_[::-1]])+Polyline((0,float(zb(0))),(0,float(zt(0)))))
bo=one(Rot(0,0,-81.7)*revolve(Plane.XZ*pf,Axis.Z)); print('disk',val(bo),round(bo.volume))
for g in OP: bo=one(bo-Solid.extrude(Pos(0,0,-60)*fair(g),Vector(0,0,90)))
print('with openings',val(bo),len(bo.faces()),round(bo.volume),flush=True)
cl=[e for e in bo.edges() if e.length>40 and math.hypot(*[(e@.5).X,(e@.5).Y])<R9-3 or (e.length>5 and not e.is_closed and math.hypot((e@.5).X,(e@.5).Y)<R9-3 and abs((e@0).Z-(e@1).Z)<abs((e@0).X-(e@1).X)+abs((e@0).Y-(e@1).Y))]
print('edges',[(round(e.length),round(e.center().Z,1)) for e in cl],flush=True)
for f_ in(7.,6.,5.,4.,3.):
    try: q=bo.fillet(f_,cl); ok=val(q)
    except Exception as x: print('fillet',f_,repr(x)[:70],flush=True); continue
    print('fillet',f_,ok,flush=True)
    if ok: bo=one(q); break
# inserts: fair outline between the spoke's two edges, the cover and a round end at the rim
pd=pad.buffer(.9); 
def ins_(x0=70,sharp=False):
    X=np.linspace(70,136,200); top=[(x,float(T_(x))-.45) for x in X]; bot=[(x,float(B_(x))+.45) for x in X]; g=SP(top+bot[::-1]).difference(pd)
    (x1,y1),(x2,y2),(x3,y3)=(131.5,5.6),(137.4,-14),(127.5,-35.5); M=np.array([[x2-x1,y2-y1],[x3-x2,y3-y2]]); cx,cy=np.linalg.solve(M,[(x2*x2-x1*x1+y2*y2-y1*y1)/2,(x3*x3-x2*x2+y3*y3-y2*y2)/2]); rc=math.hypot(x1-cx,y1-cy); print('round end',round(cx,1),round(cy,1),round(rc,1))
    x0=next(x for x in np.arange(cx+rc-.5,cx,-.02) if cy-math.sqrt(rc*rc-(x-cx)**2)<=float(B_(x))+.45); print('circle top there',cy+math.sqrt(rc*rc-(x0-cx)**2),float(T_(x0))); print('end meets the lower edge at',round(x0,1)); end=unary_union([Point(cx,cy).buffer(rc,quad_segs=200),SP([(0,-90),(x0,-90),(x0,90),(0,90)])])
    g=big(g.intersection(end)); return g if sharp else big(g.buffer(-4,quad_segs=60).buffer(4,quad_segs=60))
IP=ins_(); print('insert',round(IP.area),'old',[round(g.area) for g in IN],IP.bounds)
def outline(g,s=.004):       # corners stay, everything between them is one smooth curve
    c=np.array(g.exterior.coords)[:-1]; d=np.roll(c,-1,0)-c; a=np.arctan2(d[:,1],d[:,0]); L=np.hypot(*d.T); cum=np.r_[0,np.cumsum(L)]; n=int(cum[-1]/1.3); q=np.linspace(0,cum[-1],n,endpoint=False); cc=np.r_[c,c[:1]]; P=np.c_[np.interp(q,cum,cc[:,0]),np.interp(q,cum,cc[:,1])]; return Face(Wire([Edge.make_spline([Vector(x,y,0) for x,y in P],periodic=True)]))
NI=[]; F_=outline(IP)
def sided(g,off=0.,deg=32):      # four smooth sides between sharp corners
    g=g if not off else SP(g.buffer(off,join_style=2,mitre_limit=20).exterior); c=np.array(g.exterior.coords)[:-1]; c=c[np.r_[True,np.hypot(*np.diff(c,axis=0).T)>.05]]; n=len(c); u=c-np.roll(c,1,0); v=np.roll(c,-1,0)-c; t=np.abs((np.degrees(np.arctan2(v[:,1],v[:,0])-np.arctan2(u[:,1],u[:,0]))+180)%360-180); k=np.where(t>deg)[0]; print('  corners',[tuple(c[i].round(1)) for i in k]); E=[]
    for i,j in zip(k,np.r_[k[1:],k[0]+n]):
        p=c[np.arange(i,j+1)%n]; L=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; m=max(4,int(L[-1]/8)); q=np.linspace(0,L[-1],m+1); E.append(Edge.make_spline([Vector(float(np.interp(z,L,p[:,0])),float(np.interp(z,L,p[:,1])),0) for z in q]))
    return Face(Wire(E))
IS=ins_(sharp=True); F_=sided(IS)
q=one(Solid.extrude(Pos(0,0,2.7)*F_,Vector(0,0,37))&(Pos(0,0,.9)*sh)); ve=[e for e in q.edges() if abs((e@0).Z-(e@1).Z)>5]; q=one(q.fillet(4.,ve)); print('upright edges',len(ve),val(q)); top=[e for e in q.edges() if e.center().Z>7 and abs((e@0).Z-(e@1).Z)<4]; print('insert edges',len(top))
for f_ in(2.2,2.,1.8,1.5,1.2,1.,.8):
    try: k=q.fillet(f_,top); ok=val(k)
    except Exception as x: print('insert fillet',f_,repr(x)[:60]); continue
    if ok: q=one(k); print('insert fillet',f_); break
if len(q.faces())<4:
    print('edge length',top[0].length,'points',len(F_.edges()))
NI=[q,one(q.mirror(Plane.YZ))]; print('insert',val(NI[0]),val(NI[1]),NI[0].volume,NI[1].volume,flush=True)
Pz=outline(SP(IP.exterior).buffer(.6,quad_segs=30)); pk1=Solid.extrude(Pos(0,0,2.5)*Pz,Vector(0,0,40)); pk2=one(pk1.mirror(Plane.YZ)); pp=Solid.extrude(face_(pad.buffer(.9),z=-6.4),Vector(0,0,60))
big_=lambda s:max(s.solids(),key=lambda q:abs(q.volume)); f=lambda s:(val(s),[round(q.volume) for q in s.solids()][:6],len(s.faces()))
for k,t in(('cover',pp),('insert',pk1),('insert 2',pk2),('rim',Torus(R0,r0+.03)),('rest',LB[0]),('rest 2',LB[1])):
    q=bo-t; print('less',k,f(q),flush=True); bo=big_(q)
b2=bo
RD=310.; ZP=27.; BY=-8.
dome=Pos(0,-14,ZP-RD)*Sphere(RD); ab=pri(pad,-6,60)&dome; ab=one(ab); ab=fil(ab,[e for e in ab.edges() if e.center().Z>8],7.5)
zs=ZP-.6
ab=one(ab-Pos(0,BY,zs-3.2)*Cylinder(33.8,20,align=UP)+Pos(0,BY,zs-6)*(Cylinder(37.4,6.6,align=UP)-Pos(0,0,-1)*Cylinder(33.7,12,align=UP)))
ab=one(ab-Pos(0,BY,zs-3.4)*Cone(24.6,24.8,9,align=UP))
sm=[]
for s in(1,-1):                                   # tear seam: level beside the ring, then falling toward the spoke
    C_=[np.array([s*36.5,-8.6]),np.array([s*55,-9.8]),np.array([s*70,-12.4]),np.array([s*85,-16.8]),np.array([s*103,-23.2])]; dz=lambda p:ZP-RD+math.sqrt(RD**2-p[0]**2-(p[1]+14)**2)
    _C=np.array(C_); _f=PI(np.abs(_C[:,0]),_C[:,1]) if 0 else np.poly1d(np.polyfit(np.abs(_C[:,0]),_C[:,1],3)); C_=[np.array([s*x,float(_f(x))]) for x in np.linspace(36.5,104,16)]
    sm=polyloft([[(float(p[0]),float(p[1]+w_),float(z)) for w_,z in((-1.7,40),(1.7,40),(.45,dz(p)-1.9),(-.45,dz(p)-1.9))][::s] for p in C_]); g=ab-sm; ab=one(g)
for t_,y_,sz_ in(('SRS',-72,7.),('AIRBAG',-81.6,7.4)):      # raised letters, as on the real cover
    zt_=ZP-RD+math.sqrt(RD**2-(y_+14)**2)-1.1
    for q in Pos(0,y_,zt_).__mul__(extrude(Text(t_,font_size=sz_,font_path=FB,align=(Align.CENTER,Align.CENTER)),1.6)).solids(): ab=ab+q
for s in(1,-1):                                   # raised horn signs
    hx,hy=s*69.5,-2.3; hz=ZP-RD+math.sqrt(RD**2-hx**2-(hy+14)**2)-1.15; k_=make_face(Polyline((-6.4,2.6),(-5.3,2.6),(-2.6,.9),(4.4,.9),(4.4,-.1),(-2.6,-.1),(-5.3,-1.8),(-6.4,-1.8),close=True)); u_=Pos(1.4,-.9)*(RectangleRounded(6.6,3.4,1.6)-RectangleRounded(4.6,1.5,.7)); bt=Pos(5.2,.4)*Rectangle(1.6,2.2)
    for q in (Pos(hx,hy,hz)*Rot(0,math.degrees(math.asin(hx/RD)),0)*(Rot(0,0,0) if s>0 else Rot(0,0,0))*extrude((k_+u_+bt) if s<0 else (k_+u_+bt).mirror(Plane.YZ),1.55)).solids(): ab=ab+q
ab=one(ab)
print('cover',val(ab),round(ab.volume),len(ab.faces()),flush=True)
def out(n,sh_):
    sh_=[W*s for s in sh_]; c=sh_[0] if len(sh_)==1 else Compound(sh_); export_step(c,D+n+'.step'); 
    for tl,an in((.05,.2),(.04,.17),(.06,.22),(.03,.15),(.08,.25),(.035,.2),(.1,.3)):
        m=fmesh(c,tl,an); q=m.copy(); q.merge_vertices(digits_vertex=5)
        if q.is_watertight: m=q; break
    m.export(D+n+'.stl'); r=import_step(D+n+'.step'); print(n,val(r),len(r.solids()),len(r.faces()),round(r.volume),m.is_watertight,round(m.volume),os.path.getsize(D+n+'.step')//1000,'kB')
out('steering_wheel_spoke_inserts',NI); out('steering_wheel_spokes',[b2]); out('steering_wheel_airbag',[ab]); out('steering_wheel_rim',[rim])
